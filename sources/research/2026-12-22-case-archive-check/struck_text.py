#!/usr/bin/env python3
"""List struck-through (deleted) text in a born-digital bill PDF, line by line.

Usage: python3 -I struck_text.py ACT.pdf [ACT.pdf ...]
Deleted words print inside [- -]. Needs pdfplumber.

A bill PDF draws its strike-through as a thin line over the letters, so text extraction drops it
and repealed words read as current law. This script puts the marks back.

Limits: born-digital PDFs only, not scans. It finds deletions, not additions. A line that touches
text for another reason can be reported as a deletion, so read the page before relying on it.
"""
import re, sys


def strike(chars, rules):
    """Mark characters whose middle is crossed by a thin horizontal rule.

    chars: dicts with text, x0, x1, top, bottom on one line. rules: (x0, x1, y) tuples.
    Returns the marked line, or None if nothing is struck.
    """
    out, prev, any_struck = "", None, False
    for c in sorted(chars, key=lambda c: c["x0"]):
        height, middle = c["bottom"] - c["top"], (c["x0"] + c["x1"]) / 2
        hit = bool(c["text"].strip()) and any(
            x0 - .3 <= middle <= x1 + .3 and c["top"] + .30 * height <= y <= c["top"] + .78 * height
            for x0, x1, y in rules)
        gap = " " if prev and c["x0"] - prev["x1"] > 1.5 else ""
        out += gap + (f"\x01{c['text']}\x02" if hit else c["text"])
        any_struck, prev = any_struck or hit, c
    if not any_struck:
        return None
    out = re.sub(r"\x02(\s*)\x01", r"\1", out).replace("\x01", "[-").replace("\x02", "-]")
    return re.sub(r"\s+", " ", out).strip()


def scan(path):
    import pdfplumber
    with pdfplumber.open(path) as pdf:
        for number, page in enumerate(pdf.pages, 1):
            rules = [(o["x0"], o["x1"], (o["top"] + o["bottom"]) / 2) for o in list(page.rects) + list(page.lines)
                     if abs(o["bottom"] - o["top"]) <= 2 and abs(o["x1"] - o["x0"]) >= 1.5]
            rows = []
            for c in sorted(page.chars, key=lambda c: (c["bottom"], c["x0"])):
                if rows and abs(rows[-1][0] - c["bottom"]) < 2.5:
                    rows[-1][1].append(c)
                else:
                    rows.append((c["bottom"], [c]))
            for _, chars in rows:
                line = strike(chars, rules)
                if line:
                    yield number, line


if __name__ == "__main__":
    for path in sys.argv[1:]:
        count = 0
        for number, line in scan(path):
            count += 1
            print(f"{path} p{number}: {line}")
        print(f"# {path}: {count} lines with struck text")
