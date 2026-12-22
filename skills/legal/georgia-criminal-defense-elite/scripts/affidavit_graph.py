#!/usr/bin/env python3
"""Warrant-affidavit provenance and dependency checker (stdlib only).

Purpose: routing safeguards for Franks/Miller analysis — NOT legal determinations.
It never outputs "suppress"; it outputs what must be re-reviewed by counsel.

Authority basis (ledger): SU-1, SU-2 (Miller v. State, S26A0374 (Ga. 2026));
SU-5 (Tatum, 319 Ga. 187); SU-6 (Mobley, 307 Ga. 59); Franks, 438 U.S. 154.

Input JSON (assets/affidavit-assertion.schema.json):
{
  "nodes": [ {"id": "A1", "kind": "assertion|tip|warrant|evidence", "copy_of": "A0"|null,
              "origin": "Det. X" , ...}, ... ],
  "edges": [ {"from": "A1", "to": "T1", "type": "corroborates|supports_pc|produced|used_in"} ]
}
  assertion --corroborates--> tip
  assertion|tip --supports_pc--> warrant
  warrant --produced--> evidence
  evidence --used_in--> assertion   (fact learned from an earlier warrant reused later)

Run:
  python3 scripts/affidavit_graph.py check case.json --excise A1 [--excise A4] [--json]
Exit 0 always for check (it is advisory); 2 on malformed input.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import deque

KINDS = {"assertion", "tip", "warrant", "evidence"}
EDGE_TYPES = {"corroborates", "supports_pc", "produced", "used_in"}


class GraphError(ValueError):
    pass


def load(data: dict) -> dict:
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list) or not data["nodes"] or not isinstance(data.get("edges"), list):
        raise GraphError("expected nonempty nodes and an edges array")
    nodes = {}
    for n in data.get("nodes", []):
        if not isinstance(n, dict) or not isinstance(n.get("id"), str) or not n["id"].strip():
            raise GraphError("expected a nonblank node id")
        if not isinstance(n.get("kind"), str) or n["kind"] not in KINDS:
            raise GraphError(f"bad kind for {n.get('id')}: {n.get('kind')}")
        if n["id"] in nodes:
            raise GraphError(f"duplicate node {n['id']}")
        nodes[n["id"]] = n
    out, inc = {k: [] for k in nodes}, {k: [] for k in nodes}
    for e in data.get("edges", []):
        if not isinstance(e, dict) or not all(isinstance(e.get(key), str) for key in ("from", "to", "type")):
            raise GraphError("expected string edge endpoints and type")
        if e["from"] not in nodes or e["to"] not in nodes:
            raise GraphError(f"edge references unknown node: {e}")
        if e["type"] not in EDGE_TYPES:
            raise GraphError(f"bad edge type: {e['type']}")
        out[e["from"]].append(e)
        inc[e["to"]].append(e)
    for n in nodes.values():
        c = n.get("copy_of")
        if c is not None and (not isinstance(c, str) or not c.strip()):
            raise GraphError("invalid copy_of identifier")
        if c is not None and (n["kind"] != "assertion" or nodes.get(c, {}).get("kind") != "assertion"):
            raise GraphError("copy_of must link two recorded assertions")
    # A cycle of copies has no attributable source and cannot be counted as corroboration.
    for node in nodes:
        seen = set()
        while nodes[node].get("copy_of") is not None:
            if node in seen:
                raise GraphError("cycle in copy_of")
            seen.add(node)
            node = nodes[node]["copy_of"]
    return {"nodes": nodes, "out": out, "in": inc}


def root_origin(g: dict, nid: str) -> str:
    """Follow copy_of chain to the original assertion (cycle-safe)."""
    seen = set()
    cur = nid
    while g["nodes"][cur].get("copy_of") and cur not in seen:
        seen.add(cur)
        cur = g["nodes"][cur]["copy_of"]
    return cur


def expand_excised(g: dict, excised: set[str]) -> set[str]:
    """Excising an assertion excises every copy of it (Miller: copying does not insulate)."""
    roots = {root_origin(g, x) for x in excised}
    return {nid for nid, n in g["nodes"].items()
            if n["kind"] == "assertion" and root_origin(g, nid) in roots} | set(excised)


def invalidated(g: dict, excised: set[str]) -> list[str]:
    """Every node downstream of an excised assertion needs counsel re-review. Cycle-safe BFS."""
    start = expand_excised(g, excised)
    # Follow copies even when the copied assertion first appears downstream of a warrant.
    copies = {}
    for nid in g["nodes"]:
        copies.setdefault(root_origin(g, nid), set()).add(nid)
    seen, q = set(start), deque(start)
    while q:
        cur = q.popleft()
        for e in g["out"][cur]:
            for target in copies[root_origin(g, e["to"])] - seen:
                seen.add(target)
                q.append(target)
    return sorted(seen - start)


def tip_status(g: dict, tip_id: str, excised: set[str]) -> dict:
    """Independent corroboration remaining for a tip after excision. Copies collapse to one origin."""
    ex = expand_excised(g, excised)
    corr = [e["from"] for e in g["in"][tip_id] if e["type"] == "corroborates"]
    affected = ex.union(invalidated(g, excised))
    remaining = [c for c in corr if c not in affected]
    origins = sorted({root_origin(g, c) for c in remaining})
    status = "CORROBORATION_REMAINS_REVIEW" if origins else "UNCORROBORATED_REVIEW_BEFORE_RELIANCE"
    return {"tip": tip_id, "independent_origins": origins, "status": status,
            "note": "Counsel decides sufficiency; copies are not independent sources."}


def warrant_support(g: dict, warrant_id: str, excised: set[str]) -> dict:
    ex = expand_excised(g, excised)
    sup = [e["from"] for e in g["in"][warrant_id] if e["type"] == "supports_pc"]
    tips_dead = {s for s in sup if g["nodes"][s]["kind"] == "tip"
                 and tip_status(g, s, excised)["status"].startswith("UNCORROBORATED")}
    downstream = set(invalidated(g, excised))
    tainted_inputs = (set(sup) & downstream) - tips_dead
    remaining = [s for s in sup if s not in ex and s not in tips_dead and s not in tainted_inputs]
    return {"warrant": warrant_id, "remaining_support": sorted(remaining),
            "removed": sorted((set(sup) & ex) | tips_dead),
            "derivative_review": sorted(tainted_inputs),
            "status": "PC_REASSESSMENT_REQUIRED" if (warrant_id in downstream or not remaining or set(sup) - set(remaining)) else "NO_CHANGE_IDENTIFIED_REVIEW_REQUIRED"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("file")
    c.add_argument("--excise", action="append", default=[])
    c.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        with open(a.file, encoding="utf-8") as handle:
            g = load(json.load(handle))
    except (OSError, GraphError, KeyError, ValueError, TypeError, AttributeError) as e:
        print(f"INPUT ERROR: {e}", file=sys.stderr)
        return 2
    ex = set(a.excise)
    unknown = ex - set(g["nodes"])
    if unknown:  # D14 m-5
        print(f"INPUT ERROR: unknown --excise id(s): {sorted(unknown)}", file=sys.stderr)
        return 2
    res = {"excised_incl_copies": sorted(expand_excised(g, ex)),
           "re_review": invalidated(g, ex),
           "tips": [tip_status(g, n, ex) for n, v in g["nodes"].items() if v["kind"] == "tip"],
           "warrants": [warrant_support(g, n, ex) for n, v in g["nodes"].items() if v["kind"] == "warrant"],
           "disclaimer": "Routing safeguard only. No suppression determination. Attorney review required."}
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        print("Excised (incl. copies):", ", ".join(res["excised_incl_copies"]) or "-")
        print("Re-review required:", ", ".join(res["re_review"]) or "-")
        for t in res["tips"]:
            print(f"Tip {t['tip']}: {t['status']} origins={t['independent_origins']}")
        for w in res["warrants"]:
            print(f"Warrant {w['warrant']}: {w['status']} remaining={w['remaining_support']} removed={w['removed']} derivative={w['derivative_review']}")
        print(res["disclaimer"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
