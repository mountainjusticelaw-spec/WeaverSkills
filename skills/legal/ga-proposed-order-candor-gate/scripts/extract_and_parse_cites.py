#!/usr/bin/env python3
"""Extract and parse the authorities, quotations and record cites in a Georgia filing.

First step of the candor gate. Reads one plain-text document (a proposed order, brief or
motion; convert PDF or Word to text first) and writes a JSON extraction that later steps
check against retrieved sources. It reads text only. It does not look anything up, does
not decide whether an authority exists, and cannot tell whether a case says what the
document says it says.

Extraction is pattern matching. It will miss unusual citation forms, so the output
includes a coverage block and warnings that point at text the patterns saw but could not
turn into an authority. A warning marked "blocking" must be cleared by a person reading
the document before the gate can pass.

Usage:
    extract_and_parse_cites.py DOCUMENT.txt [--out FILE] [--min-quote-words N]
                               [--record-index FILE] [--extra-quotes FILE]

DOCUMENT.txt may be "-" for standard input. Exit status is 0 on success and 2 when the
input cannot be read.

Standard library only (Python 3.10+).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

TOOL = {"name": "extract_and_parse_cites", "version": "0.1.0"}

# --------------------------------------------------------------------------- reporters

# (normalized label, regex source). Longest and most specific first.
REPORTERS = [
    ("Ga. App.", r"Ga\.\s?App\."),
    ("Ga.", r"Ga\."),
    ("S.E.3d", r"S\.\s?E\.\s?3d|SE3d"),
    ("S.E.2d", r"S\.\s?E\.\s?2d|SE2d"),
    ("S.E.", r"S\.\s?E\.(?!\s?[23]d)"),
    ("F.4th", r"F\.\s?4th"),
    ("F.3d", r"F\.\s?3d"),
    ("F.2d", r"F\.\s?2d"),
    ("F. Supp. 3d", r"F\.\s?Supp\.\s?3d"),
    ("F. Supp. 2d", r"F\.\s?Supp\.\s?2d"),
    ("F. Supp.", r"F\.\s?Supp\.(?!\s?[23]d)"),
    ("F. App'x", r"F\.\s?App['’]x"),
    ("U.S.", r"U\.\s?S\."),
    ("S. Ct.", r"S\.\s?Ct\."),
    ("L. Ed. 2d", r"L\.\s?Ed\.\s?2d"),
    ("L. Ed.", r"L\.\s?Ed\.(?!\s?2d)"),
    ("WL", r"WL"),
]
REPORTER_ALT = "|".join(f"(?:{src})" for _, src in REPORTERS)
REPORTER_LOOKUP = [(label, re.compile(f"^(?:{src})$")) for label, src in REPORTERS]

ANCHOR = re.compile(
    rf"(?<![\w.])(?P<vol>\d{{1,4}})\s+(?P<rep>{REPORTER_ALT})\s+(?P<page>\d{{1,9}})(?!\d)"
)
SHORT_ANCHOR = re.compile(
    rf"(?<![\w.])(?P<vol>\d{{1,4}})\s+(?P<rep>{REPORTER_ALT})\s+at\s+(?P<pin>\d{{1,5}})(?!\d)"
)

PIN_RE = re.compile(r",?\s*(?P<pin>\d{1,5}(?:\s*[-–]\s*\d{1,5})?)(?![\d])")
HEADNOTE_RE = re.compile(r"\s*\((?P<hn>\d{1,3})\)(?:\s*\([a-z]\))*")
YEAR_RE = re.compile(r"\s*\((?P<court>[^()]{0,40}?)?\s*(?P<year>(?:1[89]|20)\d{2})\)")
PAREN_ANCHOR_RE = re.compile(rf"\s*\(\s*(?P<vol>\d{{1,4}})\s+(?P<rep>{REPORTER_ALT})\s+(?P<page>\d{{1,9}})(?!\d)")
COMMA_ANCHOR_RE = re.compile(rf",\s*(?P<vol>\d{{1,4}})\s+(?P<rep>{REPORTER_ALT})\s+(?P<page>\d{{1,9}})(?!\d)")

COURT_HINT = {
    "Ga.": "Supreme Court of Georgia",
    "Ga. App.": "Court of Appeals of Georgia",
    "U.S.": "Supreme Court of the United States",
    "S. Ct.": "Supreme Court of the United States",
    "L. Ed.": "Supreme Court of the United States",
    "L. Ed. 2d": "Supreme Court of the United States",
}

# Court named in a citation's own parenthetical, compared after punctuation and case are removed.
# Court of Appeals Rule 33.2 turns on which court decided the case, so a Georgia court named in the
# parenthetical must not be lost just because the reporter (a regional reporter, a WL number) is not
# one of the Georgia reporters.
PAREN_GA_APPEALS = {"ga ct app", "ga app", "ga court of appeals", "ga ct of app", "ga ct of appeals",
                    "ga ct appeals", "georgia court of appeals"}
PAREN_GA_SUPREME = {"ga", "ga sup ct", "ga supreme court", "ga s ct", "georgia supreme court"}

# Words that carry no weight when a short-form case name is matched to a full citation.
NAME_STOPWORDS = {"v", "of", "and", "the", "in", "ex", "rel", "re", "for", "inc", "co", "corp", "llc", "ltd",
                  "a", "an", "to", "at", "by", "per", "under", "see", "also", "cf"}

# One parenthetical after a citation; it may hold one level of inner parentheses, as in "(citing X, 5 Ga. 1 (1900))" or
# "(physical precedent only under Rule 33.2(a)(1))".
TRAILING_PAREN_RE = re.compile(r"[ \t]*\n?[ \t]*\(((?:[^()\n]|\([^()\n]*\)){1,200})\)")

SIGNALS = {
    "See", "see", "Accord", "accord", "Cf.", "cf.", "Compare", "compare", "But", "but",
    "Also", "also", "e.g.,", "E.g.,", "citing", "Citing", "quoting", "Quoting", "Contra", "contra",
    "Id.", "Further", "Moreover", "However", "Thus", "And", "Under", "Pursuant",
}
CONNECTORS = {"of", "and", "&", "for", "ex", "rel.", "re", "a/k/a", "d/b/a"}
ABBREVIATIONS = {"Inc.", "Co.", "Corp.", "Ltd.", "LLC.", "L.L.C.", "Mr.", "Mrs.", "Dr.", "Jr.", "Sr.", "No.", "St.", "Ga.", "Bros.", "Assn.", "Ass'n."}

# --------------------------------------------------------------------------- statutes and rules

STATUTE_PREFIX = re.compile(
    r"(?P<former>former\s+)?(?:O\.?\s?C\.?\s?G\.?\s?A\.?|Ga\.\s?Code\s+Ann\.|Code\s+(?:Ann\.\s+)?(?:Section|Sec\.|§)|Code\s+\d{4},)"
    r"\s*(?:§§?|Sections?)?\s*",
    re.IGNORECASE,
)
SECTION_RE = re.compile(r"\d{1,2}-\d{1,3}[A-Za-z]?-\d{1,3}(?:\.\d+)?")
PAREN_SUB_RE = re.compile(r"\s*\(((?:[A-Za-z]|\d{1,3}))\)")
CONNECTOR_RE = re.compile(r"\s*(?:,\s*(?:and\s+)?|;\s*|\s+and\s+|\s+or\s+|\s+through\s+|\s*[–-]\s+)")

SUBS = r"(?P<subs>(?:\s*\((?:[A-Za-z]|\d{1,2})\))*)"
RULE_PATTERNS = [
    ("ga_ct_app_rule", re.compile(
        r"(?:Court\s+of\s+Appeals\s+Rule|Ct\.?\s*App\.?\s*R(?:ule|\.)?|Ga\.?\s*Ct\.?\s*App\.?\s*R(?:ule|\.)?)\s*"
        r"(?P<num>\d{1,3}(?:\.\d+)?)" + SUBS)),
    ("ga_sup_ct_rule", re.compile(
        r"(?:Supreme\s+Court\s+Rule|Sup\.?\s*Ct\.?\s*R(?:ule|\.)?|Ga\.?\s*Sup\.?\s*Ct\.?\s*R(?:ule|\.)?)\s*"
        r"(?P<num>\d{1,3}(?:\.\d+)?)" + SUBS)),
    ("uscr", re.compile(
        r"(?:Uniform\s+(?P<set>Superior|State|Magistrate|Juvenile|Probate)\s+Court\s+Rule|"
        r"Unif\.?\s+(?P<set2>Super\.?|State)\s+Ct\.?\s+R(?:ule|\.)?|U\.?S\.?C\.?R\.?)\s*"
        r"(?P<num>\d{1,3}(?:\.\d+)?)" + SUBS)),
    ("grpc", re.compile(
        r"(?:Ga\.?\s*R(?:ules|\.)?\s*(?:of\s+)?Prof(?:essional|\.)?\s*Conduct|GRPC|Georgia\s+Rules\s+of\s+Professional\s+Conduct)\s*"
        r"(?:Rule\s*)?(?P<num>\d\.\d{1,2})" + SUBS)),
    ("grpc", re.compile(
        r"Rule\s+(?P<num>\d\.\d{1,2})\s+of\s+the\s+Georgia\s+Rules\s+of\s+Professional\s+Conduct" + SUBS)),
    ("fed_rule", re.compile(
        r"Fed\.\s?R\.\s?(?P<set>Civ|Crim|App)\.\s?P\.\s?(?P<num>\d{1,4}(?:\.\d+)?)" + SUBS)),
    ("fed_rule", re.compile(r"Fed\.\s?R\.\s?(?P<set>Evid)\.\s?(?P<num>\d{1,4})" + SUBS)),
]
CONST_RE = re.compile(
    r"(?P<doc>Ga\.\s?Const\.(?:\s+of\s+1983)?|U\.\s?S\.\s?Const\.)\s*,?\s*"
    r"(?:(?:art\.|Art\.|amend\.|Amend\.)\s*(?P<art>[IVXLC\d]+))"
    r"(?:\s*,\s*(?:§|Sec\.)\s*(?P<sec>[IVXLC\d]+))?"
    r"(?:\s*,\s*(?:¶|Para\.)\s*(?P<para>[IVXLC\d]+(?:\s*\(\w+\))?))?"
)

RECORD_RE = re.compile(
    r"\(\s*(?:(?:Vol\.|Volume)\s*(?P<vol>\d+)\s*,\s*)?(?P<prefix>R|T|Tr|Doc|Dkt|Ex|Exh)\.?\s*(?:at\s+)?"
    r"(?P<page>\d+)(?:\s*[-–]\s*(?P<end>\d+))?(?:\s*,\s*(?:[a-z]+\.?\s*)?\d+(?:\s*[-–]\s*\d+)?)*\s*\)"
)

ID_RE = re.compile(r"(?<![\w])(?:Id\.|Ibid\.)(?:\s*at\s+(?P<pin>\d{1,5}))?")
CASE_NAME_ONLY = re.compile(
    r"(?<![\w])(?P<left>[A-Z][\w.&'’\-]*(?:\s+(?:of|and|&|for|ex|rel\.)?\s*[A-Z][\w.&'’\-]*){0,5})\s+v\.\s+"
    r"(?P<right>[A-Z][\w.&'’\-]*(?:\s+(?:of|and|&|for|ex|rel\.)?\s*[A-Z][\w.&'’\-]*){0,5})"
)
IN_RE_NAME = re.compile(r"(?:In\s+re|Ex\s+parte|In\s+the\s+Matter\s+of)\s+[A-Z][\w.&'’\-]*(?:\s+(?:of|and|&)?\s*[A-Z][\w.&'’\-]*){0,5}")

BLOCKING_WARNINGS = {
    "UNCITED_CASE_NAME", "UNATTRIBUTED_QUOTE", "COVERAGE_MISMATCH_CASES", "COVERAGE_MISMATCH_STATUTES",
    "RECORD_CITE_UNKNOWN_PREFIX", "RECORD_CITE_OUT_OF_RANGE", "INDENTED_BLOCK_POSSIBLE_QUOTE",
    "CITE_WITHOUT_CASE_NAME", "ODD_QUOTE_MARKS", "SHORT_CITE_NO_ANTECEDENT", "SHORT_CITE_AMBIGUOUS",
    "ID_NO_ANTECEDENT",
}


# --------------------------------------------------------------------------- helpers

def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def reporter_label(raw: str) -> str:
    compact = re.sub(r"\s+", " ", raw.strip())
    for label, pattern in REPORTER_LOOKUP:
        if pattern.match(compact) or pattern.match(compact.replace(". ", ".")):
            return label
    return compact


def paragraph_spans(text: str) -> list[tuple[int, int]]:
    spans = []
    start = 0
    for match in re.finditer(r"\n\s*\n", text):
        spans.append((start, match.start()))
        start = match.end()
    spans.append((start, len(text)))
    return [(a, b) for a, b in spans if b > a]


def paragraph_of(spans: list[tuple[int, int]], pos: int) -> int:
    for index, (a, b) in enumerate(spans):
        if a <= pos <= b:
            return index
    return -1


def find_case_name(text: str, anchor_start: int) -> str | None:
    """Return the case name that immediately precedes a reporter anchor, or None."""
    window_start = max(0, anchor_start - 220)
    window = text[window_start:anchor_start]
    para_break = window.rfind("\n\n")
    if para_break != -1:
        window = window[para_break + 2:]
    window = window.replace("\n", " ")
    v_pos = window.rfind(" v. ")
    if v_pos == -1:
        match = None
        for match in IN_RE_NAME.finditer(window):
            pass
        if match and window[match.end():].strip(" ,") == "":
            return normalize_ws(match.group())
        return None
    right = window[v_pos + 4:].rstrip()
    right = right.rstrip(",").rstrip()
    if not right or len(right.split()) > 9 or re.search(r"[;()]", right):
        return None
    tokens = window[:v_pos].split()
    left: list[str] = []
    for token in reversed(tokens):
        bare = token.strip(",")
        if bare in SIGNALS:
            break
        ends_sentence = token.endswith((".", ";", ":", ")", ",")) and bare not in ABBREVIATIONS and bare not in CONNECTORS
        if token[:1].isupper() or bare in CONNECTORS:
            if ends_sentence and left:
                break
            left.append(token)
            if ends_sentence:
                break
        else:
            break
        if len(left) >= 7:
            break
    while left and left[-1] in CONNECTORS:
        left.pop()
    if not left:
        return None
    name = normalize_ws(" ".join(reversed(left)) + " v. " + right)
    return name


def parse_tail(text: str, pos: int, primary: dict) -> tuple[dict, int]:
    """Consume pinpoints, headnote numbers, parallel cites and the year after a primary anchor."""
    cites = [primary]
    pins: list[dict] = []
    headnotes: list[str] = []
    year = None
    court = None
    end = pos
    current = primary
    progressed = True
    while progressed:
        progressed = False
        m = PAREN_ANCHOR_RE.match(text, end)
        if m:
            current = {"volume": m["vol"], "reporter": reporter_label(m["rep"]), "page": m["page"]}
            cites.append(current)
            end = m.end()
            close = re.compile(r"\s*\)").match(text, end)
            if close:
                end = close.end()
            progressed = True
            continue
        m = COMMA_ANCHOR_RE.match(text, end)
        if m:
            current = {"volume": m["vol"], "reporter": reporter_label(m["rep"]), "page": m["page"]}
            cites.append(current)
            end = m.end()
            progressed = True
            continue
        m = YEAR_RE.match(text, end)
        if m:
            year = m["year"]
            court = normalize_ws(m["court"] or "") or None
            end = m.end()
            break
        m = HEADNOTE_RE.match(text, end)
        if m:
            headnotes.append(m["hn"])
            end = m.end()
            progressed = True
            continue
        m = PIN_RE.match(text, end)
        if m and not ANCHOR.match(text, m.start("pin")):
            pins.append({"reporter": current["reporter"], "pin": normalize_ws(m["pin"])})
            end = m.end()
            progressed = True
            continue
    return {"cites": cites, "pins": pins, "headnotes": headnotes, "year": year, "court": court}, end


def case_key(cite: dict) -> str:
    return f"{cite['volume']} {cite['reporter']} {cite['page']}"


def court_from_parenthetical(court: str | None) -> str | None:
    """The court a citation's parenthetical names. Georgia courts are normalized; any other text is kept as written."""
    if not court:
        return None
    compact = re.sub(r"[.\s]+", " ", court).strip().lower()
    if compact in PAREN_GA_APPEALS:
        return "Court of Appeals of Georgia"
    if compact in PAREN_GA_SUPREME:
        return "Supreme Court of Georgia"
    return normalize_ws(court)


def trailing_parentheticals(text: str, pos: int) -> list[str]:
    """Parentheticals that directly follow a citation, such as "(physical precedent only)". Stops at the first
    thing that is not a parenthetical, so a mark that belongs to the next citation is never read as this one's.

    A parenthetical that cites another authority ("(citing Doe, 100 Ga. 5 (1900))") is that authority's text, not a mark on
    this cite: it is stepped over, not collected, and a parenthetical after it is read as a parenthetical of this cite."""
    items: list[str] = []
    while True:
        m = TRAILING_PAREN_RE.match(text, pos)
        if not m:
            break
        pos = m.end()
        if ANCHOR.search(m.group(1)):
            continue
        items.append(normalize_ws(m.group(1)))
    return items


def name_tokens(name: str | None) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", (name or "").lower()) if t not in NAME_STOPWORDS}


def short_name_before(text: str, start: int) -> str | None:
    """The case name written before a short cite, such as "Beta" in "See Beta, 300 Ga. at 22". Reads leftward from the
    comma and stops at a signal, a number, or the end of the previous sentence."""
    before = text[max(0, start - 90):start].replace("\n", " ")
    comma = re.search(r",\s*$", before)
    if not comma:
        return None
    name: list[str] = []
    for token in reversed(before[:comma.start()].split()):
        core = token.rstrip(",;:")
        bare = core.strip("()[]“”\"")
        if not bare or bare in SIGNALS or len(name) >= 5:
            break
        if bare in CONNECTORS:
            name.append(bare)
            continue
        if not bare[:1].isupper():
            break
        if core.endswith(".") and core not in ABBREVIATIONS and name:
            break
        name.append(bare)
    return normalize_ws(" ".join(reversed(name))) if name else None


def leading_int(value: str | None) -> int | None:
    m = re.match(r"\d+", value or "")
    return int(m.group()) if m else None


def matching_page(case: dict, short: dict) -> int | None:
    for cite in case["citations"]:
        if cite["volume"] == short["volume"] and cite["reporter"] == short["reporter"]:
            return leading_int(cite["page"])
    return None


def one_cite_per_authority(short: dict, candidates: list[dict]) -> list[dict]:
    """A case cited in full twice is still one case. Keep one full cite per authority key: preferably one that comes
    before the short form, then one that carries a case name, then the nearest. Order of first appearance is kept."""
    start = short["span"][0]

    def rank(c: dict):
        before = c["span"][1] <= start
        return (before, bool(c.get("case_name")), c["span"][1] if before else -c["span"][1])

    best: dict[str, dict] = {}
    for c in candidates:
        if c["key"] not in best or rank(c) > rank(best[c["key"]]):
            best[c["key"]] = c
    return list(best.values())


def resolve_short(short: dict, candidates: list[dict]) -> dict | None:
    """Pick the one full citation a short form refers to, or None. With two or more full citations sharing the volume
    and reporter, the short form's name picks one; failing that, a pinpoint that falls before a case's first page rules
    that case out. A name that fits none of them is never overridden by the pinpoint."""
    if len(candidates) <= 1:
        return candidates[0] if candidates else None
    remaining = candidates
    tokens = name_tokens(short.get("short_name"))
    if tokens:
        remaining = [c for c in candidates if tokens <= name_tokens(c.get("case_name"))]
        if not remaining:
            return None
    if len(remaining) > 1:
        pin = leading_int(short.get("pinpoint"))
        if pin is not None:
            remaining = [c for c in remaining if (matching_page(c, short) or 0) <= pin] or remaining
    return remaining[0] if len(remaining) == 1 else None


# --------------------------------------------------------------------------- extraction

def extract_cases(text: str) -> tuple[list[dict], list[tuple[int, int]]]:
    """Full citations in document order. Returns the cases and the character spans they cover."""
    cases: list[dict] = []
    covered: list[tuple[int, int]] = []
    pos = 0
    while True:
        m = ANCHOR.search(text, pos)
        if not m:
            break
        primary = {"volume": m["vol"], "reporter": reporter_label(m["rep"]), "page": m["page"]}
        tail, end = parse_tail(text, m.end(), primary)
        name = find_case_name(text, m.start())
        reporters = [c["reporter"] for c in tail["cites"]]
        court_hint = next((COURT_HINT[r] for r in reporters if r in COURT_HINT), None)
        if court_hint is None:
            court_hint = court_from_parenthetical(tail["court"])
        cases.append({
            "kind": "full",
            "raw": normalize_ws(text[m.start():end]),
            "case_name": name,
            "citations": tail["cites"],
            "pinpoints": tail["pins"],
            "headnotes": tail["headnotes"],
            "year": tail["year"],
            "court_hint": court_hint,
            "trailing_parentheticals": trailing_parentheticals(text, end),
            "key": case_key(tail["cites"][0]),
            "span": [m.start(), end],
        })
        covered.append((m.start(), end))
        pos = max(end, m.end())
    return cases, covered


def extract_short_cases(text: str, covered: list[tuple[int, int]]) -> list[dict]:
    shorts = []
    for m in SHORT_ANCHOR.finditer(text):
        if any(a <= m.start() < b for a, b in covered):
            continue
        shorts.append({
            "kind": "short",
            "raw": normalize_ws(text[m.start():m.end()]),
            "short_name": short_name_before(text, m.start()),
            "volume": m["vol"], "reporter": reporter_label(m["rep"]), "pinpoint": m["pin"],
            "span": [m.start(), m.end()],
        })
    return shorts


def parse_statute_body(text: str, pos: int) -> tuple[list[dict], int]:
    items: list[dict] = []
    current: dict | None = None
    end = pos
    cursor = pos
    while True:
        m = SECTION_RE.match(text, cursor)
        if m:
            current = {"section": m.group(), "subsections": []}
            items.append(current)
            cursor = m.end()
            end = cursor
            path = ""
            while True:
                sm = PAREN_SUB_RE.match(text, cursor)
                if not sm:
                    break
                path += f"({sm.group(1)})"
                cursor = sm.end()
                end = cursor
            if path:
                current["subsections"].append(path)
        else:
            sm = PAREN_SUB_RE.match(text, cursor) if current else None
            if not sm:
                break
            path = ""
            while sm:
                path += f"({sm.group(1)})"
                cursor = sm.end()
                end = cursor
                sm = PAREN_SUB_RE.match(text, cursor)
            current["subsections"].append(path)  # type: ignore[index]
        cm = CONNECTOR_RE.match(text, cursor)
        if not cm:
            break
        after = cm.end()
        if SECTION_RE.match(text, after) or (current and PAREN_SUB_RE.match(text, after)):
            cursor = after
            continue
        break
    return items, end


def extract_statutes(text: str) -> list[dict]:
    statutes = []
    cursor = 0
    while True:
        m = STATUTE_PREFIX.search(text, cursor)
        if not m:
            break
        items, end = parse_statute_body(text, m.end())
        if not items:
            cursor = m.end()
            continue
        former = bool(m.group("former")) or bool(re.match(r"Code\s+\d{4},", m.group()))
        for item in items:
            statutes.append({
                "kind": "statute",
                "raw": normalize_ws(text[m.start():end]),
                "section": item["section"],
                "subsections": item["subsections"],
                "key": f"OCGA {item['section']}",
                "former_code_form": bool(former),
                "span": [m.start(), end],
            })
        cursor = max(end, m.end())
    return statutes


def extract_rules(text: str) -> list[dict]:
    rules = []
    taken: list[tuple[int, int]] = []
    for kind, pattern in RULE_PATTERNS:
        for m in pattern.finditer(text):
            if any(a <= m.start() < b for a, b in taken):
                continue
            num = m.group("num")
            subs = normalize_ws(m.groupdict().get("subs") or "").replace(" ", "")
            if kind == "ga_ct_app_rule":
                key = f"Ct. App. R. {num}"
            elif kind == "ga_sup_ct_rule":
                key = f"Sup. Ct. R. {num}"
            elif kind == "uscr":
                court_set = (m.groupdict().get("set") or m.groupdict().get("set2") or "Superior")
                court_set = "State" if court_set.lower().startswith("state") else court_set.rstrip(".").title()
                key = f"Unif. {'Super.' if court_set.startswith('Super') else court_set} Ct. R. {num}"
            elif kind == "grpc":
                key = f"GRPC {num}"
            else:
                key = f"Fed. R. {m.group('set')}. {'P. ' if m.group('set') != 'Evid' else ''}{num}".replace("Evid.. ", "Evid. ")
            rules.append({
                "kind": kind, "raw": normalize_ws(m.group()), "number": num, "subdivision": subs or None,
                "key": key, "span": [m.start(), m.end()],
            })
            taken.append((m.start(), m.end()))
    for m in CONST_RE.finditer(text):
        label = normalize_ws(m.group())
        rules.append({"kind": "constitution", "raw": label, "number": None, "subdivision": None,
                      "key": "CONST " + label, "span": [m.start(), m.end()]})
    rules.sort(key=lambda r: r["span"][0])
    return rules


def extract_record_cites(text: str, record_index: dict | None) -> tuple[list[dict], list[dict]]:
    cites, warnings = [], []
    for m in RECORD_RE.finditer(text):
        prefix = m["prefix"]
        page = int(m["page"])
        end_page = int(m["end"]) if m["end"] else None
        cite = {"raw": normalize_ws(m.group()), "prefix": prefix, "page": page, "end_page": end_page,
                "volume": m["vol"], "span": [m.start(), m.end()]}
        cites.append(cite)
        if record_index is not None:
            entry = record_index.get(prefix)
            if entry is None:
                warnings.append({"code": "RECORD_CITE_UNKNOWN_PREFIX", "detail": f"{cite['raw']}: prefix '{prefix}' is not in the record index"})
            else:
                limit = entry.get("max_page")
                if limit is not None and (page > limit or (end_page or 0) > limit):
                    warnings.append({"code": "RECORD_CITE_OUT_OF_RANGE", "detail": f"{cite['raw']}: record index says {prefix} ends at page {limit}"})
    return cites, warnings


def scan_double_quotes(para: str) -> tuple[list[tuple[int, int]], bool]:
    """Outermost double-quoted passages of one paragraph as (open, close + 1) offsets, and whether the marks balance.

    A curly opening mark opens, a curly closing mark closes, and a straight mark opens when it follows whitespace, an
    opening bracket or a dash and closes otherwise. Marks nested inside a passage stay inside it, so a quotation that
    quotes another passage is one quotation. Single marks are apostrophes or inner quotations and are never delimiters.
    An unclosed mark or a closing mark with nothing open means the pairing cannot be trusted: the caller reads nothing
    from that paragraph and says so."""
    passages: list[tuple[int, int]] = []
    stack: list[int] = []
    for i, ch in enumerate(para):
        if ch == "“":
            stack.append(i)
        elif ch == "”":
            if not stack:
                return passages, False
            start = stack.pop()
            if not stack:
                passages.append((start, i + 1))
        elif ch == '"':
            before = para[i - 1] if i else " "
            if before.isspace() or before in "([{—–-":
                stack.append(i)
            else:
                if not stack:
                    return passages, False
                start = stack.pop()
                if not stack:
                    passages.append((start, i + 1))
    return passages, not stack


def extract_quotes(text: str, spans: list[tuple[int, int]], min_words: int, warnings: list[dict]) -> list[dict]:
    quotes = []
    for a, b in spans:
        para = text[a:b]
        passages, balanced = scan_double_quotes(para)
        if not balanced:
            warnings.append({"code": "ODD_QUOTE_MARKS", "detail": f"Paragraph at offset {a} has quotation marks that do not pair (an unclosed or unopened mark); quotations in it were not extracted. Read it."})
        else:
            for start, end in passages:
                inner = para[start + 1:end - 1]
                words = [w for w in re.split(r"\s+", inner.replace("…", " ").replace(". . .", " ")) if w]
                if len(words) < min_words:
                    continue
                quotes.append({
                    "text": normalize_ws(inner), "word_count": len(words), "block": False,
                    "span": [a + start, a + end],
                })
        for block in re.finditer(r"(?:^|\n)((?:>[^\n]*\n?)+)", para):
            body = normalize_ws(re.sub(r"^\s*>\s?", "", block.group(1), flags=re.M))
            if len(body.split()) >= min_words:
                quotes.append({"text": body, "word_count": len(body.split()), "block": True,
                               "span": [a + block.start(1), a + block.end(1)]})
        lines = [ln for ln in para.split("\n") if ln.strip()]
        if lines and all(re.match(r"^(?: {4,}|\t)", ln) for ln in lines) and len(para.split()) >= 25 and not para.lstrip().startswith(">"):
            warnings.append({"code": "INDENTED_BLOCK_POSSIBLE_QUOTE",
                             "detail": f"Indented block at offset {a} may be a block quotation (first words: '{normalize_ws(para)[:60]}'). Supply it with --extra-quotes if it is quoted authority."})
    quotes.sort(key=lambda q: q["span"][0])
    return quotes


def link_quotes(quotes: list[dict], occurrences: list[dict], spans: list[tuple[int, int]], warnings: list[dict]) -> None:
    for q in quotes:
        qs, qe = q["span"]
        para = paragraph_of(spans, qs)
        best = None
        for occ in occurrences:
            os_, oe = occ["span"]
            if paragraph_of(spans, os_) != para:
                continue
            if os_ >= qe:
                gap, side = os_ - qe, "following"
            elif oe <= qs:
                gap, side = qs - oe, "preceding"
            else:
                continue
            if gap > 250:
                continue
            rank = (gap, 0 if side == "following" else 1)
            if best is None or rank < best[0]:
                best = (rank, occ, side, gap)
        if best is None:
            q["authority_id"] = None
            q["authority_key"] = None
            q["record_cite_id"] = None
            q["attribution"] = "none"
            warnings.append({"code": "UNATTRIBUTED_QUOTE", "detail": f"Quotation with no citation within 250 characters ('{q['text'][:70]}...'). Authority quotation needs a cite; record quotation needs a record cite."})
        else:
            _, occ, side, gap = best
            quality = "_near" if gap <= 40 else "_far"
            if occ.get("record"):
                q["authority_id"] = None
                q["authority_key"] = None
                q["record_cite_id"] = occ["id"]
                q["attribution"] = f"record_{side}{quality}"
            else:
                q["authority_id"] = occ["id"]
                q["authority_key"] = occ.get("key")
                q["record_cite_id"] = None
                q["attribution"] = f"inferred_{side}{quality}"


def build(text: str, min_quote_words: int = 6, record_index: dict | None = None, extra_quotes: list[dict] | None = None) -> dict:
    warnings: list[dict] = []
    spans = paragraph_spans(text)
    cases, covered = extract_cases(text)
    shorts = extract_short_cases(text, covered)
    statutes = extract_statutes(text)
    rules = extract_rules(text)

    for idx, c in enumerate(cases, 1):
        c["id"] = f"C{idx}"
    for idx, s in enumerate(statutes, 1):
        s["id"] = f"S{idx}"
    for idx, r in enumerate(rules, 1):
        r["id"] = f"RL{idx}"
    for idx, s in enumerate(shorts, 1):
        s["id"] = f"SC{idx}"

    # A short form refers to a full cite with the same volume and reporter. When several full cites share them,
    # the short form's name (then its pinpoint) must pick one. A short form that cannot be tied to exactly one
    # full cite stays unresolved and blocks: it is never attached to a case by guesswork.
    for s in shorts:
        candidates = [c for c in cases if c["citations"][0]["volume"] == s["volume"] and c["citations"][0]["reporter"] == s["reporter"]]
        if not candidates:
            candidates = [c for c in cases if any(x["volume"] == s["volume"] and x["reporter"] == s["reporter"] for x in c["citations"])]
        candidates = one_cite_per_authority(s, candidates)
        match = resolve_short(s, candidates)
        s["candidates"] = [c["key"] for c in candidates]
        s["resolved_to"] = match["id"] if match else None
        s["key"] = match["key"] if match else None
        if not candidates:
            warnings.append({"code": "SHORT_CITE_NO_ANTECEDENT", "detail": f"Short cite '{s['raw']}' has no matching full citation in the document."})
        elif match is None:
            named = f" (name read before it: '{s['short_name']}')" if s.get("short_name") else " (no case name before it)"
            warnings.append({"code": "SHORT_CITE_AMBIGUOUS", "detail": f"Short cite '{s['raw']}'{named} could refer to any of {', '.join(s['candidates'])}; the extractor will not choose. Read the document and supply the case name."})

    occurrences = sorted(
        [{**c, "id": c["id"]} for c in cases] + [{**s, "id": s["id"]} for s in statutes] + [{**r, "id": r["id"]} for r in rules] + [{**s, "id": s["id"]} for s in shorts if s.get("resolved_to")],
        key=lambda o: o["span"][0],
    )

    # "Id." refers to the authority cited just before it. An unresolved short cite counts as that authority, so an
    # "Id." after one is unresolved too rather than borrowing an earlier case.
    antecedent_pool = sorted(
        occurrences + [{"id": s["id"], "key": None, "span": s["span"], "unresolved": s["raw"]} for s in shorts if not s.get("resolved_to")],
        key=lambda o: o["span"][0],
    )
    ids: list[dict] = []
    for m in ID_RE.finditer(text):
        prior = [o for o in antecedent_pool if o["span"][1] <= m.start()]
        antecedent = max(prior, key=lambda o: o["span"][1]) if prior else None
        resolvable = antecedent is not None and not antecedent.get("unresolved")
        entry = {"kind": "id", "raw": normalize_ws(m.group()), "pinpoint": m["pin"], "span": [m.start(), m.end()],
                 "resolved_to": (antecedent.get("resolved_to") or antecedent["id"]) if resolvable else None,
                 "key": antecedent.get("key") if resolvable else None}
        entry["id"] = f"ID{len(ids) + 1}"
        ids.append(entry)
        if antecedent is None:
            warnings.append({"code": "ID_NO_ANTECEDENT", "detail": f"'{entry['raw']}' appears before any authority."})
        elif not resolvable:
            warnings.append({"code": "ID_NO_ANTECEDENT", "detail": f"'{entry['raw']}' follows the short cite '{antecedent['unresolved']}', which could not be tied to one full citation, so what it refers to is unknown."})
            antecedent_pool.append({"id": entry["id"], "key": None, "span": entry["span"], "unresolved": antecedent["unresolved"]})
        else:
            occurrences.append({"id": entry["id"], "key": entry["key"], "span": entry["span"]})
            antecedent_pool.append({"id": entry["id"], "key": entry["key"], "span": entry["span"]})
    occurrences.sort(key=lambda o: o["span"][0])

    # Case names that were not tied to a reporter cite.
    named = [(c["span"][0] - 1, c["span"][1]) for c in cases]
    for m in CASE_NAME_ONLY.finditer(text):
        name = normalize_ws(m.group())
        if any(a <= m.start() <= b or a <= m.end() <= b for a, b in named):
            continue
        tail = text[m.end():m.end() + 60]
        if SHORT_ANCHOR.match(tail.lstrip(", ")) or ANCHOR.match(tail.lstrip(", ")):
            continue
        if any(c["case_name"] and c["case_name"].startswith(name.split(" v. ")[0]) and c["case_name"].endswith(name.split(" v. ")[1]) for c in cases if c["case_name"]):
            continue  # short-name reference to a case already cited in full
        warnings.append({"code": "UNCITED_CASE_NAME", "detail": f"Case name '{name}' appears without a reporter citation (offset {m.start()}). A name with no cite cannot be verified."})
    for c in cases:
        if not c["case_name"]:
            warnings.append({"code": "CITE_WITHOUT_CASE_NAME", "detail": f"Citation '{c['raw']}' has no case name the extractor could read."})
    for s in statutes:
        if s["former_code_form"]:
            warnings.append({"code": "FORMER_STATUTE", "detail": f"'{s['raw']}' is in a former-Code form; confirm the section number in the current Code."})

    quotes = extract_quotes(text, spans, min_quote_words, warnings)
    for extra in extra_quotes or []:
        quotes.append({"text": normalize_ws(extra["text"]), "word_count": len(extra["text"].split()), "block": True,
                       "span": [-1, -1], "authority_id": None, "authority_key": extra.get("authority_key"),
                       "attribution": "supplied", "supplied": True})
    record_cites, record_warnings = extract_record_cites(text, record_index)
    warnings.extend(record_warnings)
    for idx, r in enumerate(record_cites, 1):
        r["id"] = f"RC{idx}"

    quote_occurrences = list(occurrences) + [{"id": r["id"], "key": None, "span": r["span"], "record": True} for r in record_cites]
    quote_occurrences.sort(key=lambda o: o["span"][0])
    link_quotes([q for q in quotes if not q.get("supplied")], quote_occurrences, spans, warnings)
    for idx, q in enumerate(quotes, 1):
        q["id"] = f"Q{idx}"

    # Coverage: how many "v." and "§" marks the extractor saw versus how many authorities it parsed.
    v_count = len(re.findall(r"\sv\.\s", text))
    section_marks = len(re.findall(r"§", text))
    coverage = {
        "v_dot_occurrences": v_count, "full_case_cites": len(cases), "short_case_cites": len(shorts),
        "reporter_anchors": len(ANCHOR.findall(text)), "section_symbols": section_marks, "statute_cites": len(statutes),
        "rule_cites": len(rules), "quotes": len(quotes), "record_cites": len(record_cites),
    }
    if v_count > len(cases) + len([w for w in warnings if w["code"] == "UNCITED_CASE_NAME"]) + 1:
        warnings.append({"code": "COVERAGE_MISMATCH_CASES", "detail": f"{v_count} ' v. ' occurrences but only {len(cases)} full case citations parsed; read the document for citation forms the extractor missed."})
    recognized = sorted({tuple(x["span"]) for x in list(statutes) + list(rules)})
    stray = [m.start() for m in re.finditer("\u00a7", text) if not any(a <= m.start() < b for a, b in recognized)]
    if stray:
        snippets = "; ".join(repr(normalize_ws(text[max(0, i - 25):i + 25])) for i in stray[:3])
        warnings.append({"code": "COVERAGE_MISMATCH_STATUTES",
                         "detail": f"{len(stray)} section symbol(s) outside any recognized statute, rule or constitution cite (near: {snippets}); read the document for citation forms the extractor missed."})
    if not cases and not statutes and not rules:
        warnings.append({"code": "NO_AUTHORITIES_FOUND", "detail": "No citations were recognized. If the document cites authority, it is in a form the extractor does not read."})

    # Deduplicated authority list: what the retrieval step must cover.
    authorities: dict[str, dict] = {}
    for occ in occurrences:
        key = occ.get("key")
        if not key or occ["id"].startswith(("ID", "SC")):
            continue
        entry = authorities.setdefault(key, {"key": key, "type": None, "occurrences": [], "display": None})
        entry["occurrences"].append(occ["id"])
    for c in cases:
        a = authorities[c["key"]]
        a.update({"type": "case", "display": c["raw"], "case_name": c["case_name"], "year": c["year"],
                  "court_hint": c["court_hint"], "citations": c["citations"]})
    for s in statutes:
        a = authorities[s["key"]]
        a["type"] = "statute"
        a["display"] = f"O.C.G.A. § {s['section']}"
        a.setdefault("subsections_cited", [])
        for sub in s["subsections"]:
            if sub not in a["subsections_cited"]:
                a["subsections_cited"].append(sub)
        a["former_code_form"] = a.get("former_code_form", False) or s["former_code_form"]
    for r in rules:
        a = authorities[r["key"]]
        a["type"] = "constitution" if r["kind"] == "constitution" else "rule"
        a["display"] = r["raw"]
        a["rule_kind"] = r["kind"]
        a.setdefault("subdivisions_cited", [])
        if r["subdivision"] and r["subdivision"] not in a["subdivisions_cited"]:
            a["subdivisions_cited"].append(r["subdivision"])

    for w in warnings:
        w["severity"] = "blocking" if w["code"] in BLOCKING_WARNINGS else "review"

    # Short context after each full case cite lets later steps check treatment markers such as
    # "physical precedent only" without re-reading the document.
    for c in cases:
        c["context_after"] = normalize_ws(text[c["span"][1]:c["span"][1] + 160])
    return {
        "tool": TOOL,
        "source_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "source_chars": len(text),
        "authorities": sorted(authorities.values(), key=lambda a: (a["type"] or "", a["key"])),
        "cases": cases,
        "short_cites": shorts,
        "id_cites": ids,
        "statutes": statutes,
        "rules": rules,
        "quotes": quotes,
        "record_cites": record_cites,
        "coverage": coverage,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("document", help="plain-text file, or - for standard input")
    parser.add_argument("--out", help="write JSON here instead of standard output")
    parser.add_argument("--min-quote-words", type=int, default=6, help="shortest quotation to extract (default 6 words)")
    parser.add_argument("--record-index", help="JSON file like {\"R\": {\"max_page\": 412}, \"T\": {\"max_page\": 200}}")
    parser.add_argument("--extra-quotes", help="JSON list of {\"text\": ..., \"authority_key\": ...} for quotations the extractor cannot see")
    args = parser.parse_args(argv)
    try:
        text = sys.stdin.read() if args.document == "-" else Path(args.document).read_text(encoding="utf-8")
        record_index = json.loads(Path(args.record_index).read_text(encoding="utf-8")) if args.record_index else None
        extra = json.loads(Path(args.extra_quotes).read_text(encoding="utf-8")) if args.extra_quotes else None
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    result = build(text, args.min_quote_words, record_index, extra)
    payload = json.dumps(result, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
