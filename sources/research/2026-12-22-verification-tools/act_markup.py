"""Print a Georgia act PDF as text with struck words as [-...-] and underlined (inserted) words as {+...+}.

Usage:
  python3 -I act_markup.py ACT.pdf > ACT.markup.txt

Needs pdfplumber (not in the standard library; pip install pdfplumber). Reads only the
named PDF; writes to standard output; opens no network connection.

Georgia acts as passed show deleted text struck through and new text underlined. pdftotext
drops both marks, so the text check_acts.py reads cannot show what an act changed. Here a
thin filled rectangle (under 1.5 points tall) drawn across a character decides its mark:
centred between 35% and 80% of the character's height from its top is a strike; between
80% and 125% is an underline. Checked on 2026-12-28 against the HB 1185 changes the
2026-12-22 repository scan read by hand. Does not cover: marks drawn as vector lines or
curves rather than rectangles, scanned PDFs, or acts that add a whole new Code section
without underlining it (read the act's instruction line, "by adding a new Code section").
"""
import sys

STRIKE, UNDER = "S", "U"
OPEN = {STRIKE: "[-", UNDER: "{+"}
CLOSE = {STRIKE: "-]", UNDER: "+}"}


def classify(ch, rects):
    """STRIKE, UNDER or "" for one character dict (x0, x1, top, bottom) against thin rectangles."""
    h = ch["bottom"] - ch["top"]
    cx = (ch["x0"] + ch["x1"]) / 2
    for r in rects:
        if r["x0"] - 0.5 <= cx <= r["x1"] + 0.5 and h:
            rel = ((r["top"] + r["bottom"]) / 2 - ch["top"]) / h
            if 0.35 <= rel <= 0.8:
                return STRIKE
            if 0.8 < rel <= 1.25:
                return UNDER
    return ""


def render_line(chars, rects):
    """One printed line from characters sorted left to right, with marks opened and closed."""
    out, cur, prev_x1 = "", "", None
    for ch in chars:
        visible = bool(ch["text"].strip())
        kind = classify(ch, rects) if visible else cur
        gap = visible and prev_x1 is not None and ch["x0"] - prev_x1 > 1.5
        if kind != cur:
            # A gap between two differently marked words goes outside both marks.
            out += CLOSE.get(cur, "") + (" " if gap else "") + OPEN.get(kind, "")
            cur = kind
        elif gap:
            out += " "
        out += ch["text"]
        prev_x1 = ch["x1"]
    return out + CLOSE.get(cur, "")


def main(path):
    import pdfplumber
    lines_out = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            rects = [r for r in page.rects if r["bottom"] - r["top"] < 1.5 and r["x1"] - r["x0"] > 2]
            rows = {}
            for ch in page.chars:
                rows.setdefault(round(ch["top"]), []).append(ch)
            for top in sorted(rows):
                lines_out.append(render_line(sorted(rows[top], key=lambda c: c["x0"]), rects))
    print("\n".join(lines_out))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
