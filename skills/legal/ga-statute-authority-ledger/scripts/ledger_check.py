#!/usr/bin/env python3
"""Georgia statute authority ledger checker (Python 3.10+, standard library only).

The ledger holds one JSON file per statute section under ledger/sections/ and a
source registry at ledger/sources.json. This tool:

  validate     check every row and the registry against the ledger rules
  seal         add a SHA-256 of each normalized quotation (quote_sha256)
  banner       print the "law as of" line every output built on the ledger carries
  render       print rows (or an index of all rows) under that banner
  cite-check   find O.C.G.A. citations in a draft and flag any the ledger cannot support
  quote-check  confirm a quotation is a contiguous part of a ledger excerpt
  verify-capture  confirm every excerpt of a row appears verbatim in a saved copy of the page it came from
  export       write rows in the authority-record shape (one JSON object per line)

It reads and writes local files only. It never uses the network.
Exit status: 0 clean, 1 findings, 2 usage or input error.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_LEDGER = PACKAGE_DIR / "ledger"

STATUSES = ("VERIFIED", "CONFIRMED-CHECK", "LEAD")
STATUS_TAG = {"VERIFIED": "V", "CONFIRMED-CHECK": "A", "LEAD": "U"}
# status -> (trust_tier, source_tier) a row of that status must carry
STATUS_TIERS = {
    "VERIFIED": ("verified", "official"),
    "CONFIRMED-CHECK": ("candidate", "mirror"),
    "LEAD": ("lead", "lead"),
}
TEXT_SCOPES = ("none", "excerpts", "full")
LATER_ACT_CHECKS = ("partial", "complete")
APPLIES_BY = ("offense_date", "procedural_date", "per_act_clause")
REGISTRY_TIERS = ("official", "mirror", "enrolled-act", "summary", "lead")
REGISTRY_SUPPORTS = ("VERIFIED", "CONFIRMED-CHECK", "LEAD", "later_acts")

COMMON_REQUIRED = (
    "section", "citation", "title_as_reported", "status", "trust_tier", "source_tier",
    "later_acts", "later_acts_check", "in_force_as_of", "retrieved_on", "via", "modules",
    "revalidate_by", "text_scope", "notes", "excerpts",
)
RETRIEVED_REQUIRED = (
    "source_url", "official_page_url", "source_file", "source_edition", "current_through",
    "history_last_act",
)
MIRROR_REQUIRED = ("mirror_merge_action", "mirror_file_sha256_prefix")
LEAD_REQUIRED = ("lead_reason", "lead_source")
OPTIONAL_KEYS = ("applies_by", "official_read")
ALLOWED_KEYS = set(COMMON_REQUIRED + RETRIEVED_REQUIRED + MIRROR_REQUIRED + LEAD_REQUIRED + OPTIONAL_KEYS)
EXCERPT_KEYS = {"pin", "proposition", "quote", "quote_sha256"}

SECTION_RE = re.compile(r"^\d{1,2}-\d{1,3}-\d{1,3}(?:\.\d+)?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX12_RE = re.compile(r"^[0-9a-f]{12}$")
ELLIPSIS_RE = re.compile(r"\.\s?\.\s?\.|…")
PIN_GROUP_RE = re.compile(r"\(([A-Za-z0-9]+)\)")
LEADING_PIN_RE = re.compile(r"^\s*((?:\([A-Za-z0-9]+\))*)")

# O.C.G.A. citation forms recognized by cite-check. Ranges are not expanded: a range or list that
# runs on after a read citation is reported as UNREAD (see CONTINUATION_RE and SECTION_SHAPED_RE).
# A pin is one nested run of parenthesized groups written with no space between them, "(a)(1)(i)". The
# first group may follow the section number directly, "17-5-30(a)", or after spaces or one line break,
# "17-5-30 (a)", "17-5-30\n(a)". Only that first group may be spaced: a group that follows a space after
# the pin, "(a) (b)", is a sibling subsection or the start of the next line or paragraph, not part of the
# pin, so it is reported UNREAD (see _SIBLING_GROUP and CONTINUATION_RE) and never read as "(a)(b)". A
# spaced group counts only if it is 1 to 4 letters or 1 to 3 digits, so a year, "(2024)", is not a pin.
# A blank line ends a citation. Ranges and lists that run on are reported UNREAD, never expanded.
_HSPACE = r"[^\S\r\n]"
_NEWLINE = r"(?:\r\n|\r|\n)"
_GAP = r"(?:" + _HSPACE + r"+(?:" + _NEWLINE + _HSPACE + r"*)?|" + _NEWLINE + _HSPACE + r"*)"  # spaces or one line break
_SPACED_GROUP = r"\((?:[A-Za-z]{1,4}|\d{1,3})\)"
_SIBLING_GROUP = _GAP + _SPACED_GROUP
_FLUSH_GROUP = r"\([A-Za-z0-9]{1,4}\)"
PIN_RUN = r"(?:(?:" + _FLUSH_GROUP + r"|" + _GAP + _SPACED_GROUP + r")(?:" + _FLUSH_GROUP + r")*)?"
CITE_RE = re.compile(
    r"(?P<prefix>(?:O\.?\s?C\.?\s?G\.?\s?A\.?\s*)?)(?P<sym>§§?)\s*"
    r"(?P<sec>\d{1,2}-\d{1,3}-\d{1,3}(?:\.\d+)?)(?P<pins>" + PIN_RUN + r")"
)
FOLLOW_RE = re.compile(
    r"\s*(?:,|;|&|and)\s*(?:and\s+)?(?:§\s*)?"
    r"(?P<sec>\d{1,2}-\d{1,3}-\d{1,3}(?:\.\d+)?)(?P<pins>" + PIN_RUN + r")"
)
# Any number shaped like a Code section. Used to catch citations written in a form CITE_RE does not
# read ("Section 17-4-40", "OCGA 17-4-41", the second end of a range), which would otherwise pass unseen.
# A section-shaped number that touches a hyphen is left alone only when no second section follows the hyphen
# (a phone number, a Bates number); a hyphen-joined chain of sections is one finding, however many sections
# it joins ("17-4-20-17-4-25", "Section 17-4-20-17-4-25-17-4-30").
_DASH = "[-‐-―−﹘﹣－]"  # hyphen-minus, the Unicode hyphens and dashes, minus signs
_SECTION = r"\d{1,2}-\d{1,3}-\d{1,3}(?:\.\d+)?"
# One or more further sections joined to a section by a dash, with or without spaces around it. A number is
# a further section only if no digit or letter follows it, so a date after a dash ("03-03-2026") is not one;
# a hyphen may follow it, which is how a third section ("17-4-20-17-4-25-17-4-30") shows.
_DASHED_SECTIONS = r"(?:\s*" + _DASH + r"\s*" + _SECTION + r"(?!\w))+"
SECTION_SHAPED_RE = re.compile(r"(?<![\w.\-])" + _SECTION + r"(?:" + _DASHED_SECTIONS + r"|(?![\w\-]))")
# What can trail a read citation and go unchecked: a range or list that runs on into other subsections
# ("(a)-(z)", "(a) through (c)", "(a) and (b)"), a sibling group after a space or one line break ("(a) (b)",
# "(a)" then "(b)" on the next line), or a second or later section joined by a hyphen, with or without
# spaces around it ("17-4-20-17-4-25", "17-4-20 -17-4-25", "17-4-20-17-4-25-17-4-30").
CONTINUATION_RE = re.compile(
    r"(?:\s*(?:" + _DASH + r"|/|,|;|&|\band\b|\bor\b|\bthrough\b|\bthru\b|\bto\b)\s*\([A-Za-z0-9]{1,4}\)"
    r"|" + _DASHED_SECTIONS +
    r"|" + _SIBLING_GROUP + r")"
)
MIN_QUOTE_CHARS = 20


# --------------------------------------------------------------------------- helpers

def parse_date(value) -> dt.date | None:
    if not isinstance(value, str) or not DATE_RE.match(value):
        return None
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        return None


def section_sort_key(section: str) -> tuple:
    return tuple(int(part) for part in re.split(r"[-.]", section) if part.isdigit())


def normalize_quote(text: str) -> str:
    """Normalize a quotation for hashing and comparison.

    NFC; curly single and double quotation marks become straight ones; a doubled
    straight apostrophe (how the mirror prints some double quotation marks) becomes a
    double quotation mark; runs of whitespace collapse to one space; ends are trimmed.
    """
    out = unicodedata.normalize("NFC", text)
    out = out.replace("‘", "'").replace("’", "'")
    out = out.replace("“", '"').replace("”", '"')
    out = out.replace("''", '"')
    return re.sub(r"\s+", " ", out).strip()


def quote_hash(quote: str) -> str:
    return hashlib.sha256(normalize_quote(quote).encode("utf-8")).hexdigest()


def pin_groups(pin: str) -> tuple[str, ...]:
    """Leading parenthesized groups of a pin: '(a)(3)(A) sentence 2' -> ('a', '3', 'A')."""
    match = LEADING_PIN_RE.match(pin or "")
    return tuple(PIN_GROUP_RE.findall(match.group(1))) if match else ()


def pin_parts(pin: str) -> tuple[tuple[str, ...], str]:
    """A pin as (leading groups, qualifier): '(a)(3)(A) Sentence  2' -> (('a', '3', 'A'), 'sentence 2').

    The groups keep their case, since (a) and (A) are different levels. The qualifier is the rest of the
    pin with spaces collapsed and case folded, so it compares by wording and not by how it was typed.
    """
    pin = pin or ""
    match = LEADING_PIN_RE.match(pin)
    rest = pin[match.end():] if match else pin
    return pin_groups(pin), " ".join(rest.split()).casefold()


def pin_slug(pin: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", pin).strip("-") or "section"


def nonempty_str(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


_INLINE_ARRAY = re.compile(r'\[\n\s+((?:"(?:[^"\\]|\\.)*")(?:,\n\s+"(?:[^"\\]|\\.)*")*)\n\s*\]')


def dump_row(row: dict) -> str:
    """Serialize a row as indented JSON with short string arrays kept on one line."""
    text = json.dumps(row, indent=2, ensure_ascii=False)

    def collapse(match: re.Match) -> str:
        items = re.split(r",\n\s+", match.group(1))
        one_line = "[" + ", ".join(items) + "]"
        return one_line if len(one_line) <= 100 else match.group(0)

    return _INLINE_ARRAY.sub(collapse, text) + "\n"


# --------------------------------------------------------------------------- loading

def load_registry(ledger_dir: Path) -> dict:
    return json.loads((ledger_dir / "sources.json").read_text(encoding="utf-8"))


def load_rows(ledger_dir: Path) -> tuple[dict[str, dict], list[str]]:
    """Read every ledger/sections/*.json. Returns (rows by section, load errors)."""
    rows: dict[str, dict] = {}
    errors: list[str] = []
    sections_dir = ledger_dir / "sections"
    if not sections_dir.is_dir():
        return rows, [f"{sections_dir}: sections directory not found"]
    for path in sorted(sections_dir.glob("*.json")):
        try:
            row = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"{path.name}: cannot read ({exc})")
            continue
        if not isinstance(row, dict):
            errors.append(f"{path.name}: must be a JSON object")
            continue
        rows[path.stem] = row
    return rows, errors


# --------------------------------------------------------------------------- validation

def validate_registry(registry: dict) -> list[str]:
    errs: list[str] = []
    if not isinstance(registry, dict) or registry.get("schema") != 1:
        return ["sources.json: 'schema' must be 1"]
    if parse_date(registry.get("updated")) is None:
        errs.append("sources.json: 'updated' must be YYYY-MM-DD")
    tiers = registry.get("tiers")
    if not isinstance(tiers, dict):
        return errs + ["sources.json: 'tiers' must be an object"]
    for name in REGISTRY_TIERS:
        tier = tiers.get(name)
        if not isinstance(tier, dict):
            errs.append(f"sources.json: tier '{name}' is missing")
            continue
        if not nonempty_str(tier.get("description")):
            errs.append(f"sources.json: tier '{name}' needs a description")
        prefixes = tier.get("url_prefixes")
        if not isinstance(prefixes, list) or not all(
                isinstance(p, str) and p.startswith("https://") for p in prefixes):
            errs.append(f"sources.json: tier '{name}' url_prefixes must be a list of https:// prefixes")
        supports = tier.get("supports")
        if not isinstance(supports, list) or any(s not in REGISTRY_SUPPORTS for s in supports):
            errs.append(f"sources.json: tier '{name}' supports must list values from {list(REGISTRY_SUPPORTS)}")
        if not nonempty_str(tier.get("notes")):
            errs.append(f"sources.json: tier '{name}' needs notes (what it cannot establish)")
    for name in tiers:
        if name not in REGISTRY_TIERS:
            errs.append(f"sources.json: unknown tier '{name}'")
    return errs


def url_in_tier(registry: dict, url, tier: str) -> bool:
    prefixes = (registry.get("tiers", {}).get(tier) or {}).get("url_prefixes") or []
    return isinstance(url, str) and any(url.startswith(prefix) for prefix in prefixes)


def url_registered(registry: dict, url) -> bool:
    return any(url_in_tier(registry, url, tier) for tier in registry.get("tiers", {}))


def validate_row(row: dict, stem: str, registry: dict, today: dt.date,
                 require_seal: bool = True) -> tuple[list[str], list[str]]:
    """Check one row. Returns (errors, warnings)."""
    errs: list[str] = []
    warns: list[str] = []

    def err(msg: str) -> None:
        errs.append(f"{stem}: {msg}")

    for field in COMMON_REQUIRED:
        if field not in row:
            err(f"missing field '{field}'")
    if errs:
        return errs, warns
    for field in sorted(set(row) - ALLOWED_KEYS):
        err(f"unknown field '{field}'")

    section = row["section"]
    if not isinstance(section, str) or not SECTION_RE.match(section):
        err(f"section '{section}' is not a Code section number")
    elif section != stem:
        err(f"section '{section}' does not match file name '{stem}.json'")
    if row["citation"] != f"O.C.G.A. § {section}":
        err(f"citation '{row['citation']}' must be 'O.C.G.A. § {section}'")

    status = row["status"]
    if status not in STATUSES:
        err(f"status '{status}' must be one of {list(STATUSES)}")
        return errs, warns
    want_trust, want_source = STATUS_TIERS[status]
    if row["trust_tier"] != want_trust:
        err(f"status {status} requires trust_tier '{want_trust}', found '{row['trust_tier']}'")
    if row["source_tier"] != want_source:
        err(f"status {status} requires source_tier '{want_source}', found '{row['source_tier']}'")

    retrieved = parse_date(row["retrieved_on"])
    revalidate = parse_date(row["revalidate_by"])
    if retrieved is None:
        err("retrieved_on must be YYYY-MM-DD")
    elif retrieved > today:
        err(f"retrieved_on {row['retrieved_on']} is later than the date of this check ({today.isoformat()})")
    if revalidate is None:
        err("revalidate_by must be YYYY-MM-DD")
    if retrieved and revalidate:
        if revalidate < retrieved:
            err("revalidate_by is earlier than retrieved_on")
        elif revalidate < today:
            warns.append(f"{stem}: past revalidate_by {row['revalidate_by']} (today {today.isoformat()}); "
                         "re-read the source before relying on it")
    if not nonempty_str(row["via"]):
        err("via must say how the text was retrieved")
    if not nonempty_str(row["notes"]):
        err("notes must be a non-empty string")
    modules = row["modules"]
    if not isinstance(modules, list) or not modules or not all(nonempty_str(m) for m in modules):
        err("modules must be a non-empty list of strings")
    if "applies_by" in row and row["applies_by"] not in APPLIES_BY:
        err(f"applies_by must be one of {list(APPLIES_BY)}")

    check = row["later_acts_check"]
    if check not in LATER_ACT_CHECKS:
        err(f"later_acts_check must be one of {list(LATER_ACT_CHECKS)}")
    acts = row["later_acts"]
    if not isinstance(acts, list):
        err("later_acts must be a list")
        acts = []
    for index, act in enumerate(acts):
        if not isinstance(act, dict) or not nonempty_str(act.get("act")):
            err(f"later_acts[{index}] needs an 'act' name")
            continue
        effective = act.get("effective")
        if effective is None:
            if not nonempty_str(act.get("effective_note")):
                err(f"later_acts[{index}] has no effective date and no effective_note")
        elif parse_date(effective) is None:
            err(f"later_acts[{index}] effective must be YYYY-MM-DD or null")
        if status != "LEAD" and act.get("reflected_in_text") is not True:
            err(f"later act '{act['act']}' is unresolved (reflected_in_text is not true); "
                "an unresolved later act forces the row to LEAD")

    in_force = row["in_force_as_of"]
    if in_force is not None and parse_date(in_force) is None:
        err("in_force_as_of must be YYYY-MM-DD or null")
    elif in_force is not None and parse_date(in_force) > today:
        err(f"in_force_as_of {in_force} is later than the date of this check ({today.isoformat()}); "
            "it is the date the later-act check covers, so it cannot be in the future")
    if in_force is not None and (status != "VERIFIED" or check != "complete"):
        err("in_force_as_of may be set only on a VERIFIED row whose later_acts_check is 'complete'")

    scope = row["text_scope"]
    if scope not in TEXT_SCOPES:
        err(f"text_scope must be one of {list(TEXT_SCOPES)}")
    excerpts = row["excerpts"]
    if not isinstance(excerpts, list):
        err("excerpts must be a list")
        excerpts = []

    if status == "LEAD":
        _validate_lead(row, registry, err)
        if scope != "none":
            err("a LEAD row must have text_scope 'none'")
        if excerpts:
            err("a LEAD row must have no excerpts and no quotation")
        return errs, warns

    _validate_retrieved(row, status, check, registry, today, err)
    if scope == "none":
        err(f"a {status} row needs text_scope 'excerpts' or 'full'")
    if not excerpts:
        err(f"a {status} row needs at least one excerpt")
    _validate_excerpts(excerpts, status == "VERIFIED" or require_seal, err)
    return errs, warns


def _validate_lead(row: dict, registry: dict, err) -> None:
    for field in LEAD_REQUIRED:
        if field not in row:
            err(f"a LEAD row needs '{field}'")
    if "lead_reason" in row and not nonempty_str(row["lead_reason"]):
        err("lead_reason must say why the section is only a lead")
    source = row.get("lead_source")
    if "lead_source" in row:
        if not isinstance(source, dict) or not all(nonempty_str(source.get(k)) for k in ("name", "url", "read_via")):
            err("lead_source needs name, url and read_via")
        elif not url_registered(registry, source["url"]):
            err(f"lead_source url is not under any registered source: {source['url']}")


def _validate_retrieved(row: dict, status: str, check: str, registry: dict, today: dt.date, err) -> None:
    for field in RETRIEVED_REQUIRED:
        if not nonempty_str(row.get(field)):
            err(f"a {status} row needs a non-empty '{field}'")
    if not nonempty_str(row.get("title_as_reported")):
        err(f"a {status} row needs title_as_reported")
    tier = STATUS_TIERS[status][1]
    if nonempty_str(row.get("source_url")) and not url_in_tier(registry, row["source_url"], tier):
        err(f"source_url is not under a registered '{tier}' source: {row['source_url']}")
    if nonempty_str(row.get("official_page_url")) and not url_in_tier(registry, row["official_page_url"], "official"):
        err(f"official_page_url is not under a registered 'official' source: {row['official_page_url']}")
    if status == "CONFIRMED-CHECK":
        for field in MIRROR_REQUIRED:
            if not nonempty_str(row.get(field)):
                err(f"a mirror row needs a non-empty '{field}'")
        prefix = row.get("mirror_file_sha256_prefix")
        if nonempty_str(prefix) and not HEX12_RE.match(prefix):
            err("mirror_file_sha256_prefix must be 12 lowercase hex characters")
        if "official_read" in row:
            err("official_read belongs only on a VERIFIED row")
    if status == "VERIFIED":
        if check != "complete":
            err("a VERIFIED row needs later_acts_check 'complete'")
        if row.get("in_force_as_of") is None:
            err("a VERIFIED row needs in_force_as_of")
        official = row.get("official_read")
        if not isinstance(official, dict):
            err("a VERIFIED row needs official_read {method, read_on, pdf_sha256} "
                "showing the State's text was read from the official file")
        else:
            if not nonempty_str(official.get("method")):
                err("official_read.method must say how the official file was read")
            read_on = parse_date(official.get("read_on"))
            if read_on is None:
                err("official_read.read_on must be YYYY-MM-DD")
            elif read_on > today:
                err(f"official_read.read_on {official['read_on']} is later than the date of this check "
                    f"({today.isoformat()})")
            if not isinstance(official.get("pdf_sha256"), str) or not HEX64_RE.match(official["pdf_sha256"]):
                err("official_read.pdf_sha256 must be 64 lowercase hex characters")


def _validate_excerpts(excerpts: list, require_seal: bool, err) -> None:
    seen: set[str] = set()
    for index, excerpt in enumerate(excerpts):
        where = f"excerpts[{index}]"
        if not isinstance(excerpt, dict):
            err(f"{where} must be an object")
            continue
        for key in sorted(set(excerpt) - EXCERPT_KEYS):
            err(f"{where} has unknown key '{key}'")
        for key in ("pin", "proposition", "quote"):
            if not nonempty_str(excerpt.get(key)):
                err(f"{where} needs a non-empty '{key}'")
        pin, quote = excerpt.get("pin"), excerpt.get("quote")
        if nonempty_str(pin):
            if pin in seen:
                err(f"{where} duplicates pin '{pin}'")
            seen.add(pin)
        if nonempty_str(quote) and ELLIPSIS_RE.search(quote):
            err(f"{where} ({pin}) quote contains an ellipsis; record each passage as its own excerpt")
        digest = excerpt.get("quote_sha256")
        if digest is None:
            if require_seal and nonempty_str(quote):
                err(f"{where} ({pin}) has no quote_sha256; run: ledger_check.py seal")
        elif not isinstance(digest, str) or not HEX64_RE.match(digest):
            err(f"{where} ({pin}) quote_sha256 must be 64 lowercase hex characters")
        elif nonempty_str(quote) and digest != quote_hash(quote):
            err(f"{where} ({pin}) quote_sha256 does not match the quote; the quote changed after sealing")


def validate_ledger(ledger_dir: Path, today: dt.date,
                    require_seal: bool = True) -> tuple[list[str], list[str]]:
    """Validate the registry and every row. Returns (errors, warnings)."""
    errs: list[str] = []
    warns: list[str] = []
    try:
        registry = load_registry(ledger_dir)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return [f"sources.json: cannot read ({exc})"], warns
    errs.extend(validate_registry(registry))
    rows, load_errors = load_rows(ledger_dir)
    errs.extend(load_errors)
    if not rows and not load_errors:
        errs.append("ledger has no rows")
    for stem in sorted(rows, key=section_sort_key):
        row_errs, row_warns = validate_row(rows[stem], stem, registry, today, require_seal)
        errs.extend(row_errs)
        warns.extend(row_warns)
    return errs, warns


# --------------------------------------------------------------------------- seal

def seal_errors(rows: dict[str, dict]) -> list[str]:
    """Quotations that are not protected by a matching quote_sha256.

    A command that hands out quoted statute text must not do so when a quotation was edited
    after sealing, or was never sealed: the seal is the only record that the wording is the
    wording that was retrieved and checked.
    """
    errs: list[str] = []
    for stem in sorted(rows, key=section_sort_key):
        for excerpt in rows[stem].get("excerpts") or []:
            if not isinstance(excerpt, dict) or not nonempty_str(excerpt.get("quote")):
                continue
            where = f"{stem} {excerpt.get('pin')}"
            digest = excerpt.get("quote_sha256")
            if digest is None:
                errs.append(f"{where}: quote is not sealed (no quote_sha256); run: ledger_check.py seal")
            elif digest != quote_hash(excerpt["quote"]):
                errs.append(f"{where}: quote_sha256 does not match the quote; the quote changed after sealing")
    return errs


def seal_ledger(ledger_dir: Path, reseal: set[str] | None = None) -> tuple[list[str], list[str]]:
    """Add quote_sha256 to excerpts that lack one. Returns (changes, errors).

    A hash that no longer matches its quote is an error unless that section (or 'all')
    is named in reseal: a changed quotation must be a decision, not a side effect.
    """
    reseal = reseal or set()
    rows, errors = load_rows(ledger_dir)
    changes: list[str] = []
    for stem in sorted(rows, key=section_sort_key):
        row = rows[stem]
        changed = False
        for excerpt in row.get("excerpts") or []:
            if not isinstance(excerpt, dict) or not nonempty_str(excerpt.get("quote")):
                continue
            fresh = quote_hash(excerpt["quote"])
            current = excerpt.get("quote_sha256")
            if current == fresh:
                continue
            if current is not None and stem not in reseal and "all" not in reseal:
                errors.append(f"{stem} {excerpt.get('pin')}: quote_sha256 differs from the quote; "
                              f"review the change, then run: seal --reseal {stem}")
                continue
            excerpt["quote_sha256"] = fresh
            changed = True
            changes.append(f"{stem} {excerpt.get('pin')}: {'resealed' if current else 'sealed'}")
        if changed:
            (ledger_dir / "sections" / f"{stem}.json").write_text(dump_row(row), encoding="utf-8")
    return changes, errors


# --------------------------------------------------------------------------- banner and render

def build_banner(rows: list[dict], today: dt.date) -> str:
    """The line every output built on these rows carries at the top."""
    citable = [r for r in rows if r.get("status") in ("VERIFIED", "CONFIRMED-CHECK")]
    leads = [r for r in rows if r.get("status") == "LEAD"]
    if not citable:
        text = "LAW AS OF: none. No citable ledger row supports this output."
        if leads:
            text += f" {len(leads)} LEAD row(s) are not citable."
        return text
    dates = [r["in_force_as_of"] if r["status"] == "VERIFIED" and r.get("in_force_as_of") else r["retrieved_on"]
             for r in citable]
    verified = sum(1 for r in citable if r["status"] == "VERIFIED")
    mirror = len(citable) - verified
    parts = [f"LAW AS OF {min(dates)} (the date the statute text was last read; "
             "not a confirmed in-force date unless every row is VERIFIED)."]
    parts.append(f"{len(citable)} row(s): {verified} VERIFIED, {mirror} CONFIRMED-CHECK "
                 "(mirror text; the official page is not confirmed).")
    through = sorted({r.get("current_through") for r in citable if r.get("current_through") and r["status"] != "VERIFIED"})
    if through:
        parts.append(f"The mirror reports currency through: {'; '.join(through)}.")
    partial = sum(1 for r in citable if r.get("later_acts_check") != "complete")
    if partial:
        parts.append(f"The later-act check is partial for {partial} row(s), so amendments after the text's edition may be missing.")
    if leads:
        parts.append(f"{len(leads)} LEAD row(s) are not citable.")
    stale = sorted({r["revalidate_by"] for r in citable if (parse_date(r["revalidate_by"]) or today) < today})
    if stale:
        parts.append(f"STALE: rows past revalidate_by ({', '.join(stale)}); re-read the source before relying on them.")
    return " ".join(parts)


def render_row(row: dict) -> str:
    lines = [f"{row['citation']}  [{row['status']}]  text_scope={row['text_scope']}  "
             f"retrieved {row['retrieved_on']}  revalidate by {row['revalidate_by']}"]
    if row["status"] == "LEAD":
        lines.append(f"  NOT CITABLE (LEAD): {row.get('lead_reason', '')}")
        for act in row.get("later_acts") or []:
            when = act.get("effective") or act.get("effective_note") or "effective date unknown"
            lines.append(f"  lead act: {act.get('act')} ({when})")
        lines.append(f"  notes: {row['notes']}")
        return "\n".join(lines)
    if row.get("title_as_reported"):
        lines.append(f"  title as reported: {row['title_as_reported']}")
    lines.append(f"  source: {row.get('source_url')} ({row.get('source_edition')})")
    lines.append(f"  in force as of: {row.get('in_force_as_of') or 'not confirmed'}; "
                 f"later-act check: {row.get('later_acts_check')}")
    lines.append(f"  notes: {row['notes']}")
    for excerpt in row.get("excerpts") or []:
        digest = (excerpt.get("quote_sha256") or "unsealed")[:8]
        lines.append(f"  {excerpt['pin']} [{digest}]: {excerpt['quote']}")
    return "\n".join(lines)


def render_index(rows: dict[str, dict]) -> str:
    lines = [f"{'section':<12} {'status':<16} {'scope':<9} {'excerpts':<9} {'retrieved':<11} revalidate_by  modules"]
    for stem in sorted(rows, key=section_sort_key):
        r = rows[stem]
        lines.append(f"{stem:<12} {r['status']:<16} {r['text_scope']:<9} {len(r.get('excerpts') or []):<9} "
                     f"{r['retrieved_on']:<11} {r['revalidate_by']:<14} {','.join(r.get('modules') or [])}")
    return "\n".join(lines)


# --------------------------------------------------------------------------- cite-check

def scan_citations(text: str) -> tuple[list[dict], list[tuple[int, int]]]:
    """Citations read from text (de-duplicated, with the line of first use) and the spans they consumed."""
    found: list[dict] = []
    spans: list[tuple[int, int]] = []
    seen: set[tuple] = set()

    def add(section: str, pins: str, offset: int) -> None:
        pins = re.sub(r"\s+", "", pins)  # "17-5-30 (a)" and "17-5-30(a)" are the same pin
        key = (section, pins)
        if key in seen:
            return
        seen.add(key)
        found.append({"section": section, "pins": pin_groups(pins), "text": f"§ {section}{pins}",
                      "line": text.count("\n", 0, offset) + 1})

    for match in CITE_RE.finditer(text):
        spans.append(match.span())
        add(match["sec"], match["pins"], match.start())
        if match["sym"] == "§§":
            pos = match.end()
            while True:
                follow = FOLLOW_RE.match(text, pos)
                if not follow:
                    break
                spans.append(follow.span())
                add(follow["sec"], follow["pins"], follow.start())
                pos = follow.end()
    return found, spans


def find_citations(text: str) -> list[dict]:
    """Every O.C.G.A. citation in text, de-duplicated, with the line of its first use."""
    return scan_citations(text)[0]


def find_unread(text: str, spans: list[tuple[int, int]]) -> list[dict]:
    """Parts of a draft that look like Code citations but that no citation form read.

    Two kinds: a range or list that runs on after a read citation, so only its first part was
    judged, and a section-shaped number that no form consumed. The checker cannot judge either.
    """
    unread: list[dict] = []
    seen: set[str] = set()
    starts = {start for start, _ in spans}
    covered = list(spans)  # parts of the text already accounted for, so a range is reported once
    for start, end in spans:
        if end in starts:  # inside a §§ list: the next span carries on from here
            continue
        trailing = CONTINUATION_RE.match(text, end)
        if not trailing:
            continue
        covered.append((end, end + len(trailing.group(0))))
        shown = (text[start:end] + trailing.group(0)).strip()
        if shown in seen:
            continue
        seen.add(shown)
        section = SECTION_SHAPED_RE.search(text[start:end])
        unread.append({"section": section.group(0) if section else shown, "pins": [], "text": shown,
                       "line": text.count("\n", 0, start) + 1, "level": "FAIL", "unread": True,
                       "message": "UNREAD: a range, a list or another subsection marker runs on after this "
                                  "citation and the rest is not checked; cite each subsection and each section "
                                  "on its own, in full (O.C.G.A. § N-N-N(a) and O.C.G.A. § N-N-N(b)), and end "
                                  "a citation with punctuation before a line that starts with a marker such as (b)"})
    for match in SECTION_SHAPED_RE.finditer(text):
        if any(start <= match.start() < end for start, end in covered) or match.group(0) in seen:
            continue
        seen.add(match.group(0))
        unread.append({"section": match.group(0), "pins": [], "text": match.group(0),
                       "line": text.count("\n", 0, match.start()) + 1,
                       "level": "FAIL", "unread": True,
                       "message": "UNREAD: shaped like a Code section but not written in a form this check reads; "
                                  "write it as O.C.G.A. § N-N-N (each section with its own § symbol, no ranges) "
                                  "so it can be judged, or reword it if it is not a Code section"})
    return unread


def judge_citation(cite: dict, rows: dict[str, dict], today: dt.date) -> tuple[str, str]:
    """Return (OK | WARN | FAIL, message) for one citation."""
    section, groups = cite["section"], cite["pins"]
    row = rows.get(section)
    if row is None:
        return "FAIL", "not in the ledger; do not cite it (add and retrieve it first)"
    if row["status"] == "LEAD":
        return "FAIL", f"LEAD row, not citable: {row.get('lead_reason', '')}"
    revalidate = parse_date(row.get("revalidate_by"))
    if revalidate and revalidate < today:
        return "FAIL", f"STALE: past revalidate_by {row['revalidate_by']}; re-read the source first"
    label = row["status"]
    bases = [(excerpt["pin"], pin_groups(excerpt["pin"])) for excerpt in row.get("excerpts") or []]
    if not groups:
        if row.get("text_scope") == "full":
            return "OK", f"[{label}] whole section held in the ledger"
        return "WARN", (f"[{label}] cited without a pin, but the ledger holds excerpts only "
                        f"({', '.join(pin for pin, _ in bases)}); cite the pin that supports the point")
    exact = [pin for pin, base in bases if base == groups]
    if exact:
        return "OK", f"[{label}] ledger excerpt(s): {', '.join(exact)}"
    broader = [pin for pin, base in bases if base and groups[:len(base)] == base and len(base) < len(groups)]
    if broader:
        return "WARN", (f"[{label}] ledger holds only the broader excerpt {', '.join(broader)}; "
                        "confirm that excerpt actually contains the cited part")
    narrower = [pin for pin, base in bases if base[:len(groups)] == groups and len(base) > len(groups)]
    if narrower:
        return "WARN", (f"[{label}] ledger holds only sub-parts ({', '.join(narrower)}), "
                        "not the text of the cited provision itself")
    return "FAIL", f"no ledger excerpt for this pin (ledger pins: {', '.join(pin for pin, _ in bases)})"


def check_citations(text: str, rows: dict[str, dict], today: dt.date) -> list[dict]:
    found, spans = scan_citations(text)
    results = []
    for cite in found:
        level, message = judge_citation(cite, rows, today)
        results.append({**cite, "level": level, "message": message})
    results.extend(find_unread(text, spans))
    return sorted(results, key=lambda item: item["line"])


# --------------------------------------------------------------------------- quote-check

def check_quote(row: dict, text: str, pin: str | None) -> tuple[bool, str]:
    """Is text a contiguous part of an excerpt of this row (and of the named pin, if given)?"""
    wanted = normalize_quote(text)
    if len(wanted) < MIN_QUOTE_CHARS:
        return False, f"too short to verify (under {MIN_QUOTE_CHARS} characters); quote a longer passage"
    if ELLIPSIS_RE.search(wanted):
        return False, "contains an ellipsis; check each passage separately"
    if row["status"] == "LEAD":
        return False, "LEAD row: the ledger holds no text for this section"
    hits = [excerpt["pin"] for excerpt in row.get("excerpts") or []
            if wanted in normalize_quote(excerpt["quote"])]
    if pin is not None:
        wanted_groups, wanted_rest = pin_parts(pin)

        def is_pin(candidate: str) -> bool:
            groups, rest = pin_parts(candidate)
            if groups != wanted_groups:
                return False
            # A bare "(a)" covers every sentence and sub-passage of (a). Anything written after the groups
            # ("sentence 2", "proviso", "full text") must match the excerpt's own wording, whatever the case.
            return rest == wanted_rest if (wanted_rest or not wanted_groups) else True

        pinned = [p for p in hits if is_pin(p)]
        if pinned:
            return True, f"matches ledger excerpt {', '.join(pinned)}"
        if hits:
            return False, f"text is in {', '.join(hits)}, not in the pin you cited ({pin})"
        return False, "text is not a contiguous part of any ledger excerpt for this section"
    if hits:
        return True, f"matches ledger excerpt {', '.join(hits)}"
    return False, "text is not a contiguous part of any ledger excerpt for this section"


# --------------------------------------------------------------------------- verify-capture

def clean_capture(text: str) -> str:
    """Reduce a saved page (markdown or plain text) to text a quotation can be matched against."""
    out = html.unescape(text)
    out = re.sub(r"\[#\]\([^)]*\)", " ", out)            # anchor links the mirror appends to paragraphs
    out = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", out)    # [text](url) -> text
    return normalize_quote(out)


def verify_capture(row: dict, page_text: str) -> tuple[list[tuple[str, bool]], str | None]:
    """Check each excerpt of a row against a saved copy of its source page.

    Returns ([(pin, found)], problem). A problem means the capture cannot be used
    (it does not mention the section, or the row holds no text to check).
    """
    if row.get("status") == "LEAD" or not row.get("excerpts"):
        return [], "row holds no excerpts to check"
    if row["section"] not in page_text:
        return [], f"capture never mentions section {row['section']}; it may be the wrong page"
    page = clean_capture(page_text)
    return [(excerpt["pin"], normalize_quote(excerpt["quote"]) in page) for excerpt in row["excerpts"]], None


# --------------------------------------------------------------------------- export

def export_records(rows: dict[str, dict]) -> list[dict]:
    """Rows as authority records (jurisdiction GA, kind statute), one per excerpt, one per LEAD row."""
    records: list[dict] = []
    ids: set[str] = set()
    keys: set[str] = set()

    def add(record: dict) -> None:
        if record["id"] in ids or record["key"] in keys:
            raise ValueError(f"export would create a duplicate id or key: {record['id']}")
        ids.add(record["id"])
        keys.add(record["key"])
        records.append(record)

    for stem in sorted(rows, key=section_sort_key):
        row = rows[stem]
        status = row["status"]
        common = {
            "kind": "statute",
            "jurisdiction": "GA",
            "tag": STATUS_TAG[status],
            "trust_tier": "reviewed" if status == "VERIFIED" else "candidate",
            "revalidate_by": row["revalidate_by"],
            "modules": list(row["modules"]),
            "applies_by": row.get("applies_by") or "per_act_clause",
            "ledger_status": status,
            "ledger_retrieved_on": row["retrieved_on"],
            "ledger_in_force_as_of": row.get("in_force_as_of"),
            "ledger_later_acts_check": row["later_acts_check"],
        }
        if "applies_by" not in row:
            common["applies_by_defaulted"] = True
        if status == "LEAD":
            slug = pin_slug("lead")
            add({**common, "id": f"GA-STAT-{stem}-{slug}", "key": f"ga-{stem}-{slug}".lower(),
                 "citation": row["citation"], "pin": None, "proposition": row["lead_reason"],
                 "source_url": row["lead_source"]["url"], "verified_on": row["retrieved_on"]})
            continue
        verified_on = row["official_read"]["read_on"] if status == "VERIFIED" else row["retrieved_on"]
        source_url = row["official_page_url"] if status == "VERIFIED" else row["source_url"]
        for excerpt in row["excerpts"]:
            slug = pin_slug(excerpt["pin"])
            base = "".join(f"({g})" for g in pin_groups(excerpt["pin"]))
            add({**common, "id": f"GA-STAT-{stem}-{slug}", "key": f"ga-{stem}-{slug}".lower(),
                 "citation": f"{row['citation']}{base}", "pin": excerpt["pin"],
                 "proposition": excerpt["proposition"], "quote": excerpt["quote"],
                 "quote_sha256": excerpt.get("quote_sha256") or quote_hash(excerpt["quote"]),
                 "source_url": source_url, "official_page_url": row["official_page_url"],
                 "verified_on": verified_on})
    return records


# --------------------------------------------------------------------------- command line

def _date_arg(value: str) -> str:
    """argparse type for --today: a bad date is a usage error (exit 2), not a finding (exit 1)."""
    if parse_date(value) is None:
        raise argparse.ArgumentTypeError(f"must be YYYY-MM-DD, got '{value}'")
    return value


def _today(value: str | None) -> dt.date:
    if value is None:
        return dt.date.today()
    parsed = parse_date(value)
    if parsed is None:  # unreachable from the command line, where _date_arg has already refused it
        print(f"--today must be YYYY-MM-DD, got '{value}'", file=sys.stderr)
        raise SystemExit(2)
    return parsed


def _read_input(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def _load_quoted_rows(args) -> tuple[dict[str, dict] | None, int]:
    """Rows for a command that hands out quoted statute text, or (None, 2) when it must refuse.

    Refuses a ledger that does not load, and one whose quotations do not match their seals.
    """
    rows, errors = load_rows(args.ledger)
    if not errors:
        errors = seal_errors(rows)
        if errors:
            errors.append("refusing to use quoted text from a ledger whose seals do not match; "
                          "run validate, review the change, then seal --reseal SECTION")
    if errors:
        print("\n".join(errors))
        return None, 2
    return rows, 0


def _select(rows: dict[str, dict], sections: list[str]) -> tuple[list[dict], list[str]]:
    chosen, missing = [], []
    for section in sections:
        if section in rows:
            chosen.append(rows[section])
        else:
            missing.append(section)
    return chosen, missing


def cmd_validate(args) -> int:
    errors, warnings = validate_ledger(args.ledger, _today(args.today), require_seal=not args.allow_unsealed)
    for warning in warnings:
        print(f"warning: {warning}")
    if errors:
        print(f"ledger_check validate: {len(errors)} error(s)")
        for error in errors:
            print(f"  - {error}")
        return 1
    rows, _ = load_rows(args.ledger)
    counts = {s: sum(1 for r in rows.values() if r.get("status") == s) for s in STATUSES}
    print(f"ledger_check validate: OK ({len(rows)} rows: " + ", ".join(f"{n} {s}" for s, n in counts.items()) + ")")
    return 0


def cmd_seal(args) -> int:
    changes, errors = seal_ledger(args.ledger, set(args.reseal or []))
    for change in changes:
        print(change)
    for error in errors:
        print(f"error: {error}")
    print(f"ledger_check seal: {len(changes)} excerpt(s) changed, {len(errors)} error(s)")
    return 1 if errors else 0


def cmd_banner(args) -> int:
    rows, errors = load_rows(args.ledger)
    if errors:
        print("\n".join(errors))
        return 2
    chosen, missing = _select(rows, args.sections) if args.sections else (list(rows.values()), [])
    if missing:
        print(f"not in the ledger: {', '.join(missing)}")
        return 1
    print(build_banner(chosen, _today(args.today)))
    return 0


def cmd_render(args) -> int:
    rows, code = _load_quoted_rows(args)
    if rows is None:
        return code
    chosen, missing = _select(rows, args.sections) if args.sections else (list(rows.values()), [])
    if missing:
        print(f"not in the ledger: {', '.join(missing)}")
        return 1
    print(build_banner(chosen, _today(args.today)))
    print()
    if args.sections:
        print("\n\n".join(render_row(row) for row in chosen))
    else:
        print(render_index(rows))
    return 0


def cmd_cite_check(args) -> int:
    rows, errors = load_rows(args.ledger)
    if errors:
        print("\n".join(errors))
        return 2
    try:
        text = _read_input(args.file)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"cannot read input: {exc}")
        return 2
    results = check_citations(text, rows, _today(args.today))
    if not results:
        print("cite-check: no O.C.G.A. citations found (forms read: O.C.G.A. § N-N-N, § N-N-N, "
              "§§ lists joined by 'and' or commas; ranges are not expanded; any other number shaped "
              "like a section is reported as UNREAD)")
        return 0
    for item in results:
        print(f"{item['level']:<4} line {item['line']}: {item['text']}: {item['message']}")
    fails = sum(1 for r in results if r["level"] == "FAIL")
    warns = sum(1 for r in results if r["level"] == "WARN")
    unread = sum(1 for r in results if r.get("unread"))
    summary = f"cite-check: {len(results) - unread} citation(s)"
    if unread:
        summary += f", {unread} unread"
    print(f"{summary}, {fails} FAIL, {warns} WARN")
    return 1 if fails or (args.strict and warns) else 0


def cmd_quote_check(args) -> int:
    rows, code = _load_quoted_rows(args)
    if rows is None:
        return code
    row = rows.get(args.section)
    if row is None:
        print(f"FAIL {args.section}: not in the ledger")
        return 1
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else args.text
    except (OSError, UnicodeDecodeError) as exc:
        print(f"cannot read input: {exc}")
        return 2
    if not text:
        print("quote-check needs --text or --file")
        return 2
    ok, message = check_quote(row, text, args.pin)
    print(f"{'OK  ' if ok else 'FAIL'} {args.section}: {message}")
    return 0 if ok else 1


def cmd_verify_capture(args) -> int:
    rows, errors = load_rows(args.ledger)
    if errors:
        print("\n".join(errors))
        return 2
    row = rows.get(args.section)
    if row is None:
        print(f"FAIL {args.section}: not in the ledger")
        return 1
    try:
        page_text = Path(args.file).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"cannot read capture: {exc}")
        return 2
    results, problem = verify_capture(row, page_text)
    if problem:
        print(f"FAIL {args.section}: {problem}")
        return 1
    for pin, found in results:
        print(f"{'OK  ' if found else 'FAIL'} {args.section} {pin}")
    bad = sum(1 for _, found in results if not found)
    print(f"verify-capture {args.section}: {len(results) - bad} of {len(results)} excerpt(s) found verbatim")
    return 1 if bad else 0


def cmd_export(args) -> int:
    rows, code = _load_quoted_rows(args)
    if rows is None:
        return code
    try:
        records = export_records(rows)
    except ValueError as exc:
        print(f"export failed: {exc}")
        return 1
    header = ("// Exported from the Georgia statute authority ledger on "
              f"{_today(args.today).isoformat()} by ledger_check.py export. Not a trusted record: "
              "read ledger_status and ledger_in_force_as_of on each line. "
              "applies_by is per_act_clause where a person has not set it.")
    lines = [header] + [json.dumps(record, ensure_ascii=False, sort_keys=True) for record in records]
    output = "\n".join(lines) + "\n"
    if args.out:
        try:
            Path(args.out).write_text(output, encoding="utf-8")
        except OSError as exc:
            print(f"cannot write {args.out}: {exc}")
            return 2
        print(f"ledger_check export: {len(records)} record(s) written to {args.out}")
    else:
        sys.stdout.write(output)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ledger_check.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER, help="ledger directory (default: the package ledger)")
    parser.add_argument("--today", type=_date_arg,
                        help="override today's date (YYYY-MM-DD), for tests and reproducible runs")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("validate", help="check every row and the source registry")
    p.add_argument("--allow-unsealed", action="store_true", help="do not require quote_sha256 on retrieved rows")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("seal", help="add quote_sha256 to unsealed excerpts")
    p.add_argument("--reseal", action="append", metavar="SECTION", help="accept a changed quote for SECTION (or 'all')")
    p.set_defaults(func=cmd_seal)

    p = sub.add_parser("banner", help="print the 'law as of' line for the named sections (default: all)")
    p.add_argument("sections", nargs="*")
    p.set_defaults(func=cmd_banner)

    p = sub.add_parser("render", help="print the named rows, or an index of all rows, under the banner")
    p.add_argument("sections", nargs="*")
    p.set_defaults(func=cmd_render)

    p = sub.add_parser("cite-check", help="flag citations in a draft that the ledger cannot support")
    p.add_argument("file", help="draft file, or - for standard input")
    p.add_argument("--strict", action="store_true", help="fail on WARN as well as FAIL")
    p.set_defaults(func=cmd_cite_check)

    p = sub.add_parser("quote-check", help="confirm a quotation is part of a ledger excerpt")
    p.add_argument("section")
    p.add_argument("--pin", help="pin the quotation is attributed to, for example '(a)(5)'")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--text")
    group.add_argument("--file")
    p.set_defaults(func=cmd_quote_check)

    p = sub.add_parser("verify-capture", help="confirm each excerpt of a row is verbatim in a saved copy of its source page")
    p.add_argument("section")
    p.add_argument("file", help="the saved page (markdown or text)")
    p.set_defaults(func=cmd_verify_capture)

    p = sub.add_parser("export", help="write authority records, one JSON object per line")
    p.add_argument("--out", help="output file (default: standard output)")
    p.set_defaults(func=cmd_export)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
