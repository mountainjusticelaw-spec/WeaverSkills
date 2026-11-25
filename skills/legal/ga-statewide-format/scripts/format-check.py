#!/usr/bin/env python3
"""
Georgia court-document format checker.

Georgia has no single statewide pleading-paper rule. Document form
flows from O.C.G.A. § 9-11-10 (form of pleadings / caption), the
Uniform Superior Court Rules, the Uniform State Court Rules, and the
statewide e-filing standards. This checker validates the
claude-legal marketplace baseline that produces a clean, universally
acceptable Georgia filing:

  - Letter paper (8.5" x 11" / 12240 x 15840 DXA)
  - Margins >= 1" on all sides (1440 DXA)
  - Line spacing >= 1.5
  - Body font size >= 12pt (24 half-points)
  - Black ink only in the body
  - No highlighting
  - Footer contains PAGE and NUMPAGES fields

WeaverSkills adaptation: every section is checked (paper size, margins,
footer); footers count only when a section references them through
document.xml.rels; spacing and size inherited from styles.xml are resolved
(paragraph and character styles, basedOn chains, docDefaults, then Word's
built-in single spacing and 10 pt); navy text is a color marking; a
malformed .docx is reported as FAIL, not a traceback.

Usage:
    python3 format-check.py <path-to-docx>

Output: human-readable pass/warn/fail report.
Exit code: 0 if all pass, 1 if any fail.
"""

from __future__ import annotations

import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET

# WordprocessingML namespaces
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "pr": "http://schemas.openxmlformats.org/package/2006/relationships",
}
WORD_DEFAULT_LINE = 240  # single spacing when nothing sets it
WORD_DEFAULT_SZ = 20     # 10 pt when nothing sets it

# DXA constants
DXA_PER_INCH = 1440
LETTER_WIDTH_DXA = 12240  # 8.5"
LETTER_HEIGHT_DXA = 15840  # 11"
MIN_MARGIN_DXA = 1440  # 1"


@dataclass
class CheckResult:
    name: str
    status: str  # "PASS", "WARN", "FAIL"
    detail: str


def qn(tag: str) -> str:
    """Resolve a namespaced tag."""
    prefix, local = tag.split(":")
    return f"{{{NS[prefix]}}}{local}"


def load_part(zf: zipfile.ZipFile, path: str) -> ET.Element | None:
    """Parse an XML part from the .docx archive."""
    try:
        data = zf.read(path)
    except KeyError:
        return None
    return ET.fromstring(data)


def sections(root: ET.Element) -> list[ET.Element]:
    """Every section's properties, in document order."""
    return root.findall(f".//{qn('w:sectPr')}")


def _combine(name: str, per_section: list[CheckResult], missing: str) -> CheckResult:
    """One result for all sections: the worst status, naming each section that departs."""
    if not per_section:
        return CheckResult(name, "FAIL", missing)
    for status in ("FAIL", "WARN"):
        bad = [r.detail for r in per_section if r.status == status]
        if bad:
            return CheckResult(name, status, "; ".join(bad))
    n = len(per_section)
    return CheckResult(name, "PASS", per_section[0].detail + (f" (all {n} sections)" if n > 1 else ""))


def _int_attr(el: ET.Element, attr: str) -> int:
    try:
        return int(el.get(qn(attr), 0))
    except ValueError:
        return 0


def check_paper_size(root: ET.Element) -> CheckResult:
    results = []
    for i, sect in enumerate(sections(root), 1):
        label = f"Section {i}: " if len(sections(root)) > 1 else ""
        pg_sz = sect.find(qn("w:pgSz"))
        if pg_sz is None:
            results.append(CheckResult("Paper size", "FAIL", f"{label}No <w:pgSz> element found"))
            continue
        w, h = _int_attr(pg_sz, "w:w"), _int_attr(pg_sz, "w:h")
        if w == LETTER_WIDTH_DXA and h == LETTER_HEIGHT_DXA:
            results.append(CheckResult("Paper size", "PASS", f"Letter ({w} x {h} DXA)"))
        elif h == LETTER_WIDTH_DXA and w == LETTER_HEIGHT_DXA:
            results.append(CheckResult("Paper size", "WARN", f"{label}Letter in landscape orientation"))
        else:
            results.append(CheckResult("Paper size", "FAIL",
                                       f"{label}Expected 12240 x 15840 DXA (Letter), got {w} x {h}"))
    return _combine("Paper size", results, "No <w:sectPr> (section properties) found")


def check_margins(root: ET.Element) -> CheckResult:
    results = []
    for i, sect in enumerate(sections(root), 1):
        label = f"Section {i}: " if len(sections(root)) > 1 else ""
        pg_mar = sect.find(qn("w:pgMar"))
        if pg_mar is None:
            results.append(CheckResult("Margins", "FAIL", f"{label}No <w:pgMar> element found"))
            continue
        sides = {k: _int_attr(pg_mar, f"w:{k}") for k in ("top", "right", "bottom", "left")}
        small = {k: v for k, v in sides.items() if v < MIN_MARGIN_DXA}
        if not small:
            in_sides = {k: f"{v/DXA_PER_INCH:.2f}\"" for k, v in sides.items()}
            results.append(CheckResult("Margins", "PASS", f"All >= 1\": {in_sides}"))
        else:
            in_small = {k: f"{v/DXA_PER_INCH:.2f}\"" for k, v in small.items()}
            results.append(CheckResult("Margins", "FAIL", f"{label}Margins below 1\" minimum: {in_small}"))
    return _combine("Margins", results, "No <w:sectPr> (section properties) found")


class Styles:
    """Spacing and size inherited from styles.xml (docDefaults, styles, basedOn chains)."""

    def __init__(self, root: ET.Element | None):
        self.by_id: dict[str, ET.Element] = {}
        self.default_para: str | None = None
        self.default_line: int | None = None
        self.default_sz: int | None = None
        if root is None:
            return
        for st in root.findall(qn("w:style")):
            sid = st.get(qn("w:styleId"))
            if sid:
                self.by_id[sid] = st
            if st.get(qn("w:type")) == "paragraph" and st.get(qn("w:default")) in ("1", "true", "on"):
                self.default_para = sid
        defaults = root.find(qn("w:docDefaults"))
        if defaults is not None:
            self.default_line = _auto_line(defaults.find(f"{qn('w:pPrDefault')}/{qn('w:pPr')}/{qn('w:spacing')}"))
            self.default_sz = _sz(defaults.find(f"{qn('w:rPrDefault')}/{qn('w:rPr')}"))

    def _chain(self, sid: str | None):
        seen = set()
        while sid and sid in self.by_id and sid not in seen:
            seen.add(sid)
            st = self.by_id[sid]
            yield st
            based = st.find(qn("w:basedOn"))
            sid = based.get(qn("w:val")) if based is not None else None

    def line(self, pstyle: str | None) -> int:
        for st in self._chain(pstyle or self.default_para):
            v = _auto_line(st.find(f"{qn('w:pPr')}/{qn('w:spacing')}"))
            if v is not None:
                return v
        return self.default_line if self.default_line is not None else WORD_DEFAULT_LINE

    def size(self, rstyle: str | None, pstyle: str | None) -> int:
        for sid in (rstyle, pstyle or self.default_para):
            for st in self._chain(sid):
                v = _sz(st.find(qn("w:rPr")))
                if v is not None:
                    return v
        return self.default_sz if self.default_sz is not None else WORD_DEFAULT_SZ


def _auto_line(spacing: ET.Element | None) -> int | None:
    if spacing is None:
        return None
    line = spacing.get(qn("w:line"))
    if line and line.isdigit() and spacing.get(qn("w:lineRule"), "auto") == "auto":
        return int(line)
    return None


def _sz(rpr: ET.Element | None) -> int | None:
    if rpr is None:
        return None
    sz = rpr.find(qn("w:sz"))
    val = sz.get(qn("w:val")) if sz is not None else None
    return int(val) if val and val.isdigit() else None


def _val(parent: ET.Element | None, tag: str) -> str | None:
    el = parent.find(qn(tag)) if parent is not None else None
    return el.get(qn("w:val")) if el is not None else None


def check_line_spacing(root: ET.Element, styles: Styles | None = None) -> CheckResult:
    """
    Line spacing is expressed as w:spacing with w:line and w:lineRule.
    'auto' rule uses 240ths: 360 = 1.5x, 480 = 2x.

    Some paragraphs (footer, captions, cover pages) are legitimately
    single-spaced. Check the MODE (most common) spacing for body
    paragraphs.
    """
    from collections import Counter

    styles = styles or Styles(None)
    values: list[int] = []
    for p in root.iter(qn("w:p")):
        ppr = p.find(qn("w:pPr"))
        direct = _auto_line(ppr.find(qn("w:spacing")) if ppr is not None else None)
        values.append(direct if direct is not None else styles.line(_val(ppr, "w:pStyle")))
    if not values:
        return CheckResult("Line spacing", "FAIL", "No paragraphs found")
    counter = Counter(values)
    mode = counter.most_common(1)[0][0]
    mode_ratio = mode / 240
    min_value = min(values)
    min_ratio = min_value / 240
    if mode >= 360:
        if min_value >= 360:
            return CheckResult(
                "Line spacing",
                "PASS",
                f"Body spacing {mode_ratio:.2f}x (min {min_ratio:.2f}x)",
            )
        return CheckResult(
            "Line spacing",
            "PASS",
            f"Body spacing {mode_ratio:.2f}x (some footer/caption paragraphs at {min_ratio:.2f}x — expected)",
        )
    return CheckResult(
        "Line spacing",
        "FAIL",
        f"Body mode spacing {mode_ratio:.2f}x is below 1.5x",
    )


def check_font_size(root: ET.Element, styles: Styles | None = None) -> CheckResult:
    """
    Font size lives in <w:rPr><w:sz w:val="X"/> where X is half-points.
    12pt = 24 half-points. A run without one inherits from its character
    style, its paragraph style, docDefaults, then Word's 10 pt.
    """
    styles = styles or Styles(None)
    sizes: list[int] = []
    for p in root.iter(qn("w:p")):
        pstyle = _val(p.find(qn("w:pPr")), "w:pStyle")
        for r in p.iter(qn("w:r")):
            if r.find(qn("w:t")) is None:
                continue
            rpr = r.find(qn("w:rPr"))
            direct = _sz(rpr)
            sizes.append(direct if direct is not None else styles.size(_val(rpr, "w:rStyle"), pstyle))
    if not sizes:
        return CheckResult("Font size", "FAIL", "No text runs found")
    from collections import Counter

    counter = Counter(sizes)
    mode = counter.most_common(1)[0][0]
    min_size = min(sizes)
    if min_size >= 24:
        return CheckResult(
            "Font size",
            "PASS",
            f"All runs >= 12pt (min {min_size/2:.1f}pt; mode {mode/2:.1f}pt)",
        )
    if mode >= 24:
        return CheckResult(
            "Font size",
            "WARN",
            f"Some runs below 12pt (min {min_size/2:.1f}pt) but body mode is {mode/2:.1f}pt",
        )
    return CheckResult(
        "Font size",
        "FAIL",
        f"Body font appears below 12pt (mode {mode/2:.1f}pt)",
    )


def check_font_family(root: ET.Element) -> CheckResult:
    fonts = set()
    for rfonts in root.findall(f".//{qn('w:rFonts')}"):
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            v = rfonts.get(qn(attr))
            if v:
                fonts.add(v)
    if not fonts:
        return CheckResult(
            "Font family",
            "WARN",
            "No explicit font family declared",
        )
    acceptable = {
        "Times New Roman",
        "Times",
        "Cambria",
        "Palatino",
        "Palatino Linotype",
        "Garamond",
        "Book Antiqua",
        "Century Schoolbook",
        "Arial",  # sans-serif also accepted
    }
    used_acceptable = fonts & acceptable
    if used_acceptable:
        return CheckResult(
            "Font family",
            "PASS",
            f"Uses acceptable font(s): {sorted(used_acceptable)}",
        )
    return CheckResult(
        "Font family",
        "WARN",
        f"Non-standard fonts detected: {sorted(fonts)}. Prefer a serif (Times New Roman) or Arial for Georgia filings.",
    )


def check_no_color(root: ET.Element) -> CheckResult:
    """
    Black ink only in the body. Check for non-black text color and
    any highlighting.
    """
    violations: list[str] = []
    for color in root.findall(f".//{qn('w:color')}"):
        val = color.get(qn("w:val"), "auto")
        # Black only (WeaverSkills: navy 000080/00008B is a color marking)
        if val.lower() not in ("auto", "000000"):
            violations.append(f"color={val}")
    for hl in root.findall(f".//{qn('w:highlight')}"):
        val = hl.get(qn("w:val"), "none")
        if val not in ("none",):
            violations.append(f"highlight={val}")
    for shd in root.findall(f".//{qn('w:shd')}"):
        fill = shd.get(qn("w:fill"), "auto")
        if fill not in ("auto", "FFFFFF", "ffffff"):
            violations.append(f"shading={fill}")
    if not violations:
        return CheckResult("No color markings", "PASS", "No color text, highlight, or shading detected")
    unique = sorted(set(violations))
    if len(unique) <= 5:
        return CheckResult(
            "No color markings",
            "WARN",
            f"Color markings found: {unique}. Review — use color only when grayscale would make exhibits illegible.",
        )
    return CheckResult(
        "No color markings",
        "FAIL",
        f"{len(violations)} color markings found. Georgia filings should use black ink only in the body; color permitted only for exhibits that require it.",
    )


def section_footers(zf: zipfile.ZipFile, doc_root: ET.Element) -> list[list[str]]:
    """Footer parts each section displays, resolved through document.xml.rels.

    A section without its own footerReference continues the previous
    section's footers, as Word does.
    """
    rels = load_part(zf, "word/_rels/document.xml.rels")
    targets: dict[str, str] = {}
    if rels is not None:
        for rel in rels.findall(qn("pr:Relationship")):
            target = rel.get("Target", "")
            if rel.get("TargetMode") == "External" or not target:
                continue
            targets[rel.get("Id", "")] = target.lstrip("/") if target.startswith("/") else "word/" + target
    out: list[list[str]] = []
    previous: list[str] = []
    for sect in sections(doc_root):
        refs = [targets.get(ref.get(qn("r:id"), ""), "") for ref in sect.findall(qn("w:footerReference"))]
        own = [t for t in refs if t]
        previous = own if sect.findall(qn("w:footerReference")) else previous
        out.append(previous)
    return out


def check_footer_pagination(zf: zipfile.ZipFile, doc_root: ET.Element | None = None) -> CheckResult:
    """
    Verify every section displays the required footer:
      - PAGE field (current page number)
      - NUMPAGES field (total page count, for "of Y")
      - A document title on the left (non-pagination literal text)
    Only footer parts a section references count; an orphaned footer part does not.
    """
    if doc_root is None:
        doc_root = load_part(zf, "word/document.xml")
    per_section = section_footers(zf, doc_root) if doc_root is not None else []
    if not per_section or not any(per_section):
        return CheckResult("Footer pagination", "FAIL", "No footer is referenced by any section")
    results = []
    for i, parts in enumerate(per_section, 1):
        r = _check_footer_parts(zf, parts)
        if len(per_section) > 1 and r.status != "PASS":
            r = CheckResult(r.name, r.status, f"Section {i}: {r.detail}")
        results.append(r)
    return _combine("Footer pagination", results, "No footer is referenced by any section")


def _check_footer_parts(zf: zipfile.ZipFile, footer_parts: list[str]) -> CheckResult:
    if not footer_parts:
        return CheckResult("Footer pagination", "FAIL", "No footer part found")
    if not any(p in zf.namelist() for p in footer_parts):
        return CheckResult("Footer pagination", "FAIL", f"Referenced footer part missing: {footer_parts}")

    has_page = False
    has_numpages = False
    literal_text = ""

    for part in footer_parts:
        root = load_part(zf, part)
        if root is None:
            continue
        # Complex-field run: <w:instrText>PAGE</w:instrText>
        for instr in root.findall(f".//{qn('w:instrText')}"):
            text = (instr.text or "").strip().upper()
            if "NUMPAGES" in text:
                has_numpages = True
            elif "PAGE" in text:
                has_page = True
        # Simple-field: <w:fldSimple w:instr="PAGE"/>
        for fld in root.findall(f".//{qn('w:fldSimple')}"):
            instr = fld.get(qn("w:instr"), "").upper()
            if "NUMPAGES" in instr:
                has_numpages = True
            elif "PAGE" in instr:
                has_page = True
        # Literal text runs
        for t in root.findall(f".//{qn('w:t')}"):
            if t.text:
                literal_text += t.text

    if not has_page:
        return CheckResult(
            "Footer pagination",
            "FAIL",
            "No PAGE field found in any footer — add 'Page X of Y'",
        )
    if not has_numpages:
        return CheckResult(
            "Footer pagination",
            "FAIL",
            "Footer has PAGE but no NUMPAGES field — use 'Page X of Y', not just 'Page X'",
        )
    # Strip the expected pagination literals; anything left should be the title
    stripped = literal_text.replace("Page", "").replace("of", "").strip()
    if not stripped:
        return CheckResult(
            "Footer pagination",
            "FAIL",
            "Footer has 'Page X of Y' but no document title on the left",
        )
    preview = stripped if len(stripped) <= 60 else stripped[:57] + "..."
    return CheckResult(
        "Footer pagination",
        "PASS",
        f"Footer has title + 'Page X of Y' (title: '{preview}')",
    )


def run_checks(docx_path: Path) -> list[CheckResult]:
    if not docx_path.exists():
        return [CheckResult("File", "FAIL", f"File not found: {docx_path}")]
    if docx_path.suffix.lower() != ".docx":
        return [CheckResult("File", "FAIL", f"Not a .docx file: {docx_path}")]

    results: list[CheckResult] = []
    try:
        with zipfile.ZipFile(docx_path) as zf:
            doc_root = load_part(zf, "word/document.xml")
            if doc_root is None:
                return [CheckResult("Structure", "FAIL", "Missing word/document.xml")]
            styles = Styles(load_part(zf, "word/styles.xml"))

            results.append(check_paper_size(doc_root))
            results.append(check_margins(doc_root))
            results.append(check_line_spacing(doc_root, styles))
            results.append(check_font_family(doc_root))
            results.append(check_font_size(doc_root, styles))
            results.append(check_no_color(doc_root))
            results.append(check_footer_pagination(zf, doc_root))
    except (zipfile.BadZipFile, ET.ParseError, OSError, KeyError, ValueError) as exc:
        return [CheckResult("Structure", "FAIL", f"Not a readable .docx ({type(exc).__name__}: {exc})")]

    return results


def format_report(path: Path, results: list[CheckResult]) -> str:
    icon = {"PASS": "PASS", "WARN": "WARN", "FAIL": "FAIL"}
    lines = [f"Georgia Format Check: {path.name}", "=" * 60]
    for r in results:
        lines.append(f"  [{icon[r.status]:4}] {r.name}: {r.detail}")
    passes = sum(1 for r in results if r.status == "PASS")
    warns = sum(1 for r in results if r.status == "WARN")
    fails = sum(1 for r in results if r.status == "FAIL")
    lines.append("-" * 60)
    lines.append(f"  Summary: {passes} pass, {warns} warn, {fails} fail")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: format-check.py <path-to-docx>", file=sys.stderr)
        return 2
    path = Path(argv[1]).expanduser().resolve()
    results = run_checks(path)
    report = format_report(path, results)
    print(report)
    fails = sum(1 for r in results if r.status == "FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
