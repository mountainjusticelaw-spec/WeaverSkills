#!/usr/bin/env python3
"""Convert references/00-authority-ledger.md into the comparison-ready proposition register.

Output fields follow the Volumes I–II directive §VIII. Fields this system has NOT established
are emitted as null / "not_extracted" — never inferred.

Run:
  python3 scripts/ledger_to_register.py references/00-authority-ledger.md --out register.json [--jsonl register.jsonl]
"""
from __future__ import annotations

import argparse
import json
import re
import sys

VOL_I = {"03", "04", "14", "calc"}
VOL_II = {"05", "06", "07", "09", "13", "17"}
URL = re.compile(r"(https?://\S+|(?:law\.justia\.com|www\.courtlistener\.com|legis\.ga\.gov)\S*)")


_RANK = ["unverified", "not_reverified_this_cycle", "annotation_or_other_system_synthesis", "secondary_source_only",
         "primary_located_reviewed_by_extract", "primary_text_reviewed"]


def verification(tag: str) -> str:
    """Mixed tags (e.g. 'V (text) / U (eff. date)') take the WEAKEST component (D14 M-6)."""
    parts = [p for p in re.split(r"\s/\s", tag) if p.strip()]
    if len(parts) > 1:
        vals = [_verification_one(p) for p in parts]
        known = [v for v in vals if v in _RANK]
        return min(known, key=_RANK.index) if known else "unclassified"
    return _verification_one(tag)


def _verification_one(tag: str) -> str:
    t = tag.upper()
    if "PR-EXTRACT" in t:
        return "primary_located_reviewed_by_extract"
    if "SEC" in t:
        return "secondary_source_only"
    if t.startswith("V"):
        return "primary_text_reviewed"
    if t.startswith("A"):
        return "annotation_or_other_system_synthesis"
    if t.startswith("K"):
        return "not_reverified_this_cycle"
    if t.startswith("U"):
        return "unverified"
    return "unclassified"


def source_status_weakest(tag: str) -> str:
    return "PRIMARY_TEXT_READ" if verification(tag) in {"primary_text_reviewed", "primary_located_reviewed_by_extract"} else "NOT_VERIFIED"


def source_status(tag: str) -> str:
    """Directive Phase III categories. Claude never emits ATTORNEY_APPROVED, TREATMENT_CHECKED, or
    USER_SUPPLIED_CITATOR_REPORT: no citator report has been supplied or reviewed."""
    t = tag.upper()
    if t.startswith("V") or "PRIMARY-FULL" in t or "PRIMARY-EXTRACT" in t or "PR-EXTRACT" in t:
        return "PRIMARY_TEXT_READ"
    return "NOT_VERIFIED"


def negative_treatment(col: str) -> str:
    c = col.strip()
    if c.startswith("S:✓"):
        return "lexis_protege_source_list_not_a_citator_report"
    if c.startswith("S:!"):
        return "negative_treatment_noted"
    return "not_checked"


def provenance(src: str, tag: str = "", pid: str = "") -> str:
    s = src.lower()
    if pid.startswith("V-") and "INDEPENDENTLY VERIFIED BY CLAUDE" not in tag.upper():
        return "vlex_vincent_attorney_supplied"   # ledger convention: V-rows were adopted from Vincent Vol. I
    if "vincent" in s:
        return "vlex_vincent_attorney_supplied"
    if "lexis" in s or "protégé" in s or "protege" in s:
        return "lexis_protege_attorney_supplied"
    if "annotation" in s or "via " in s or "trackers" in s or "secondary" in s:
        return "annotation"
    if any(d in s for d in ("justia", "gasupreme", "gaappeals", "courtlistener", "legis.ga.gov", "supremecourt.gov",
                            "efast", "uscr", "georgia.gov", "crs ", "ga. l.", "slip", "s2", "s1", "a2", "a1")):
        return "claude_independent"
    if any(k in tag.upper() for k in ("PRIMARY-FULL", "PRIMARY-EXTRACT", "PR-EXTRACT", "PRIMARY_TEXT_READ", "INDEPENDENTLY VERIFIED BY CLAUDE")):
        return "claude_independent"
    return "unknown"   # D14 M-6: never default to independent


def volume(mods: str) -> str:
    ms = {m.strip().split()[0] for m in mods.split(",") if m.strip()}
    if ms & VOL_I and not ms & VOL_II:
        return "I"
    if ms & VOL_II and not ms & VOL_I:
        return "II"
    return "cross"


def parse(md: str) -> list[dict]:
    rows = []
    for line in md.splitlines():
        if not re.match(r"^\| [A-Z0-9]+-\d+ \|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 7:
            continue
        pid, prop, tag, src, shep, checked, mods = cells[:7]
        url = URL.search(src)
        rows.append({
            "proposition_id": pid,
            "volume": volume(mods),
            "module": mods,
            "legal_proposition": prop,
            "authority": src,
            "pinpoint": "not_extracted",
            "source_url": url.group(0) if url else None,
            "court": None,
            "holding_or_dicta": "unclassified",
            "operative_date": None,
            "applicable_version": None,
            "factual_predicates": None,
            "contrary_authority": None,
            "negative_treatment_status": negative_treatment(shep),
            "verification_status": verification(tag),
            "source_status": source_status_weakest(tag),
            "tag": tag,
            "provenance": provenance(src, tag, pid),
            "independent_of_vincent": provenance(src, tag, pid) != "vlex_vincent_attorney_supplied" or "independently verified by claude" in tag.lower(),
            "independently_verified_by_claude": "independently verified by claude" in tag.lower() or provenance(src, tag, pid) == "claude_independent",
            "confidence_basis": f"ledger tag {tag}; checked {checked}",
            "limitations": "Fields marked null/not_extracted were not established by this system.",
            "last_checked": checked,
            "attorney_approval_required": True,
        })
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ledger")
    ap.add_argument("--out", required=True)
    ap.add_argument("--jsonl")
    a = ap.parse_args(argv)
    rows = parse(open(a.ledger, encoding="utf-8").read())
    if not rows:
        print("no rows parsed", file=sys.stderr)
        return 1
    json.dump({"generated_from": a.ledger, "count": len(rows), "propositions": rows},
              open(a.out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    if a.jsonl:
        with open(a.jsonl, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(rows)} propositions → {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
