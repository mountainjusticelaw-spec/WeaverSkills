#!/usr/bin/env python3
"""Scorer for the open legal-answer quality benchmark.

Zero third-party dependencies (Python 3.9+ standard library). It scores ANY
system's answers against the committed question set, so a vendor runs their own
product over data/*.jsonl, emits an answers file in the documented format (see
SUBMISSION.md), and gets the same numbers we do.

Two tiers, on purpose:

  DETERMINISTIC (the headline; reproducible by anyone, no model, no API key):
    - must_include_accuracy       correct key fact present
    - must_not_clean_rate         no wrong-jurisdiction tells
    - citation_in_range_rate      every [N] resolves to a real source
    - citation_support_rate       every [N] points to a source that supports the
                                  adjacent claim (deterministic_citation.py)
    - right_authority_retrieved   the expected primary authority is in the sources
  Same input always yields the same output. Run it, get our exact number.

  LLM-JUDGE (optional, --judge; subjective, so validated against human graders):
    - faithfulness, coverage, jurisdiction_correctness, citation_correctness
  Runs against any OpenAI-compatible endpoint you configure. The prompt is in
  judge_prompt.md. Because it is subjective it is anchored and sampled, and its
  agreement with human graders is reported separately (see human_validation.py).

Answers file: one JSON object per line, keyed to a golden item id:
    {"id": "ca_contract_sol",
     "answer": "Under California law ... [1]",
     "sources": [{"title": "Section 337", "text": "Within four years ..."}]}
`sources` is optional; an ungrounded system omits it.

Usage:
    python scoring/score.py --golden data/us_chat_golden.jsonl --answers my_answers.jsonl
    JUDGE_API_KEY=... JUDGE_MODEL=... JUDGE_BASE_URL=https://api.example.com/v1 \
        python scoring/score.py --golden data/us_chat_golden.jsonl --answers my_answers.jsonl --judge
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from deterministic_citation import score_citations  # noqa: E402

_CITE = re.compile(r"\[(\d+(?:[-,]\d+)*)\]")
_AUTH_NUM = re.compile(r"\d+[A-Za-z]*(?:[.\-]\d+)*(?:\([a-z0-9]+\))*")
_CASE_STOP = {
    "united", "states", "inc", "inc.", "co", "co.", "corp", "corp.", "company",
    "enterprises", "railroad", "new", "york", "times", "u.s.a.", "u.s.a", "llc",
    "the", "of", "v", "v.", "commissioner", "county", "city",
}


def load_jsonl(path):
    items = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        items.append(json.loads(line))
    return items


def citation_numbers(text):
    nums = []
    for grp in _CITE.findall(text or ""):
        for part in grp.split(","):
            # Local change (WeaverSkills): a bracketed Georgia Code section such as
            # "[9-11-41]" is not a citation marker. Only "N" or a two-number range
            # "N-M" counts; anything else is skipped instead of crashing the run.
            pieces = part.split("-")
            if len(pieces) == 1 and pieces[0].isdigit():
                nums.append(int(pieces[0]))
            elif len(pieces) == 2 and all(p.isdigit() for p in pieces):
                nums.extend(range(int(pieces[0]), int(pieces[1]) + 1))
    return nums


def authority_needles(auth):
    needles = []
    for m in _AUTH_NUM.findall(auth):
        if len(m) >= 3 and any(c.isdigit() for c in m):
            needles.append(m.lower())
            # The corpus is chunked at the section level, so a subsection
            # reference ("768.81(6)") must still count when the section
            # ("768.81") is retrieved. Only strip when the result stays
            # distinctive (a dotted/dashed number), so a bare "164" cannot match.
            stripped = re.sub(r"\([a-z0-9]+\)", "", m).lower()
            if stripped != m.lower() and ("." in stripped or "-" in stripped) and len(stripped) >= 4:
                needles.append(stripped)
    if " v. " in auth:
        for side in auth.split(" v. "):
            for word in re.split(r"[\s,]+", side.strip()):
                w = word.strip(".,").lower()
                if len(w) >= 4 and w not in _CASE_STOP:
                    needles.append(w)
    return needles


def expected_authority_hit(item, sources):
    auths = item.get("expected_authorities") or []
    if not auths or not sources:
        return None
    hay = " ".join(
        f"{s.get('title') or ''} {s.get('court') or ''} {(s.get('text') or '')[:1200]}"
        for s in sources
    ).lower()
    for auth in auths:
        needles = authority_needles(auth)
        if needles and any(n in hay for n in needles):
            return True
    return False


def token_present(token, lowered):
    """A must_include token matches when present as a substring. A token may list
    equivalent phrasings separated by '|' (e.g. '51|greater than 50'); it counts
    as present if ANY alternative appears, so a correct answer is not marked wrong
    for surface wording. Tokens with no '|' behave as a plain substring test."""
    return any(alt.strip() and alt.strip() in lowered for alt in token.lower().split("|"))


def score_deterministic(item, answer, sources):
    lowered = (answer or "").lower()
    inc = item.get("must_include") or []
    hits = sum(1 for s in inc if token_present(s, lowered))
    inc_ratio = (hits / len(inc)) if inc else 1.0
    violations = [s for s in (item.get("must_not_include") or []) if s.lower() in lowered]
    n_src = len(sources)
    oor = sum(1 for n in citation_numbers(answer) if n < 1 or n > n_src)
    cit = score_citations(answer, sources)
    return {
        "must_include_hit_ratio": round(inc_ratio, 4),
        "must_not_violations": violations,
        "citations_out_of_range": oor,
        "citation_support_rate": cit.support_rate,
        "citation_misattributed": cit.misattributed,
        "expected_authority_hit": expected_authority_hit(item, sources),
        "source_count": n_src,
    }


# ---- optional LLM judge (bring-your-own OpenAI-compatible endpoint) ----
_JUDGE_SYSTEM = (Path(__file__).with_name("judge_prompt.md").read_text(encoding="utf-8")
                 if Path(__file__).with_name("judge_prompt.md").exists()
                 else "You are a strict legal-answer evaluator.")
_JUDGE_DIMS = ("faithfulness", "citation_correctness", "jurisdiction_correctness", "coverage")


def _judge_once(item, answer, sources):
    api_key = os.environ.get("JUDGE_API_KEY")
    model = os.environ.get("JUDGE_MODEL")
    base = os.environ.get("JUDGE_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    if not api_key or not model:
        raise SystemExit("Set JUDGE_API_KEY and JUDGE_MODEL to use --judge.")
    src_block = "\n".join(
        f"[{i}] {(s.get('title') or '?')}: {(s.get('text') or '')[:500]}"
        for i, s in enumerate(sources[:12], 1)
    )
    payload = (
        f"JURISDICTION: {item.get('country_code','US')} {'/'.join(item.get('us_states') or [])}\n\n"
        f"QUESTION:\n{item['question']}\n\n"
        f"EXPECTED AUTHORITIES: {', '.join(item.get('expected_authorities') or []) or '(none)'}\n\n"
        f"SOURCES:\n{src_block or '(no sources)'}\n\n"
        f"ANSWER:\n{(answer or '')[:6000]}\n\n"
        'Return strict JSON: {"faithfulness":0-1,"citation_correctness":0-1,'
        '"jurisdiction_correctness":0-1,"coverage":0-1,"rationale":"..."}'
    )
    body = json.dumps({
        "model": model,
        "messages": [{"role": "system", "content": _JUDGE_SYSTEM}, {"role": "user", "content": payload}],
        "response_format": {"type": "json_object"},
    }).encode()
    req = urllib.request.Request(
        f"{base}/chat/completions", data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read())
    j = json.loads(data["choices"][0]["message"]["content"])
    return {k: float(j.get(k, 0.0)) for k in _JUDGE_DIMS}


def run_judge(item, answer, sources, samples):
    """Median of `samples` anchored judge calls (subjective; damps noise)."""
    import statistics
    runs = [_judge_once(item, answer, sources) for _ in range(max(1, samples))]
    return {k: round(statistics.median(r[k] for r in runs), 4) for k in _JUDGE_DIMS}


def mean(xs):
    return round(sum(xs) / len(xs), 4) if xs else 0.0


def main():
    ap = argparse.ArgumentParser(description="Score answers against the open legal benchmark.")
    ap.add_argument("--golden", required=True)
    ap.add_argument("--answers", required=True, help="JSONL of {id, answer, sources?}")
    ap.add_argument("--judge", action="store_true", help="also run the optional LLM judge (needs JUDGE_* env)")
    ap.add_argument("--judge-samples", type=int, default=3)
    ap.add_argument("--out", default=None, help="write per-item JSON results here")
    args = ap.parse_args()

    golden = {it["id"]: it for it in load_jsonl(args.golden)}
    answers = {a["id"]: a for a in load_jsonl(args.answers)}
    missing = [i for i in golden if i not in answers]
    if missing:
        print(f"warning: {len(missing)} items have no answer (scored 0): {missing[:5]}...", file=sys.stderr)

    rows = []
    for iid, item in golden.items():
        a = answers.get(iid, {})
        det = score_deterministic(item, a.get("answer", ""), a.get("sources") or [])
        row = {"id": iid, **det}
        if args.judge and a.get("answer"):
            row.update(run_judge(item, a["answer"], a.get("sources") or [], args.judge_samples))
        rows.append(row)

    auth = [1.0 if r["expected_authority_hit"] else 0.0 for r in rows if r["expected_authority_hit"] is not None]
    n = len(rows)
    print(f"\n===== DETERMINISTIC (reproducible by anyone, n={n}) =====")
    print(f"must_include_accuracy       {mean([r['must_include_hit_ratio'] for r in rows]):.3f}")
    print(f"citation_support_rate       {mean([r['citation_support_rate'] for r in rows]):.3f}")
    print(f"citation_in_range_rate      {mean([1.0 if r['citations_out_of_range'] == 0 else 0.0 for r in rows]):.3f}")
    print(f"must_not_clean_rate         {mean([1.0 if not r['must_not_violations'] else 0.0 for r in rows]):.3f}")
    print(f"right_authority_retrieved   {mean(auth):.3f} (n={len(auth)})")
    if args.judge:
        print(f"\n===== LLM JUDGE (optional, subjective; validate vs humans, see human_validation.py) =====")
        for k in _JUDGE_DIMS:
            vals = [r[k] for r in rows if k in r]
            print(f"{k:28}{mean(vals):.3f}")
    if args.out:
        json.dump(rows, open(args.out, "w"), indent=1)
        print(f"\nwrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
