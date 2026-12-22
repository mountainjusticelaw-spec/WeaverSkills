"""Check Georgia case citations in text files against a downloaded set of Georgia opinions.

Research script, not a validator check and not part of CI. Standard library only; no network.

Data: huggingface.co/datasets/docketx/us-caselaw-ga (CC0; CourtListener opinions repackaged).
Optional: clones of github.com/lexifina/united-states-georgia-caselaw and
united-states-georgia-appellate-caselaw (CC0; Harvard Caselaw Access Project, to about 2019).

    python3 -I ga_case_history.py build DATA_DIR ga.db
    python3 -I ga_case_history.py check ga.db PATH... [--cap CLONE ...] [--json OUT]

`check` reports, for each different "NNN Ga. NNN" or "NNN Ga. App. NNN":
  NAME     the parties given for that page do not appear just before the citation
  YEAR     the year in the citation is not the year of the decision
  UNKNOWN  neither source has the page as a citation
  TREATED  a later opinion uses overruled, disapproved, superseded or similar words of it

Every row is a lead to read, not a finding. A clean result is not a citator result: the script
sees only opinions that give the "Ga." or "Ga. App." page, misses criticism that does not, and
cannot tell whether an overruling was itself reversed or reaches the point cited.
"""
import argparse
import collections
import glob
import gzip
import json
import os
import re
import sqlite3
import subprocess
import zlib

IN_OPINION = re.compile(r"\b(\d{1,3})\s+Ga\.?\s*(App\.?)?,?\s*(\d{1,4})\b")
IN_TEXT = re.compile(r"\b(\d{1,3}) (Ga\. App\.|Ga\.) (\d{1,4})(?!\d)")
# The year is in the first parenthetical that ends in one, after any pin cite, division or parallel cite.
YEAR = re.compile(
    r"(?:(?! v\. )[^();\n]){0,40}(?:\((?![^()]*\b(?:1[89]|20)\d\d\))[^()]*\)(?:(?! v\. )[^();\n]){0,40}){0,5}"
    r"\([^()]{0,30}?\b((?:1[89]|20)\d\d)\)")
PAREN = r"\((?:[^()]|\([^()]*\))*\)"
AFTER = re.compile(
    r"^[^A-Za-z(]{0,40}(?:n\.? ?\d+[ ,]*|\(?[IVX]+\)?[ ,]*|" + PAREN + r"[ ,.;]*|[-–\d, ]+){0,9}[ ,]*\(?"
    r"((?:implicitly |partially |effectively )?"
    r"(?:overruled|disapproved|abrogated|superseded|reversed|vacated|rev['’]d)\b.{0,170})", re.I)
BEFORE = re.compile(
    r"\b(?:we|court|hereby|must|therefore|accordingly)\b.{0,90}?"
    r"\b(?:overrule|overruled|disapprove|disapproved|disavow)\b(?! on other)(.{0,420})$", re.I)
IS_BAD = re.compile(
    r"^(.{0,420}?)\b(?:is|are|be|were|was|hereby|has been|have been)\s+"
    r"(?:hereby |also |therefore |expressly |specifically |implicitly )*"
    r"(?:overruled|disapproved|disavowed|abrogated|superseded)\b", re.I)
SENTENCE = re.compile(
    r"[a-z)”\"]\.\s+(?:The|We|In|This|It|He|She|But|And|However|Here|For|On|Thus|Under|See|Because|As|At|"
    r"When|Moreover|Finally|Appellant|Defendant|Accordingly|\d+\.)\s")
COMMON = set("state the people united states georgia county city board dept department commission hospital services "
             "company bank ins insurance authority family association interest estate matter see also accord inc llc "
             "corp and for ltd".split())


def key(match):
    return f"{int(match[1])} {'Ga. App.' if 'App' in (match[2] or '') else 'Ga.'} {int(match[3])}"


def words(text):
    text = re.sub(r"[^a-z' ]", " ", text.lower().replace("’", "'"))
    return {w for w in text.split() if len(w) > 2 and w not in COMMON}


def build(data_dir, db_path):
    if os.path.exists(db_path):
        os.remove(db_path)
    db = sqlite3.connect(db_path)
    db.executescript("create table op(n integer primary key,title,court,date,text blob);create table cite(k,n int,pos int)")
    n = 0
    for name in sorted(glob.glob(os.path.join(data_dir, "*.jsonl.gz"))):
        with gzip.open(name, "rt", encoding="utf-8") as lines:
            for line in lines:
                row = json.loads(line)
                n += 1
                text = re.sub(r"\s+", " ", row["text"])
                db.execute("insert into op values(?,?,?,?,?)",
                           (n, row["title"], row["court"], row["date"], zlib.compress(text.encode(), 1)))
                db.executemany("insert into cite values(?,?,?)",
                               [(key(m), n, m.start()) for m in IN_OPINION.finditer(text)])
    db.execute("create index ck on cite(k)")
    db.commit()
    return n


def text_of(db, n):
    return zlib.decompress(db.execute("select text from op where n=?", (n,)).fetchone()[0]).decode()


def cap_index(clones):
    index = {}
    for clone in clones:
        show = subprocess.run(["git", "-C", clone, "show", "HEAD:decision-index.tsv"], capture_output=True, text=True, check=True)
        for line in show.stdout.splitlines():
            ref, path = line.split("\t")[:2]
            index.setdefault(ref, (clone, path))
    return index


def cap_cases(index, k):
    """Names and years of every decision that starts on the page (more than one can)."""
    if k not in index:
        return set(), set()
    clone, path = index[k]
    folder, name = path.rsplit("/", 1)
    stem = re.sub(r"(--cap-\d+)?\.md$", "", name)
    listing = subprocess.run(["git", "-C", clone, "ls-tree", "--name-only", "HEAD", folder + "/"], capture_output=True, text=True, check=True)
    names, years = set(), set()
    for item in listing.stdout.splitlines():
        if re.fullmatch(re.escape(stem) + r"(--cap-\d+)?\.md", item.rsplit("/", 1)[1]):
            body = subprocess.run(["git", "-C", clone, "show", "HEAD:" + item], capture_output=True, text=True, check=True).stdout
            for pattern in (r"^# (.*)$", r"^parties: (.*)$"):
                found = re.search(pattern, body, re.M)
                names |= words(found[1][:300]) if found else set()
            found = re.search(r'^decided: "?(\d{4})', body, re.M)
            years |= {found[1]} if found else set()
    return names, years


def names_from_later_opinions(db, k):
    names, years = collections.Counter(), collections.Counter()
    for n, pos in db.execute("select n,pos from cite where k=? limit 40", (k,)).fetchall():
        text = text_of(db, n)
        found = re.search(r"([A-Z][\w.&'’\- ]{1,40}) v\. ([A-Z][\w.&'’,\- ]{1,50}?),? ?$", text[max(0, pos - 100):pos])
        for word in (words(found[1]) | words(found[2])) if found else ():
            names[word] += 1
        cited = IN_OPINION.match(text[pos:pos + 40])
        year = re.match(r"[^()]{0,40}(?:\([^()]*\) ?){0,3}\(((?:1[89]|20)\d\d)\)", text[pos + cited.end():pos + 180]) if cited else None
        if year:
            years[year[1]] += 1
    return {w for w, _ in names.most_common(6)}, {y for y, _ in years.most_common(1)}


def treatment(db, k):
    """Passages in which a later opinion applies a negative word to the cited page."""
    rows, seen = [], set()
    query = "select c.n,c.pos,o.date,o.title,o.court from cite c join op o on o.n=c.n where c.k=? order by o.date desc"
    for n, pos, date, title, court in db.execute(query, (k,)).fetchall():
        if n in seen:
            continue
        text = text_of(db, n)
        cited = IN_OPINION.match(text[pos:pos + 40])
        rest = text[pos + cited.end():pos + 520]
        lead = text[max(0, pos - 520):pos]
        after, before, bad = AFTER.match(rest), BEFORE.search(lead), IS_BAD.match(rest)
        if after:
            passage = lead[-60:] + ">>" + rest[:after.end()]
        elif before and not SENTENCE.search(before[1]):
            passage = before[0][-330:] + ">>" + rest[:60]
        elif bad and not SENTENCE.search(bad[1]):
            passage = lead[-60:] + ">>" + bad[0][-330:]
        else:
            continue
        seen.add(n)
        rows.append({"date": date, "title": title[:80], "court": court, "passage": passage})
    return rows


def citations(paths):
    found = collections.OrderedDict()
    for path in paths:
        files = [path] if os.path.isfile(path) else sorted(
            os.path.join(folder, f) for folder, _, names in os.walk(path) for f in names if f.endswith((".md", ".csv")))
        for name in files:
            if os.sep + "evals" + os.sep in name:
                continue
            with open(name, encoding="utf-8") as handle:
                text = handle.read()
            for m in IN_TEXT.finditer(text):
                year = YEAR.match(text[m.end():m.end() + 220])
                lead = text[max(0, m.start() - 220):m.start()].split("\n")[-1]
                found.setdefault(key(m), []).append((f"{name}:{text.count(chr(10), 0, m.start()) + 1}", lead, year and year[1]))
    return found


def check(db, paths, clones=()):
    index, report = cap_index(clones), {}
    for k, places in citations(paths).items():
        names, years = cap_cases(index, k)
        if not names:
            names, years = names_from_later_opinions(db, k)
        flags = []
        if not names:
            flags.append("UNKNOWN")
        elif any(not names & words(lead) for _, lead, _ in places):
            flags.append("NAME")
        if years and any(year and year not in years for _, _, year in places):
            flags.append("YEAR")
        treated = treatment(db, k)
        if treated:
            flags.append("TREATED")
        report[k] = {"flags": flags, "names": sorted(names), "years": sorted(years), "places": [p for p, _, _ in places], "treated": treated}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("build")
    one.add_argument("data_dir")
    one.add_argument("db")
    two = commands.add_parser("check")
    two.add_argument("db")
    two.add_argument("paths", nargs="+")
    two.add_argument("--cap", action="append", default=[])
    two.add_argument("--json")
    args = parser.parse_args()
    if args.command == "build":
        print(build(args.data_dir, args.db), "opinions")
        return
    report = check(sqlite3.connect(args.db), args.paths, args.cap)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(report, handle, indent=1)
    counts = collections.Counter(flag for row in report.values() for flag in row["flags"])
    print(len(report), "citations;", sum(not row["flags"] for row in report.values()), "clear;", dict(counts))
    for k, row in report.items():
        if row["flags"]:
            print(f"{'/'.join(row['flags'])}\t{k}\t{' '.join(row['names'][:4])}\t{row['places'][0]}")
            for item in row["treated"][:2]:
                print(f"\t{item['date']} {item['title']}: {item['passage'][:300]}")


if __name__ == "__main__":
    main()
