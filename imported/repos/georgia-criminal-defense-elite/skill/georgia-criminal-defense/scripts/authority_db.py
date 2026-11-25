#!/usr/bin/env python3
"""
authority_db.py — validate and query the proposition-level authority library (stdlib only).

Run:
  python3 scripts/authority_db.py validate data/authorities.jsonl
  python3 scripts/authority_db.py lookup data/authorities.jsonl --key misd-revocation-cap --date 2026-10-29
  python3 scripts/authority_db.py stale data/authorities.jsonl --today 2026-10-30
Tests:
  python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

KINDS = {"statute", "rule", "case", "constitution", "act", "order"}
TAGS = {"V", "A", "K", "U"}
TIERS = {"candidate", "reviewed", "trusted", "stale", "rejected"}
PREC = {"binding", "physical_precedent", "persuasive", "unpublished"}
APPLIES = {"offense_date", "procedural_date", "per_act_clause"}
REQUIRED = ["id", "key", "kind", "citation", "jurisdiction", "proposition", "tag",
            "source_url", "verified_on", "revalidate_by", "trust_tier", "modules"]


def load(path: str) -> list[dict]:
    out = []
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.strip()
            if line and not line.startswith("//"):
                rec = json.loads(line)
                rec["_line"] = n
                out.append(rec)
    return out


def _date(v):
    return dt.date.fromisoformat(v) if v else None


def validate(records: list[dict]) -> list[str]:
    errs, ids = [], set()
    for r in records:
        where = f"line {r.get('_line')} ({r.get('id')})"
        for f in REQUIRED:
            if f not in r or r[f] in (None, "", []):
                errs.append(f"{where}: missing {f}")
        if r.get("id") in ids:
            errs.append(f"{where}: duplicate id")
        ids.add(r.get("id"))
        if r.get("kind") not in KINDS:
            errs.append(f"{where}: bad kind")
        if r.get("tag") not in TAGS:
            errs.append(f"{where}: bad tag")
        if r.get("trust_tier") not in TIERS:
            errs.append(f"{where}: bad trust_tier")
        for f in ("verified_on", "revalidate_by", "effective_from", "effective_to"):
            try:
                _date(r.get(f))
            except ValueError:
                errs.append(f"{where}: bad date {f}")
        if r.get("trust_tier") == "trusted" and not (r.get("tag") == "V" and r.get("quote") and r.get("approved_by")):
            errs.append(f"{where}: trusted requires tag V, quote, approved_by")
        if r.get("tag") == "U" and r.get("trust_tier") not in ("candidate", "rejected"):
            errs.append(f"{where}: tag U cannot be {r.get('trust_tier')}")
        if r.get("kind") == "case":
            if r.get("precedential") not in PREC:
                errs.append(f"{where}: case needs precedential")
            if not isinstance(r.get("treatment"), dict):
                errs.append(f"{where}: case needs treatment object")
        if r.get("kind") in ("statute", "rule") and r.get("applies_by") not in APPLIES:
            errs.append(f"{where}: statute/rule needs applies_by")
    for r in records:
        sb = r.get("superseded_by")
        if sb and sb not in ids:
            errs.append(f"line {r['_line']} ({r['id']}): superseded_by unknown id {sb}")
    return errs


def lookup(records: list[dict], key: str, on: dt.date, today: dt.date | None = None) -> dict:
    """Return the record governing `key` on date `on`, with warnings; STOP on ambiguity."""
    by_id = {r["id"]: r for r in records}
    cands = [r for r in records if r.get("key") == key]
    if not cands:
        return {"status": "STOP", "reason": f"no authority for key '{key}'"}
    kept, warnings = [], []
    for r in cands:
        if r.get("applies_by") == "per_act_clause":
            return {"status": "STOP", "reason": f"{r['id']}: read the Act's applicability clause before selecting"}
        start, end = _date(r.get("effective_from")), _date(r.get("effective_to"))
        if (start is None or start <= on) and (end is None or on < end):
            kept.append(r)
    if len(kept) != 1:
        return {"status": "STOP", "reason": f"{len(kept)} versions match {on.isoformat()} for '{key}'",
                "candidates": [r["id"] for r in kept]}
    rec = kept[0]
    sb = rec.get("superseded_by")
    if sb and sb in by_id:
        sup = by_id[sb]
        sup_start = _date(sup.get("effective_from"))
        if sup_start is None or on >= sup_start:
            warnings.append(f"{rec['id']} superseded by {sb} — returning superseding authority")
            rec = sup
    if rec.get("trust_tier") == "rejected":  # D14 m-6 — refined: historical windows remain answerable
        if rec.get("effective_to"):
            warnings.append(f"{rec['id']} is REJECTED as current authority — returned only as HISTORICAL law for "
                            f"{on.isoformat()} (window ends {rec['effective_to']})")
        else:
            return {"status": "STOP", "reason": f"{rec['id']} is a REJECTED record with no historical window — do not rely on it"}
    if rec.get("tag") != "V":
        warnings.append(f"tag {rec.get('tag')} — not verified against primary text")
    if _date(rec["revalidate_by"]) < (today or dt.date.today()):
        warnings.append("record is past revalidate_by — stale")
    return {"status": "OK", "record": {k: v for k, v in rec.items() if k != "_line"}, "warnings": warnings}


def select(records: list[dict], key: str, *, offense_date: dt.date | None = None,
           procedural_date: dt.date | None = None) -> dict:
    """Pick the governing version using the record's own applies_by: substantive law by offense date,
    procedure by event date; STOP when the required date is missing or the Act clause controls."""
    cands = [r for r in records if r.get("key") == key]
    if not cands:
        return {"status": "STOP", "reason": f"no authority for key '{key}'"}
    modes = {r.get("applies_by") for r in cands if r.get("kind") in ("statute", "rule")} or {"procedural_date"}
    if "per_act_clause" in modes:
        return {"status": "STOP", "reason": "read the Act's applicability clause before selecting"}
    if len(modes) > 1:
        return {"status": "STOP", "reason": f"inconsistent applies_by across versions: {sorted(modes)}"}
    mode = modes.pop()
    on = offense_date if mode == "offense_date" else procedural_date
    if on is None:
        return {"status": "STOP", "reason": f"{mode} required to select a version of '{key}'"}
    res = lookup(records, key, on)
    res["selected_by"] = mode
    return res


def stale(records: list[dict], today: dt.date) -> list[str]:
    return [r["id"] for r in records if _date(r["revalidate_by"]) < today]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate"); v.add_argument("path")
    lk = sub.add_parser("lookup"); lk.add_argument("path"); lk.add_argument("--key", required=True); lk.add_argument("--date", required=True)
    st = sub.add_parser("stale"); st.add_argument("path"); st.add_argument("--today", required=True)
    a = ap.parse_args(argv)
    recs = load(a.path)
    if a.cmd == "validate":
        errs = validate(recs)
        print("\n".join(errs) if errs else f"OK — {len(recs)} records valid")
        return 1 if errs else 0
    if a.cmd == "lookup":
        print(json.dumps(lookup(recs, a.key, dt.date.fromisoformat(a.date)), indent=2))
        return 0
    print("\n".join(stale(recs, dt.date.fromisoformat(a.today))) or "none stale")
    return 0


if __name__ == "__main__":
    sys.exit(main())
