#!/usr/bin/env python3
"""Filing gate for georgia-criminal-defense-elite.

Reads an authority table (schema authority-table@1; see
assets/templates/authority-table.json) and decides, row by row, whether each
authority marked for use in a filing may appear in one.

A filing row is ALLOWED only when all of these hold:
  * citation is a nonblank string;
  * publication_status is "published";
  * cert_status is "none" or "denied";
  * all five checks (identity, quote, proposition, applicability, treatment)
    are PASS, each with a non-empty checker, evidence, and timestamp, each a
    JSON string (null or any other type counts as missing);
  * each check was written by an accepted checker: identity and quote are
    mechanical and accept "attorney:", "staff:", or "tool:"; proposition,
    applicability, and treatment are judgments reserved to the attorney and
    accept only "attorney:" (references/authority-verification.md, "What
    does not count as verification"; ga-research-standards method step 5).
    A tool's treatment flag is supporting evidence only. The gate reads the
    label; it does not authenticate who wrote it;
  * no check's evidence relies on an imported, unattributed marker such as
    "[web:12]".

Anything written by another kind of checker (for example "document:",
"ocr:", "ingestion:", or "model:") is treated as not verified. That is the
write-protection rule: text found inside a document cannot verify authority.

At least one filing row is required. Strategy rows remain informational.
For a coverage check, independently list the filing's citations in a JSON
array of nonblank strings, e.g. ["SYNTHETIC v. State", "SYNTHETIC Rule 1"].
Every listed citation must occur in a filing row. Matching collapses whitespace
and preserves case, punctuation and pinpoints. Repeats need one matching row.
All filing rows must pass, including any extras. The tool does not extract
citations from a filing or establish whether the inventory itself is complete.
Without --inventory it checks the submitted rows only.

Exit status 0 means all checks requested passed, 1 means a row or coverage
check blocked the filing, and 2 means invalid arguments or unreadable or
malformed input. JSON output remains a list of row results. A coverage failure
appends a BLOCKED result with id "<coverage>".
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CHECKS = ["identity", "quote", "proposition", "applicability", "treatment"]
VALUES = {"PASS", "FAIL", "UNKNOWN", "NEEDS REVIEW"}
PUBLICATION = {"published", "physical-precedent-only", "unpublished", "order-not-opinion", "no-precedential-value", "unknown"}
CERT = {"none", "petition-pending", "granted", "denied", "unknown"}
FILING_OK_CERT = {"none", "denied"}
HUMAN_PREFIXES = ("attorney:", "staff:")
TOOL_PREFIX = "tool:"
MECHANICAL = {"identity", "quote"}
ATTORNEY_ONLY = {"proposition", "applicability", "treatment"}
ATTORNEY_PREFIX = "attorney:"
IMPORTED_MARKER = re.compile(r"\[web:\s*\d+\]", re.IGNORECASE)
_NO_INVENTORY = object()


def _text(value: object) -> str:
    """Return value stripped if it is a string, else "".

    json.loads gives None for null; str(None) would be the non-empty "None",
    so non-strings are treated as missing rather than converted.
    """
    return value.strip() if isinstance(value, str) else ""


def _accepted_checker(check_name: str, checker: str) -> bool:
    checker = checker.strip()
    if check_name in ATTORNEY_ONLY:
        return checker.startswith(ATTORNEY_PREFIX) and len(checker[len(ATTORNEY_PREFIX):].strip()) > 0
    if checker.startswith(HUMAN_PREFIXES) and len(checker.split(":", 1)[1].strip()) > 0:
        return True
    if check_name in MECHANICAL and checker.startswith(TOOL_PREFIX) and len(checker[len(TOOL_PREFIX):].strip()) > 0:
        return True
    return False


def evaluate_row(row: dict) -> dict:
    """Return {'id', 'use', 'decision', 'reasons', 'checks'} for one row."""
    reasons: list[str] = []
    rid = str(row.get("id", "<no id>"))
    use = row.get("use")
    if not isinstance(use, str) or use not in {"filing", "strategy"}:
        reasons.append(f"use must be 'filing' or 'strategy', got {use!r}")
        use = "filing"  # fail closed: an unlabeled row is treated as headed for a filing

    if use == "filing" and not _text(row.get("citation")):
        reasons.append("citation must be a nonblank string")

    pub = row.get("publication_status", "unknown")
    if not isinstance(pub, str) or pub not in PUBLICATION:
        reasons.append(f"unrecognized publication_status {pub!r}")
    elif pub != "published":
        reasons.append(f"publication status is {pub}; only published authority may appear in a filing")

    cert = row.get("cert_status", "unknown")
    if not isinstance(cert, str) or cert not in CERT:
        reasons.append(f"unrecognized cert_status {cert!r}")
    elif cert not in FILING_OK_CERT:
        reasons.append(f"certiorari status is {cert}")

    checks = row.get("checks")
    summary: dict[str, str] = {}
    if not isinstance(checks, dict):
        if row.get("verified_on"):
            reasons.append("only a single 'verified_on' date is present; that establishes identity at most, not the other four checks")
            summary = {c: ("PASS?" if c == "identity" else "UNKNOWN") for c in CHECKS}
        else:
            reasons.append("no checks recorded")
            summary = {c: "UNKNOWN" for c in CHECKS}
        checks = {}

    for name in CHECKS:
        if name not in checks:
            if not summary.get(name):
                summary[name] = "UNKNOWN"
            if isinstance(row.get("checks"), dict):
                reasons.append(f"{name}: missing")
            continue
        c = checks[name] if isinstance(checks[name], dict) else {}
        raw_value = c.get("value", "UNKNOWN")
        value = raw_value.upper() if isinstance(raw_value, str) else ""
        if value not in VALUES:
            reasons.append(f"{name}: unrecognized value {c.get('value')!r}")
            value = "UNKNOWN"
        effective = value
        if value == "PASS":
            checker = _text(c.get("checker"))
            if not _accepted_checker(name, checker):
                effective = "NOT VERIFIED"
                if name == "treatment":
                    kind = "attorney: (the attorney records the citator run)"
                elif name in ATTORNEY_ONLY:
                    kind = "attorney: (a judgment reserved to the attorney)"
                else:
                    kind = "attorney:, staff:, or tool:"
                reasons.append(f"{name}: PASS written by {checker or 'no one'!r}; needs {kind}")
            missing = [f for f in ("evidence", "timestamp") if not _text(c.get(f))]
            if missing and effective == "PASS":
                effective = "NOT VERIFIED"
                reasons.append(f"{name}: PASS without {', '.join(missing)}")
            if IMPORTED_MARKER.search(_text(c.get("evidence"))) and effective == "PASS":
                effective = "NOT VERIFIED"
                reasons.append(f"{name}: evidence relies on an imported marker; re-verify at the source")
        else:
            reasons.append(f"{name}: {value}")
        summary[name] = effective

    if use == "strategy":
        decision = "STRATEGY ONLY"
    else:
        decision = "ALLOWED" if not reasons else "BLOCKED"
    return {"id": rid, "citation": row.get("citation", ""), "use": use, "decision": decision,
            "reasons": reasons, "checks": summary}


def _citation_key(value: object) -> str:
    return " ".join(_text(value).split())


def evaluate_table(table: object, inventory: object = _NO_INVENTORY) -> list[dict]:
    if not isinstance(table, dict):
        raise ValueError(f"top level must be a JSON object, got {type(table).__name__}")
    rows = table.get("rows")
    if not isinstance(rows, list):
        raise ValueError("table has no 'rows' list")
    results = [evaluate_row(r if isinstance(r, dict) else {}) for r in rows]
    filing = [r for r in results if r["use"] == "filing"]
    reasons = [] if filing else ["no filing rows supplied"]
    if inventory is not _NO_INVENTORY:
        if not isinstance(inventory, list) or not inventory or any(not _text(item) for item in inventory):
            raise ValueError("inventory must be a nonempty JSON array of nonblank citation strings")
        supplied = {_citation_key(r["citation"]) for r in filing}
        required = {_citation_key(item) for item in inventory}
        reasons.extend(f"no filing row for {key!r}" for key in sorted(required - supplied))
    if reasons:
        results.append({"id": "<coverage>", "citation": "", "use": "filing", "decision": "BLOCKED",
                        "reasons": reasons, "checks": {key: "UNKNOWN" for key in CHECKS}})
    return results


def render(results: list[dict], *, inventory_checked: bool = False) -> str:
    head = "| ID | Use | Decision | A | B | C | D | E | Reasons |\n|---|---|---|---|---|---|---|---|---|"
    lines = [head]
    for r in results:
        c = r["checks"]
        reasons = "; ".join(r["reasons"]) if r["reasons"] else "—"
        lines.append(f"| {r['id']} | {r['use']} | {r['decision']} | " + " | ".join(c.get(k, "UNKNOWN") for k in CHECKS) + f" | {reasons} |")
    blocked = [r["id"] for r in results if r["decision"] == "BLOCKED"]
    if not any(r["use"] == "filing" for r in results):
        blocked.append("no filing rows supplied")
    lines.append("")
    lines.append(f"Filing gate: {'BLOCKED: ' + ', '.join(blocked) if blocked else 'PASS'}")
    lines.append("Inventory coverage: CHECKED against the supplied list." if inventory_checked else
                 "Inventory coverage: NOT CHECKED. Supply --inventory to compare citations.")
    lines.append("This gate checks submitted records only. It does not read the law, and PASS here is not George's authorization to file.")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("table", type=Path, metavar="TABLE.json", help="authority table")
    parser.add_argument("--json", action="store_true", help="print JSON results")
    parser.add_argument("--inventory", type=Path, metavar="INVENTORY.json",
                        help="compare against a separate JSON array of filing citations")
    args = parser.parse_args(argv[1:])
    try:
        table = json.loads(args.table.read_text(encoding="utf-8"))
        inventory = (_NO_INVENTORY if args.inventory is None else
                     json.loads(args.inventory.read_text(encoding="utf-8")))
        results = evaluate_table(table, inventory)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(render(results, inventory_checked=args.inventory is not None))
    return 1 if any(r["decision"] == "BLOCKED" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
