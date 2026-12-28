#!/usr/bin/env python3
"""Check Georgia reporter citations against later Georgia appellate opinions, through the data's end date.

Usage: python3 -I later_history.py SKILL_DIR DATA_DIR [FIRST_DATE]

DATA_DIR holds the opinions*.jsonl.gz files of the Hugging Face data set docketx/us-caselaw-ga
(CC0; Georgia Supreme Court and Court of Appeals opinions from CourtListener). The script reads
local files only and sends nothing.

For each Ga. and Ga. App. citation in the skill's .md and .csv files it prints how many later opinions
cite that page, the case name they give it, the date of the latest one, and every passage in which
overruling, disapproving, abrogating or superseding words follow the citation, or the citing court
uses its own overruling words in the same sentence ("we overrule X", "X is hereby disapproved"). FIRST_DATE (YYYY-MM-DD) limits the printed passages to later opinions.

Limits: this is a word search, not a citator. A printed passage is a lead to read, not a finding: one
opinion says State v. Almanza was "overruled in part" by a case that keeps its test. Silence is not
proof that a case is good law. The data set's card records a gap in opinions added in late 2026, and
federal opinions, statutes that supersede a case, and treatment by name or short-form cite ("254 Ga. at
376") are not seen. sources/research/2026-12-22-case-and-rule-check/ga_case_history.py, written the same
day in another session, does the same job with a prepared index; run both.
"""
import collections
import gzip
import json
import re
import sys
from pathlib import Path

CITE = re.compile(r"(?<![\d.])(\d{1,3})\s*(Ga\.?\s*App\.?|Ga\.)\s*(\d{1,4})(?![\d-])")
TREATED = re.compile(r"overrul|disapprov|abrogat|supersed|(?:rev[’']d|reversed|vacated)\b", re.I)
# The court's own words: "we overrule X" before the cite, "X ... is hereby disapproved" after it.
VOICE_BEFORE = re.compile(r"\bwe (?:\w+ ){0,3}(?:overrule|disapprove|disavow)\b", re.I)
VOICE_AFTER = re.compile(r"\b(?:is|are|be) (?:\w+ ){0,3}(?:overruled|disapproved|disavowed)\b|\bno longer (?:be )?followed\b", re.I)
SENTENCE = re.compile(r"(?<! v)(?<!Ga)(?<!App)(?<!Co)(?<!Inc)(?<!Ct)(?<!St)\. (?=[A-Z])")
NAME = re.compile(r"([A-Z][\w.,&’' -]{1,70}? v\. [A-Z][\w.,&’'() -]{1,70}?),?\s*$")


def key(m):
    return int(m[1]), "Ga. App." if "App" in m[2] else "Ga.", int(m[3])


def treated_after(text, end, reach=230):
    """Words said of the cited case: they follow its cite, before the next authority starts."""
    tail = text[end:end + reach]
    stop = re.search(r";|\. (?=[A-Z])(?<!Co\. )(?<!App\. )", tail)
    clause = tail[:stop.start()] if stop else tail
    m = TREATED.search(clause)
    # A second reporter cite before the word means the word describes another case.
    return bool(m) and not CITE.search(clause[:m.start()])


def voiced(before, after):
    """The citing court itself overrules or disapproves something in the same sentence as the cite."""
    return bool(VOICE_BEFORE.search(SENTENCE.split(before)[-1]) or VOICE_AFTER.search(SENTENCE.split(after)[0]))


def cites_in(skill):
    out = collections.OrderedDict()
    for p in sorted(Path(skill).rglob("*")):
        if p.suffix in (".md", ".csv"):
            for m in CITE.finditer(p.read_text(encoding="utf-8")):
                out.setdefault(key(m), p.name)
    return out


def opinions(data):
    for f in sorted(Path(data).glob("opinions*.jsonl.gz")):
        with gzip.open(f, "rt", encoding="utf-8") as fh:
            for line in fh:
                yield json.loads(line)


def scan(cites, docs, first="0000"):
    n, latest, names, notes = (collections.Counter(), {}, collections.defaultdict(collections.Counter),
                               collections.defaultdict(list))
    for d in docs:
        text, date, seen = d["text"], (d["date"] or "")[:10], set()
        for m in CITE.finditer(text):
            k = key(m)
            if k not in cites:
                continue
            seen.add(k)
            before = re.sub(r"\s+", " ", text[max(0, m.start() - 150):m.start()])
            nm = NAME.search(before)
            if nm:
                names[k][re.sub(r"^(?:See|Accord|Cf\.|In|But see|Compare)[ ,]+(?:also |e\.g\., )?", "", nm[1])] += 1
            flat = re.sub(r"\s+", " ", text[m.end():m.end() + 420])
            wide = re.sub(r"\s+", " ", text[max(0, m.start() - 420):m.start()])
            if date >= first and (treated_after(flat, 0) or voiced(wide, flat)):
                notes[k].append((date, d["title"], before[-90:] + m[0] + flat[:300]))
        for k in seen:
            n[k] += 1
            latest[k] = max(latest.get(k, ("", "")), (date, d["title"]))
    return n, latest, names, notes


def main():
    cites = cites_in(sys.argv[1])
    n, latest, names, notes = scan(cites, opinions(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else "0000")
    for k in sorted(cites, key=lambda x: (x[1], x[0], x[2])):
        cite = f"{k[0]} {k[1]} {k[2]}"
        top = names[k].most_common(1)
        print(f"{cite:20} {n[k]:5} later  {latest.get(k, ('-', ''))[0]:10}  {top[0][0] if top else '(no name read)'}  [{cites[k]}]")
        for date, title, passage in dict.fromkeys(notes[k]):
            print(f"      READ {date} {title[:60]}: ...{passage}")


if __name__ == "__main__":
    main()
