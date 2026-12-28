#!/usr/bin/env python3
"""Check reporter citations against the Caselaw Access Project archive (static.case.law).

Usage:
  python3 -I check_cases.py cites   SKILL_DIR CACHE_DIR
  python3 -I check_cases.py history SKILL_DIR CACHE_DIR [FIRST_GA FIRST_GA_APP]

cites    For each Georgia, S.E.2d and U.S. citation: is there a case that starts on that page,
         what is it called, when was it decided, and does a parallel S.E.2d cite agree?
history  Finds later Georgia decisions in the archive that cite those cases and prints any
         passage with overruling or disapproving words near the cite.

Limits: the archive holds Ga. through volume 302 and Ga. App. through volume 342 (2017), and
S.E.2d in part through volume 831 (2019). It says nothing about later decisions. "history" is a
word search, not a citator: silence is not proof that a case is good law. The script reads public
pages with curl and sends nothing but the reporter, volume and page.
"""
import collections, json, os, re, subprocess, sys
from pathlib import Path

BASE = "https://static.case.law"
SLUG = {"Ga.": "ga", "Ga.App.": "ga-app", "S.E.2d": "se2d", "U.S.": "us"}
CITE = re.compile(r"(?<![\d.])(\d{1,4})\s+(Ga\. App\.|Ga\.|S\.\s?E\.\s?2d|U\.\s?S\.)\s+(\d{1,4})(?![\d-])")
NEGATIVE = re.compile(r"overrul|disapprov|abrogat|supersed|no longer (?:good|controlling|valid)|"
                      r"declin\w+ to follow|(?:is|are|was|were) (?:hereby )?(?:reversed|vacated)", re.I)


def extract(text):
    """Return {(volume, reporter, page): text just before the first use}."""
    out = collections.OrderedDict()
    for line in text.splitlines():
        for m in CITE.finditer(line):
            key = (int(m[1]), re.sub(r"\s", "", m[2]), int(m[3]))
            out.setdefault(key, line[max(0, m.start() - 70):m.start()].strip())
    return out


def match(cases, page):
    """Cases in one volume that start on the page."""
    return [c for c in cases if re.match(r"\d+", str(c["first_page"])) and
            int(re.match(r"\d+", str(c["first_page"]))[0]) == page]


def negative_near(text, volume, reporter, page, before=130, after=110):
    """Passages where the cite stands near an overruling or disapproving word."""
    rep = r"\s*".join(re.escape(ch) for ch in reporter)
    out = []
    for m in re.finditer(rf"\b{volume}\s*{rep},?\s*{page}\b", text):
        window = text[max(0, m.start() - before):m.end() + after]
        if NEGATIVE.search(window):
            out.append(window)
    return out


def fetch(cache, name, url):
    p = Path(cache) / name
    if not p.exists():
        r = subprocess.run(["curl", "-s", "-f", "-m", "120", "--retry", "2", "-o", str(p), url])
        if r.returncode:
            p.unlink(missing_ok=True)
            return None
    return json.loads(p.read_text())


def volume(cache, slug, v):
    return fetch(cache, f"m_{slug}_{v}.json", f"{BASE}/{slug}/{v}/CasesMetadata.json")


def opinion(cache, slug, v, name):
    j = fetch(cache, f"t_{slug}_{v}_{name}.json", f"{BASE}/{slug}/{v}/cases/{name}.json")
    return re.sub(r"\s+", " ", " ".join(o["text"] for o in j["casebody"]["opinions"])) if j else ""


def main():
    mode, skill, cache = sys.argv[1:4]
    os.makedirs(cache, exist_ok=True)
    text = "\n".join(p.read_text(encoding="utf-8") for p in sorted(Path(skill).rglob("*")) if p.suffix in (".md", ".csv"))
    cites, found, parallel = extract(text), {}, set()
    for (v, rep, page), before in cites.items():
        cases = volume(cache, SLUG[rep], v)
        hit = match(cases, page) if cases else []
        found[(v, rep, page)] = hit
        for c in hit:
            parallel.update(re.sub(r"\s", "", x["cite"]) for x in c["citations"])
    if mode == "cites":
        for (v, rep, page), before in cites.items():
            hit = found[(v, rep, page)]
            state = "MATCH" if hit else "PARALLEL" if f"{v}{rep}{page}" in parallel else "NOT IN ARCHIVE"
            print(state, f"{v} {rep} {page}", "|", before[-60:], "|",
                  "; ".join(f"{c['name_abbreviation']} ({c['decision_date']})" for c in hit))
        return
    first = [int(x) for x in sys.argv[4:6]] or [234, 140]
    targets = {k: v for k, v in found.items() if v and k[1] in ("Ga.", "Ga.App.")}
    for slug, lo, hi in (("ga", first[0], 302), ("ga-app", first[1], 342)):
        for v in range(lo, hi + 1):
            for c in volume(cache, slug, v) or []:
                for z in {re.sub(r"\s", "", x["cite"]) for x in c["cites_to"]}:
                    for (tv, rep, page) in targets:
                        if z == f"{tv}{rep}{page}":
                            for w in negative_near(opinion(cache, slug, v, c["file_name"]), tv, rep, page):
                                print(f"{tv} {rep} {page} <- {c['name_abbreviation']} {c['citations'][0]['cite']} "
                                      f"({c['decision_date'][:4]}): {w}\n")


if __name__ == "__main__":
    main()
