"""Compare O.C.G.A. citations and stored statute text with a Georgia Code file.

Usage:
  python3 -I check_code.py ocga-code.jsonl.gz SKILLS_DIR [--library DIR]

ocga-code.jsonl.gz is the Georgia Commons release file; verify its published
SHA-256 first. Reads only; writes nothing and opens no network connection.

Covers: section numbers that are absent, repealed, reserved or redesignated in
the file; quotations of eight or more words on a line that cites a section; and,
with --library, stored section text that differs from the file. Does not cover:
acts later than the file, whether a section supports the statement it is cited
for, case law or court rules, a wrong section number on a line with no "§" or
"O.C.G.A.", or shorthand such as "-60 to -62". Quotations with under 60% of
their words matched are counted as not placed and are not listed.
"""
import argparse, difflib, gzip, json, pathlib, re
from collections import defaultdict

CITE = re.compile(r"(?<![\d.\w-])([1-9]\d?[A-Z]?)-(\d{1,2}[A-Z]?)-(\d{1,4}(?:\.\d{1,3})?)(?![\d-])")
HEAD = re.compile(r"^#{1,4} .*?§+ *(\d{1,2}[A-Z]?-\d{1,2}[A-Z]?-\d+(?:\.\d+)?)\.? *(.*)$", re.M)
SKIP = {"evals", "tests"}  # test fixtures hold invented section numbers


def words(text):
    return re.findall(r"[a-z0-9$]+", re.sub(r"[*_\\'’]", "", (text or "").lower()))


def load(path):
    by_section, ranges = defaultdict(list), []
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            by_section[rec["citation"].upper()].append(rec)
            if rec["range_end"]:
                ranges.append(rec)
    return by_section, ranges


def order(cite):
    return [(int(re.match(r"\d+", p).group()), p) for p in re.split(r"[-.]", cite)]


def status(cite, code, ranges):
    if cite in code:
        # A section can have several printings; the file lists the latest last.
        return code[cite][-1]["status"]
    for rec in ranges:
        a, b = rec["citation"], rec["range_end"]
        if cite.split("-")[:2] == a.split("-")[:2] and order(a) <= order(cite) <= order(b):
            return rec["status"]
    return "absent"


def files(root, suffixes):
    for p in sorted(pathlib.Path(root).rglob("*")):
        if p.is_file() and p.suffix in suffixes and not SKIP & set(p.relative_to(root).parts):
            yield p


def cites(root, code, ranges):
    seen, bare = defaultdict(list), defaultdict(list)
    for p in files(root, {".md", ".json", ".py", ".txt", ".csv", ".yaml"}):
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            marked = "§" in line or re.search(r"O\.?C\.?G\.?A", line)
            for m in CITE.finditer(line):
                (seen if marked else bare)["-".join(m.groups()).upper()].append(f"{p.relative_to(root)}:{n}")
    # A number on a line with no § or O.C.G.A. can be a date or a docket number, so
    # it counts as a citation only when the file holds a section with that number.
    for c, where in bare.items():
        if c in seen or c in code:
            seen[c] += where
    out = defaultdict(dict)
    for c, where in seen.items():
        out[status(c, code, ranges)][c] = where
    return out


def quotes(root, code):
    text = {c: [words(r["text"]) for r in v] for c, v in code.items()}
    exact, near, unplaced = 0, [], 0
    for p in files(root, {".md"}):
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            near_cites = {"-".join(m.groups()).upper() for m in CITE.finditer(line)} & set(text)
            if not near_cites or HEAD.match(line):
                continue
            for quoted in line.replace("“", '"').replace("”", '"').split('"')[1::2]:
                for part in re.split(r"\.\.\.|…|\[[^\]]*\]", quoted):
                    a, best, verbatim = words(part), (0, None), False
                    if len(a) < 8:
                        continue
                    for c in sorted(near_cites):
                        for b in text[c]:
                            # Exact means one unbroken run of the section's words. A ratio of 1.0
                            # below still lists every quoted word but can skip words of the Code.
                            if " ".join(a) in " ".join(b):
                                verbatim = True
                                break
                            blocks = [x for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks() if x.size >= 3]
                            if blocks and blocks[-1].b + blocks[-1].size - blocks[0].b <= len(a) * 1.6:
                                best = max(best, (sum(x.size for x in blocks) / len(a), c))
                        if verbatim:
                            break
                    if verbatim:
                        exact += 1
                    elif best[0] < 0.6:
                        unplaced += 1
                    else:
                        near.append(f"{p.relative_to(root)}:{n} § {best[1]} {best[0]:.2f} {part.strip()[:160]}")
    return exact, near, unplaced


def library(root, code):
    rows = []
    for p in files(root, {".md"}):
        t = p.read_text(encoding="utf-8", errors="ignore")
        heads = list(HEAD.finditer(t))
        for i, m in enumerate(heads):
            body = t[m.end(): heads[i + 1].start() if i + 1 < len(heads) else len(t)]
            body = re.sub(r"^(Source|Current|Note|>).*$", "", body, flags=re.M)
            rec = code.get(m.group(1).upper(), [None])[-1]
            if rec is None:
                rows.append((m.group(1), p.name, None, None))
                continue
            a, b = words(body), words(rec["text"])
            same = sum(x.size for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
            acts = re.findall(r"Ga\. L\. (?:202[4-9]), p[^;]*?/((?:HB|SB) \d+)", str(rec["history"]))
            rows.append((m.group(1), p.name, round(same / max(1, len(b)), 2), acts))
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("code"); ap.add_argument("skills"); ap.add_argument("--library")
    args = ap.parse_args()
    code, ranges = load(args.code)
    found = cites(args.skills, code, ranges)
    print("sections cited:", {k: len(v) for k, v in sorted(found.items())})
    for k in sorted(found):
        if k != "active":
            for c in sorted(found[k], key=order):
                print(f"{k:12} § {c}  {len(found[k][c])}x  {found[k][c][0]}")
    exact, near, unplaced = quotes(args.skills, code)
    print("quotations matched word for word:", exact, " close but different:", len(near), " not placed:", unplaced)
    print(*near, sep="\n")
    if args.library:
        rows = library(args.library, code)
        print("stored sections:", len(rows), " amended in 2024 or later:", sum(1 for r in rows if r[3]))
        for r in sorted(rows, key=lambda r: r[2] or 0):
            if r[3] or (r[2] or 0) < 0.98:
                print(f"§ {r[0]}  {r[1]}  share of Code text present {r[2]}  {', '.join(r[3] or [])}")
