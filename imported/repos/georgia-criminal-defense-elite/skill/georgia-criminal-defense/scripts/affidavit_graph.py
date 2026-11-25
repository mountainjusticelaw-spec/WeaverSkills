#!/usr/bin/env python3
"""Warrant-affidavit provenance and dependency checker (stdlib only).

Purpose: routing safeguards for Franks/Miller analysis — NOT legal determinations.
It never outputs "suppress"; it outputs what must be re-reviewed by counsel.

Authority basis (ledger): SU-1, SU-2 (Miller v. State, S26A0374 (Ga. 2026));
SU-5 (Tatum, 319 Ga. 187); SU-6 (Mobley, 307 Ga. 59); Franks, 438 U.S. 154.

Input JSON (schemas/affidavit-assertion.schema.json):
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
    nodes = {}
    for n in data.get("nodes", []):
        if n.get("kind") not in KINDS:
            raise GraphError(f"bad kind for {n.get('id')}: {n.get('kind')}")
        if n["id"] in nodes:
            raise GraphError(f"duplicate node {n['id']}")
        nodes[n["id"]] = n
    out, inc = {k: [] for k in nodes}, {k: [] for k in nodes}
    for e in data.get("edges", []):
        if e["from"] not in nodes or e["to"] not in nodes:
            raise GraphError(f"edge references unknown node: {e}")
        if e["type"] not in EDGE_TYPES:
            raise GraphError(f"bad edge type: {e['type']}")
        out[e["from"]].append(e)
        inc[e["to"]].append(e)
    for n in nodes.values():
        c = n.get("copy_of")
        if c is not None and c not in nodes:
            raise GraphError(f"{n['id']} copy_of unknown {c}")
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
    seen, q = set(start), deque(start)
    while q:
        cur = q.popleft()
        for e in g["out"][cur]:
            if e["to"] not in seen:
                seen.add(e["to"])
                q.append(e["to"])
    return sorted(seen - start)


def tip_status(g: dict, tip_id: str, excised: set[str]) -> dict:
    """Independent corroboration remaining for a tip after excision. Copies collapse to one origin."""
    ex = expand_excised(g, excised)
    corr = [e["from"] for e in g["in"][tip_id] if e["type"] == "corroborates"]
    remaining = [c for c in corr if c not in ex]
    origins = sorted({root_origin(g, c) for c in remaining})
    status = "CORROBORATION_REMAINS_REVIEW" if origins else "UNCORROBORATED_REMOVE_TIP_BEFORE_PC_REVIEW"
    return {"tip": tip_id, "independent_origins": origins, "status": status,
            "note": "Counsel decides sufficiency; copies are not independent sources."}


def warrant_support(g: dict, warrant_id: str, excised: set[str]) -> dict:
    ex = expand_excised(g, excised)
    sup = [e["from"] for e in g["in"][warrant_id] if e["type"] == "supports_pc"]
    tips_dead = {s for s in sup if g["nodes"][s]["kind"] == "tip"
                 and tip_status(g, s, excised)["status"].startswith("UNCORROBORATED")}
    tainted_inputs = set()
    for s in sup:
        if g["nodes"][s]["kind"] == "assertion":
            # assertion derived from evidence produced by a warrant that is itself affected
            for e in g["in"][s]:
                if e["type"] == "used_in" and e["from"] in invalidated(g, excised):
                    tainted_inputs.add(s)
    remaining = [s for s in sup if s not in ex and s not in tips_dead and s not in tainted_inputs]
    return {"warrant": warrant_id, "remaining_support": sorted(remaining),
            "removed": sorted((set(sup) & ex) | tips_dead),
            "derivative_review": sorted(tainted_inputs),
            "status": "PC_REASSESSMENT_REQUIRED" if (set(sup) - set(remaining)) else "UNAFFECTED"}


# ---- threshold classifiers (routing only) -------------------------------------------------

def franks_threshold(rec: dict) -> str:
    """rec keys: falsity_evidence, culpability_evidence, offer_of_proof, material_after_correction
    values True/False/None(unknown)."""
    keys = ["falsity_evidence", "culpability_evidence", "offer_of_proof", "material_after_correction"]
    if any(rec.get(k) is None for k in keys):
        return "UNRESOLVED_PREDICATE"
    if not rec["falsity_evidence"] or not rec["culpability_evidence"]:
        return "INVESTIGATE_THRESHOLD_NOT_MET"
    if not rec["offer_of_proof"]:
        return "OFFER_OF_PROOF_REQUIRED"
    if not rec["material_after_correction"]:
        return "IMMATERIAL_AFTER_CORRECTION"
    return "HEARING_REQUEST_SUPPORTED_MERITS_UNDETERMINED"


def device_authority(rec: dict) -> str:
    """D14 M-10 fix: an explicit False always means content authority is missing; None is unresolved."""
    ca = rec.get("content_authority")
    if ca is None:
        return "UNRESOLVED_PREDICATE"
    if ca is False:
        return "CONTENT_SEARCH_AUTHORITY_MISSING"
    return "MAP_SCOPE_TO_EACH_EXTRACTION"


def independent_source(rec: dict) -> str:
    """Tatum: excised-PC-remains is necessary, not sufficient; need 'not prompted' finding."""
    if rec.get("pc_after_excision") is None:
        return "UNRESOLVED_PREDICATE"          # D14 M-10: excision analysis is a required predicate
    if rec.get("pc_after_excision") is False:
        return "NOT_INDEPENDENT"
    if rec.get("prompted_by_illegality") is None:
        return "FINDING_REQUIRED_PROMPTED"
    if rec.get("prompted_by_illegality"):
        return "NOT_INDEPENDENT"
    return "INDEPENDENT_SOURCE_ARGUABLE_COUNSEL_REVIEW"


def inevitable_discovery(rec: dict) -> str:
    """Mobley: reasonable probability + lawful means actively pursued."""
    if rec.get("active_pursuit_before_illegality") is not True:
        return "NOT_ESTABLISHED"
    return "ARGUABLE_COUNSEL_REVIEW"


def good_faith_class(basis: str) -> str:
    b = (basis or "").lower()
    if b in {"training", "prosecutor_advice", "policy"}:
        return "NOT_BINDING_PRECEDENT_MOBLEY"
    if b == "warrant":
        return "LEON_TYPE_GARY_BARS_RESEARCH_CURRENCY"
    if b == "binding_appellate_precedent":
        return "DAVIS_TYPE_OPEN_IN_GEORGIA"
    return "UNCLASSIFIED_STATE_MUST_IDENTIFY"


def attenuation(rec: dict) -> dict:
    """Brown v. Illinois, 422 U.S. 590 (1975) / Utah v. Strieff, 579 U.S. 232 (2016) factors [KNOWN —
    Georgia application unresearched]. rec: {minutes_between, intervening: str|None, flagrancy:
    'purposeful'|'flagrant'|'negligent'|'none'|None, miranda_only: bool}. Factor record — no verdict."""
    flags, missing = [], []
    if rec.get("minutes_between") is None:
        missing.append("temporal proximity")
    elif rec["minutes_between"] < 60:
        flags.append("CLOSE_TEMPORAL_PROXIMITY")
    iv = rec.get("intervening")
    if iv is None:
        missing.append("intervening circumstance")
    elif iv in {"none", ""}:
        flags.append("NO_INTERVENING_CIRCUMSTANCE")
    elif iv == "preexisting_valid_warrant":
        flags.append("STRIEFF_TYPE_INTERVENING_CIRCUMSTANCE")
    if rec.get("miranda_only"):
        flags.append("MIRANDA_WARNINGS_ALONE_NOT_DISPOSITIVE_BROWN")
    fl = rec.get("flagrancy")
    if fl is None:
        missing.append("purpose and flagrancy of misconduct")
    elif fl in {"purposeful", "flagrant"}:
        flags.append("PURPOSEFUL_OR_FLAGRANT_MISCONDUCT")
    return {"flags": flags, "missing_findings": missing,
            "status": "FINDINGS_REQUIRED" if missing else "FACTOR_RECORD_COMPLETE_COUNSEL_REVIEW",
            "burden": "State (proponent of the exception) — verify Georgia authority"}


def traffic_prolongation(rec: dict) -> list[str]:
    """rec: {diversions: [{start,end,concurrent_with_mission_task: bool, reviewed: bool}],
             mission_complete_at, consent_at}  (times as seconds)."""
    flags = []
    for d in rec.get("diversions", []):
        if not d.get("concurrent_with_mission_task"):
            flags.append(f"DIVERSION_ADDS_TIME_{d['start']}-{d['end']}")
        if not d.get("reviewed", False):
            flags.append(f"DIVERSION_UNREVIEWED_{d['start']}-{d['end']}")
    mc, ca = rec.get("mission_complete_at"), rec.get("consent_at")
    if mc is not None and ca is not None and ca > mc:
        flags.append("CONSENT_AFTER_MISSION_COMPLETE_TAINT_REVIEW")
    if not flags:
        flags.append("NO_FLAG_COUNSEL_VERIFY_TIMELINE")
    return flags


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("file")
    c.add_argument("--excise", action="append", default=[])
    c.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        g = load(json.load(open(a.file)))
    except (GraphError, KeyError, json.JSONDecodeError) as e:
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
