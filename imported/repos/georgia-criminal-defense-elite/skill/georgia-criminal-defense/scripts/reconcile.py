#!/usr/bin/env python3
"""Proposition-by-proposition reconciliation: Claude register × Vincent positions × Grok (if supplied).

Run:
  python3 scripts/reconcile.py references/00-authority-ledger.md data/reconciliation/positions.json --out RECONCILIATION.md
Agreement is counted as corroboration ONLY when Claude's basis is independent or a primary re-verification —
never when Claude adopted the other system's research.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ledger_to_register as lr  # noqa: E402

CORROBORATING = {"independent", "reverified_primary"}


def build(ledger_md: str, positions: dict) -> list[dict]:
    pos = positions["positions"]
    grok = positions.get("grok_positions", {})
    out = []
    for r in lr.parse(ledger_md):
        p = pos.get(r["proposition_id"])
        rel = p["relation"] if p else "not_addressed_by_vincent"
        basis = p["claude_basis"] if p else ("independent" if r["provenance"] == "claude_independent" else r["provenance"])
        corroborated = bool(p) and rel.startswith("agree") and basis in CORROBORATING
        out.append({"id": r["proposition_id"], "proposition": r["legal_proposition"][:160],
                    "claude_status": r["verification_status"], "claude_basis": basis,
                    "vincent": p["vincent"] if p else "—", "relation": rel,
                    "grok": (f"{grok[r['proposition_id']]['grok']} [{grok[r['proposition_id']]['relation']}]"
                             if r["proposition_id"] in grok else "not addressed in intake summaries"),
                    "corroborated": corroborated,
                    "authority": r["authority"][:120],
                    "unresolved": "yes" if r["verification_status"] in {"unverified", "mixed_see_limitations"} or "U" in r["tag"].split("(")[0] else "",
                    "note": p["note"] if p else "", "attorney_approval": "pending"})
    return out


def to_md(rows: list[dict], meta: dict) -> str:
    h = ["# Reconciliation — Claude × Vincent × Grok", "",
         f"Grok: {meta['sources']['grok']}", f"Vincent: {meta['sources']['vincent']}", f"Rule: {meta['rule']}", "",
         f"Rows: {len(rows)} · Vincent-addressed: {sum(r['vincent'] != '—' for r in rows)} · "
         f"Corroborated agreements: {sum(r['corroborated'] for r in rows)} · "
         f"Disagreements/omissions: {sum(r['relation'].startswith('disagree') for r in rows)}", "",
         "| ID | Proposition | Claude status | Claude basis | Vincent | Relation | Grok | Corroborated? | Controlling authority | Unresolved | Note | Attorney approval |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    esc = lambda x: str(x).replace("|", "/")  # noqa: E731
    for r in rows:
        h.append("| " + " | ".join(esc(r[k]) for k in ["id", "proposition", "claude_status", "claude_basis", "vincent", "relation",
                                                          "grok", "corroborated", "authority", "unresolved", "note", "attorney_approval"]) + " |")
    return "\n".join(h) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ledger"); ap.add_argument("positions"); ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    with open(a.ledger, encoding="utf-8") as f:
        md = f.read()
    with open(a.positions, encoding="utf-8") as f:
        pos = json.load(f)
    rows = build(md, pos)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(to_md(rows, pos["_meta"]))
    print(f"{len(rows)} rows → {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
