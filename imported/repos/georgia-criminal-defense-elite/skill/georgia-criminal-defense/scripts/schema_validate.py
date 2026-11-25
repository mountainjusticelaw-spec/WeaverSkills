#!/usr/bin/env python3
"""Minimal JSON-Schema (2020-12 subset) validator — stdlib only.

Supports: type (incl. list of types), required, properties, items, enum, const,
format=date (ISO YYYY-MM-DD). Unknown keywords are ignored (documented limitation).

Run:
  python3 scripts/schema_validate.py schemas/affidavit-assertion.schema.json case.json
  python3 scripts/schema_validate.py schemas/proposition.schema.json register.jsonl --jsonl
Exit: 0 valid · 1 invalid · 2 unreadable input
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

_TYPES = {"string": str, "object": dict, "array": list, "boolean": bool, "null": type(None)}


def _is_type(v, t: str) -> bool:
    if t == "integer":
        return isinstance(v, int) and not isinstance(v, bool)
    if t == "number":
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    py = _TYPES.get(t)
    return py is not None and isinstance(v, py) and not (t != "boolean" and isinstance(v, bool) and py is not bool)


def validate(inst, schema: dict, path: str = "$") -> list[str]:
    errs: list[str] = []
    t = schema.get("type")
    if t is not None:
        types = t if isinstance(t, list) else [t]
        if not any(_is_type(inst, x) for x in types):
            return [f"{path}: expected {types}, got {type(inst).__name__}"]
    if "const" in schema and inst != schema["const"]:
        errs.append(f"{path}: must equal {schema['const']!r}")
    if "enum" in schema and inst not in schema["enum"]:
        errs.append(f"{path}: {inst!r} not in enum")
    if schema.get("format") == "date" and isinstance(inst, str):
        try:
            dt.date.fromisoformat(inst)
        except ValueError:
            errs.append(f"{path}: not an ISO date: {inst!r}")
    if isinstance(inst, dict):
        for k in schema.get("required", []):
            if k not in inst:
                errs.append(f"{path}: missing required '{k}'")
        for k, sub in schema.get("properties", {}).items():
            if k in inst:
                errs.extend(validate(inst[k], sub, f"{path}.{k}"))
    if isinstance(inst, list) and "items" in schema:
        for i, v in enumerate(inst):
            errs.extend(validate(v, schema["items"], f"{path}[{i}]"))
    return errs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("schema")
    ap.add_argument("instance")
    ap.add_argument("--jsonl", action="store_true", help="validate each line as one instance")
    a = ap.parse_args(argv)
    try:
        with open(a.schema, encoding="utf-8") as f:
            schema = json.load(f)
        with open(a.instance, encoding="utf-8") as f:
            raw = f.read()
        insts = ([json.loads(ln) for ln in raw.splitlines() if ln.strip() and not ln.lstrip().startswith(("//", "#"))]
                 if a.jsonl else [json.loads(raw)])
    except (OSError, json.JSONDecodeError) as e:
        print(f"UNREADABLE: {e}", file=sys.stderr)
        return 2
    bad = 0
    for i, inst in enumerate(insts):
        for e in validate(inst, schema):
            bad += 1
            print(f"[{i}] {e}")
    print(f"{len(insts)} instance(s); {bad} error(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
