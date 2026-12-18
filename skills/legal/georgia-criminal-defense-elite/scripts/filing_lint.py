#!/usr/bin/env python3
"""Pre-filing lint for COURT-FACING documents (D14 M-3). Fails if internal material could reach a filing.

Blocks: authority tags [V] [A] [K] [U] (incl. "[A —", "[U —"), PRIMARY_TEXT_READ / NOT_VERIFIED / status words,
"VERIFICATION", "HANDOFF", "INTERNAL", "STRATEGY", "TODO", "TBD", HTML comments, "____" blanks, ledger IDs (e.g., P-8, SU-3),
and AI/tool references ("Claude", "Vincent", "Grok", "Protégé", "AI-generated").

Run:  python3 scripts/filing_lint.py draft_motion.md [more files]
Exit: 0 clean · 1 blocked · 2 unreadable
"""
from __future__ import annotations

import re
import sys

CHECKS = [
    ("authority_tag", re.compile(r"\[(?:V|A|K|U)(?:\s*[—\-(][^\]]*)?\]")),
    ("status_word", re.compile(r"\b(?:PRIMARY_TEXT_READ|PRIMARY-FULL|PRIMARY-EXTRACT|NOT_VERIFIED|NOT-LOCATED|SECONDARY|PROVISIONAL|ATTORNEY_APPROVED)\b")),
    ("internal_header", re.compile(r"\b(?:VERIFICATION|HANDOFF|INTERNAL|STRATEGY|STEELMAN|TODO|TBD)\b")),
    ("placeholder", re.compile(r"\[(?:PLACEHOLDER|VERIFY|MISSING|INSERT|PENDING)[^\]]*\]", re.I)),
    ("elite_note", re.compile(r"\b(?:AR-[A-Z]+-\d+|PENDING-PROFILE|BELOW FLOOR|SYNTHETIC-[A-Z0-9-]+)\b")),
    ("html_comment", re.compile(r"<!--")),
    ("blank", re.compile(r"_{4,}")),
    ("ledger_id", re.compile(r"\b(?:P|H|PR|SU|ST|DS|SI|ID|AB|CP|I|V|E|C|D|O|T|S|H176|RV|EV|TR|AP)-\d{1,2}\b")),
    ("ai_reference", re.compile(r"\b(?:Claude|Vincent|Grok|Prot[ée]g[ée]|ChatGPT|AI-generated|language model)\b", re.I)),
]


def lint_text(text: str) -> list[tuple[int, str, str]]:
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        for name, rx in CHECKS:
            m = rx.search(line)
            if m:
                out.append((i, name, m.group(0)))
    return out


def main(argv=None) -> int:
    paths = (argv if argv is not None else sys.argv[1:])
    if not paths:
        print(__doc__)
        return 2
    bad = 0
    for p in paths:
        try:
            with open(p, encoding="utf-8") as fh:
                text = fh.read()
        except (OSError, UnicodeError) as e:
            print(f"UNREADABLE {p}: {e}", file=sys.stderr)
            return 2
        if not text.strip():
            print(f"EMPTY {p}")
            return 2
        for ln, name, hit in lint_text(text):
            bad += 1
            print(f"BLOCK {p}:{ln} [{name}] {hit}")
    print(f"{bad} finding(s) — {'NOT FILEABLE' if bad else 'no pattern match (manual review still required)'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
