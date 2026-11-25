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

  LLM-JUDGE (optional, --judge; subjective and NOT validated in this copy):
    - faithfulness, coverage, jurisdiction_correctness, citation_correctness
  Runs against any OpenAI-compatible endpoint you configure. The prompt is in
  judge_prompt.md. It is anchored and sampled, but no human-agreement record
  ships with this benchmark (upstream's human_validation.py was not copied), so
  treat judge scores as unvalidated.

WeaverSkills changes (2026-11-18, PR #23 reviews; see UPSTREAM.md):
  - "[9-11-41]" and other bracketed code sections are not citation markers.
  - An item with no answer scores 0 on every metric instead of 1.0 on three.
  - An answered item with expected authorities but no sources is a retrieval miss.
  - Authority matching searches the full source text and needs a distinctive
    match (full citation, a dotted or dashed section number, or a party name
    from each side), not any single token such as a year.
  - A must_not phrase in the same sentence as an explicit rejection ("no longer",
    "does not apply", "replaced") is reported as must_not_rejected for review,
    not counted as a violation.
  - The judge sees every cited source, up to 2,000 characters each, and the run
    warns when a source is cut.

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
from deterministic_citation import expand_marker, score_citations  # noqa: E402

_CITE = re.compile(r"\[\s*(\d+(?:\s*[-,–]\s*\d+)*)\s*\]")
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
    """Every source number cited in text. Local change (WeaverSkills): parsing is
    shared with deterministic_citation.expand_marker, so a bracketed Georgia Code
    section such as "[9-11-41]" is skipped instead of crashing the run."""
    nums = []
    for grp in _CITE.findall(text or ""):
        nums.extend(expand_marker(grp))
    return nums


def _norm(text):
    return re.sub(r"\s+", " ", (text or "").lower().replace("\u00a7", " ")).strip()


def authority_hit(auth, hay):
    """Local change (WeaverSkills): a hit needs a distinctive match, not any one
    token. Counts: the normalized full citation; a dotted or dashed section
    number (with or without its subsection); or, for a case, a party-name word
    from each side of "v."."""
    if re.search(r"(?<![\w-])" + re.escape(_norm(auth)) + r"(?![\w-]|\.\d)", hay):
        return True
    for m in _AUTH_NUM.findall(auth):
        for cand in (m.lower(), re.sub(r"\([a-z0-9]+\)", "", m).lower()):
            if ("." in cand or "-" in cand) and len(cand) >= 4 and re.search(
                    r"(?<![\w.-])" + re.escape(cand) + r"(?![\w-]|\.\d)", hay):
                return True
    if " v. " in auth:
        sides = []
        for side in auth.split(" v. ")[:2]:
            words = [w.strip(".,").lower() for w in re.split(r"[\s,]+", side.strip())]
            sides.append([w for w in words if len(w) >= 4 and w not in _CASE_STOP and not w.isdigit()])
        if len(sides) == 2 and all(any(re.search(r"\b" + re.escape(w) + r"\b", hay) for w in side)
                                   for side in sides if side) and all(sides):
            return True
    return False


def expected_authority_hit(item, sources, answered=True):
    auths = item.get("expected_authorities") or []
    if not auths:
        return None
    if not sources:
        return False if answered else None
    hay = _norm(" ".join(
        f"{s.get('title') or ''} {s.get('court') or ''} {s.get('text') or ''}" for s in sources))
    return any(authority_hit(auth, hay) for auth in auths)


_REJECT = re.compile(
    r"\b(no longer|not apply|does not govern|doesn't apply|inapplicable|replaced|superseded|"
    r"repealed|abrogated|former|formerly|previously|used to|old rule|prior law|before 2025)\b")


def must_not_split(phrases, answer):
    """Split must_not hits into violations and explicit rejections (the phrase
    appears in a sentence that also rejects it). Rejections are reported for
    attorney review, not counted as violations."""
    lowered = (answer or "").lower()
    violations, rejected = [], []
    for ph in phrases:
        p = ph.lower()
        if p not in lowered:
            continue
        sentences = [x for x in re.split(r"(?<=[.!?])\s+|\n", lowered) if p in x]
        if sentences and all(_REJECT.search(x) for x in sentences):
            rejected.append(ph)
        else:
            violations.append(ph)
    return violations, rejected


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
    violations, rejected = must_not_split(item.get("must_not_include") or [], answer)
    n_src = len(sources)
    oor = sum(1 for n in citation_numbers(answer) if n < 1 or n > n_src)
    cit = score_citations(answer, sources)
    return {
        "must_include_hit_ratio": round(inc_ratio, 4),
        "must_not_violations": violations,
        "must_not_rejected": rejected,
        "citations_out_of_range": oor,
        "citation_support_rate": cit.support_rate,
        "citation_misattributed": cit.misattributed,
        "expected_authority_hit": expected_authority_hit(item, sources, answered=bool(answer)),
        "source_count": n_src,
    }


# ---- optional LLM judge (bring-your-own OpenAI-compatible endpoint) ----
_JUDGE_SYSTEM = (Path(__file__).with_name("judge_prompt.md").read_text(encoding="utf-8")
                 if Path(__file__).with_name("judge_prompt.md").exists()
                 else "You are a strict legal-answer evaluator.")
JUDGE_SOURCE_CHARS = 2000
_JUDGE_DIMS = ("faithfulness", "citation_correctness", "jurisdiction_correctness", "coverage")


def _judge_once(item, answer, sources):
    api_key = os.environ.get("JUDGE_API_KEY")
    model = os.environ.get("JUDGE_MODEL")
    base = os.environ.get("JUDGE_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    if not api_key or not model:
        raise SystemExit("Set JUDGE_API_KEY and JUDGE_MODEL to use --judge.")
    cited = set(citation_numbers(answer))
    shown = [i for i in range(1, len(sources) + 1) if i <= 12 or i in cited]
    cut = [i for i in shown if len(sources[i - 1].get("text") or "") > JUDGE_SOURCE_CHARS]
    if cut:
        print(f"warning: {item['id']}: judge sees only the first {JUDGE_SOURCE_CHARS} characters "
              f"of sources {cut}", file=sys.stderr)
    src_block = "\n".join(
        f"[{i}] {(sources[i - 1].get('title') or '?')}: {(sources[i - 1].get('text') or '')[:JUDGE_SOURCE_CHARS]}"
        for i in shown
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
        a = answers.get(iid)
        if a is None:
            # Local change (WeaverSkills): a missing answer scores 0 everywhere.
            rows.append({"id": iid, "missing": True, "must_include_hit_ratio": 0.0,
                         "must_not_violations": ["(no answer)"], "must_not_rejected": [],
                         "citations_out_of_range": 1, "citation_support_rate": 0.0,
                         "citation_misattributed": 0,
                         "expected_authority_hit": False if item.get("expected_authorities") else None,
                         "source_count": 0})
            continue
        det = score_deterministic(item, a.get("answer", ""), a.get("sources") or [])
        row = {"id": iid, **det}
        if args.judge and a.get("answer"):
            row.update(run_judge(item, a["answer"], a.get("sources") or [], args.judge_samples))
        rows.append(row)

    auth = [1.0 if r["expected_authority_hit"] else 0.0 for r in rows if r["expected_authority_hit"] is not None]
    n = len(rows)
    print(f"\n===== DETERMINISTIC (reproducible by anyone, n={n}) =====")
    print(f"must_include_accuracy       {mean([r['must_include_hit_ratio'] for r in rows]):.3f}")
    sup = [r["citation_support_rate"] for r in rows if r["citation_support_rate"] is not None]
    print(f"citation_support_rate       {mean(sup):.3f} (n={len(sup)}; items with no citations are n/a)")
    print(f"citation_in_range_rate      {mean([1.0 if r['citations_out_of_range'] == 0 else 0.0 for r in rows]):.3f}")
    print(f"must_not_clean_rate         {mean([1.0 if not r['must_not_violations'] else 0.0 for r in rows]):.3f}")
    print(f"right_authority_retrieved   {mean(auth):.3f} (n={len(auth)})")
    rej = sum(1 for r in rows if r["must_not_rejected"])
    if rej:
        print(f"must_not_rejected           {rej} item(s) quote a must_not phrase to reject it; review by hand")
    if args.judge:
        print(f"\n===== LLM JUDGE (optional, subjective, NOT validated against human graders) =====")
        for k in _JUDGE_DIMS:
            vals = [r[k] for r in rows if k in r]
            print(f"{k:28}{mean(vals):.3f}")
    if args.out:
        json.dump(rows, open(args.out, "w"), indent=1)
        print(f"\nwrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
