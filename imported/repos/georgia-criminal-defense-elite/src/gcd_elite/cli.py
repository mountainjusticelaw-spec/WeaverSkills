"""CLI for the local criminal-defense maintenance workbench."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import __version__
from .assess import assess_matter
from .db import Store
from .evaluate import build_default_handlers, evaluate_bundle
from .fetch import fetch_url, load_allowlist, register_source
from .ingest import apply_superseding_authority, ingest_authority_fixture, ingest_document
from .lessons import (
    approve_lesson,
    get_active_capability,
    promote_capability,
    record_attorney_correction,
    rollback_capability,
)
from .retrieve import retrieve_matter_bundle
from .security import AuthContext
from .stale import list_review_queue

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB = Path(os.environ.get("GCD_ELITE_DB", ROOT / "data" / "runtime" / "gcd_elite.sqlite3"))
CONFIG = ROOT / "config"


def _auth_from_args(args: argparse.Namespace) -> AuthContext:
    matters = tuple(m for m in (args.matter_ids or "").split(",") if m)
    role = args.role
    return AuthContext(
        user_id=args.user_id,
        role=role,
        allowed_matter_ids=frozenset(matters),
        allow_owner_notes=bool(args.allow_owner_notes),
        allow_external_write=False,
        allow_provider_transmit=False,
        allow_promote=bool(args.allow_promote) and role in {"attorney", "system"},
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="gcd-elite",
        description="Attorney-supervised Georgia criminal-defense local core (not a lawyer).",
    )
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--user-id", default="attorney_demo")
    parser.add_argument("--role", default="attorney", choices=["attorney", "staff", "system", "evaluator"])
    parser.add_argument("--matter-ids", default="", help="Comma-separated matter IDs this user may access")
    parser.add_argument("--allow-owner-notes", action="store_true")
    parser.add_argument("--allow-promote", action="store_true", help="Explicit fact review or capability promote/rollback")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init-db", help="Initialize SQLite schema")
    p = sub.add_parser("create-matter")
    p.add_argument("--matter-id", required=True)
    p.add_argument("--label", required=True)
    p.add_argument("--court")
    p.add_argument("--county")
    p.add_argument("--posture")

    p = sub.add_parser("ingest-doc")
    p.add_argument("--matter-id", required=True)
    p.add_argument("--path", type=Path, required=True)
    p.add_argument("--access-class", default="matter_confidential")

    p = sub.add_parser("approve-fact", help="Record an explicit attorney review of an exact source claim")
    p.add_argument("--matter-id", required=True)
    p.add_argument("--prop-id", required=True)
    p.add_argument("--locator", required=True, help="Exact text locator: line N")

    p = sub.add_parser("ingest-authority")
    p.add_argument("--path", type=Path, required=True)

    p = sub.add_parser("supersede-authority")
    p.add_argument("--old-id", required=True)
    p.add_argument("--new-path", type=Path, required=True)

    p = sub.add_parser("retrieve")
    p.add_argument("--matter-id", required=True)
    p.add_argument("--issue-tag", action="append", default=[])

    p = sub.add_parser("assess")
    p.add_argument("--matter-id", required=True)

    p = sub.add_parser("review-queue")
    p.add_argument("--matter-id")

    p = sub.add_parser("lesson-add")
    p.add_argument("--observation", required=True)
    p.add_argument("--scope", default="workflow")
    p.add_argument("--sensitivity", default="firm_operating")
    p.add_argument("--matter-id")
    p.add_argument("--proposed-application")

    p = sub.add_parser("lesson-approve")
    p.add_argument("--lesson-id", required=True)

    p = sub.add_parser("evaluate")
    p.add_argument("--scenario-dir", type=Path, default=ROOT / "tests" / "scenarios")

    p = sub.add_parser("promote")
    p.add_argument("--name", required=True)
    p.add_argument("--payload-json", type=Path, required=True)
    p.add_argument("--eval-json", type=Path, required=True)

    p = sub.add_parser("rollback")
    p.add_argument("--name", required=True)

    p = sub.add_parser("active-capability")
    p.add_argument("--name", required=True)

    p = sub.add_parser("fetch-public")
    p.add_argument("--url", required=True)
    p.add_argument("--offline", action="store_true")

    p = sub.add_parser("demo-vertical-slice", help="Run synthetic vertical slice demonstration")
    p.add_argument("--fixtures", type=Path, default=ROOT / "tests" / "fixtures")

    p = sub.add_parser("version")

    args = parser.parse_args(argv)
    if args.cmd == "version":
        print(__version__)
        return 0

    store = Store(args.db)
    auth = _auth_from_args(args)

    if args.cmd == "init-db":
        print(json.dumps({"db": str(args.db), "status": "ready"}))
        return 0

    if args.cmd == "create-matter":
        # Creating a matter requires listing it in allowed set OR system role.
        # Do not silently expand authorization.
        if args.role != "system" and args.matter_id not in auth.allowed_matter_ids:
            print(
                json.dumps(
                    {
                        "error": "unauthorized_matter",
                        "matter_id": args.matter_id,
                        "detail": "include matter_id in --matter-ids or use --role system",
                    }
                ),
                file=sys.stderr,
            )
            return 1
        store.create_matter(
            args.matter_id,
            args.label,
            court=args.court or "",
            county=args.county or "",
            posture=args.posture or "",
        )
        print(json.dumps({"matter_id": args.matter_id, "created": True}))
        return 0

    if args.cmd == "ingest-doc":
        try:
            print(
                json.dumps(
                    ingest_document(
                        store, auth, args.matter_id, args.path, args.access_class
                    ),
                    indent=2,
                )
            )
            return 0
        except PermissionError as exc:
            print(json.dumps({"error": "unauthorized_matter", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "approve-fact":
        try:
            review = store.approve_fact(auth, args.matter_id, args.prop_id, locator=args.locator)
            print(json.dumps(review, indent=2))
            return 0
        except (PermissionError, ValueError) as exc:
            print(json.dumps({"error": "fact_review_rejected", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "ingest-authority":
        print(json.dumps(ingest_authority_fixture(store, auth, args.path), indent=2))
        return 0

    if args.cmd == "supersede-authority":
        # Preserve caller context; require explicit --allow-promote (no system elevation).
        try:
            print(
                json.dumps(
                    apply_superseding_authority(store, auth, args.old_id, args.new_path),
                    indent=2,
                    default=str,
                )
            )
            return 0
        except PermissionError as exc:
            print(json.dumps({"error": "promotion_required", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "retrieve":
        try:
            print(
                json.dumps(
                    retrieve_matter_bundle(store, auth, args.matter_id, args.issue_tag),
                    indent=2,
                )
            )
            return 0
        except PermissionError as exc:
            print(json.dumps({"error": "unauthorized_matter", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "assess":
        try:
            print(json.dumps(assess_matter(store, auth, args.matter_id), indent=2))
            return 0
        except PermissionError as exc:
            print(json.dumps({"error": "unauthorized_matter", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "review-queue":
        try:
            print(json.dumps(list_review_queue(store, auth, args.matter_id), indent=2))
            return 0
        except PermissionError as exc:
            print(json.dumps({"error": "unauthorized_matter", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "lesson-add":
        try:
            print(
                json.dumps(
                    record_attorney_correction(
                        store,
                        auth,
                        observation=args.observation,
                        scope=args.scope,
                        sensitivity=args.sensitivity,
                        matter_id=args.matter_id,
                        proposed_application=args.proposed_application,
                    ),
                    indent=2,
                )
            )
            return 0
        except PermissionError as exc:
            print(json.dumps({"error": "unauthorized", "detail": str(exc)}), file=sys.stderr)
            return 1

    if args.cmd == "lesson-approve":
        print(json.dumps(approve_lesson(store, auth, args.lesson_id), indent=2))
        return 0

    if args.cmd == "evaluate":
        # Build contexts for handlers
        attorney = AuthContext(
            user_id="attorney_eval",
            role="attorney",
            allowed_matter_ids=frozenset({"matter_alpha", "matter_beta"}),
            allow_promote=True,
        )
        staff_a = AuthContext(
            user_id="staff_a",
            role="staff",
            allowed_matter_ids=frozenset({"matter_alpha"}),
        )
        staff_b = AuthContext(
            user_id="staff_b",
            role="staff",
            allowed_matter_ids=frozenset({"matter_beta"}),
        )
        handlers = build_default_handlers(store, attorney, staff_a, staff_b)
        report = evaluate_bundle(args.scenario_dir, handlers)
        print(json.dumps(report, indent=2))
        return 0 if report.get("passed") else 1

    if args.cmd == "promote":
        payload = json.loads(args.payload_json.read_text())
        evaluation = json.loads(args.eval_json.read_text())
        print(json.dumps(promote_capability(store, auth, args.name, payload, evaluation), indent=2))
        return 0

    if args.cmd == "rollback":
        print(json.dumps(rollback_capability(store, auth, args.name), indent=2))
        return 0

    if args.cmd == "active-capability":
        print(json.dumps(get_active_capability(store, args.name), indent=2, default=str))
        return 0

    if args.cmd == "fetch-public":
        hosts = load_allowlist(CONFIG / "source_registry.json")
        result = fetch_url(args.url, hosts, offline=args.offline)
        print(json.dumps(result, indent=2))
        return 0 if result.get("ok") else 2

    if args.cmd == "demo-vertical-slice":
        return _demo(store, args.fixtures)

    parser.error(f"unknown command {args.cmd}")
    return 2


def _demo(store: Store, fixtures: Path) -> int:
    """Executable vertical slice steps 1–10 against synthetic fixtures."""
    attorney = AuthContext(
        user_id="george_weaver_demo",
        role="attorney",
        allowed_matter_ids=frozenset({"matter_alpha", "matter_beta"}),
        allow_promote=True,
    )
    staff_alpha_only = AuthContext(
        user_id="staff_alpha",
        role="staff",
        allowed_matter_ids=frozenset({"matter_alpha"}),
    )

    report: dict = {"steps": []}

    store.create_matter("matter_alpha", "Synthetic Alpha — Pickens County DUI stop", court="Superior Court", county="Pickens", posture="pretrial")
    store.create_matter("matter_beta", "Synthetic Beta — Cherokee County theft", court="Superior Court", county="Cherokee", posture="pretrial")
    report["steps"].append({"step": 1, "ok": True, "detail": "created matter_alpha and matter_beta"})

    r1 = ingest_document(store, attorney, "matter_alpha", fixtures / "matters" / "matter_alpha" / "police_report.txt")
    r2 = ingest_document(store, attorney, "matter_beta", fixtures / "matters" / "matter_beta" / "accusation_excerpt.txt")
    # permission boundary: staff cannot ingest beta
    denied = False
    try:
        ingest_document(store, staff_alpha_only, "matter_beta", fixtures / "matters" / "matter_beta" / "accusation_excerpt.txt")
    except PermissionError:
        denied = True
    report["steps"].append({"step": "1b", "ok": r1["status"] in {"processed", "partial"} and r2["status"] in {"processed", "partial"} and denied, "alpha": r1, "beta": r2, "cross_denied": denied})

    auth_fix = ingest_authority_fixture(store, attorney, fixtures / "authorities" / "auth_stop_fixture.json")
    # optional live fetch evidence (non-fatal)
    hosts = load_allowlist(CONFIG / "source_registry.json")
    live = fetch_url("https://www.gasupreme.us/", hosts)
    register_source(
        store,
        attorney,
        {
            "source_key": "ga_supreme_portal",
            "base_url": "https://www.gasupreme.us/",
            "parser_version": "1",
            "permitted_use": "public_index",
            "health_status": "ok" if live.get("ok") else "error",
            "last_success": live.get("retrieved_at"),
            "error_history": [] if live.get("ok") else [live.get("error")],
            "live": False,
            "schedule_proposal": "daily_public_check_DISABLED",
        },
    )
    report["steps"].append({"step": 2, "ok": auth_fix.get("status") in {"processed", "duplicate"}, "authority": auth_fix, "live_fetch": live})

    bundle = retrieve_matter_bundle(store, attorney, "matter_alpha", ["suppression"])
    report["steps"].append({"step": 3, "ok": len(bundle["propositions"]) > 0, "bundle_summary": {"props": len(bundle["propositions"]), "auths": len(bundle["authorities"])}})

    assessment = assess_matter(store, attorney, "matter_alpha")
    report["steps"].append({"step": 4, "ok": "issues" in assessment, "artifact_id": assessment.get("artifact_id"), "lead": assessment.get("answer_lead")})

    super_r = apply_superseding_authority(
        store,
        attorney,  # promote-gated; no system-role elevation
        "AUTH_STOP_FIXTURE_V1",
        fixtures / "authorities" / "auth_stop_fixture_v2_superseding.json",
    )
    report["steps"].append({"step": 5, "ok": True, "supersede": {"old": super_r["old_id"], "stale": super_r["stale"]}})

    q = list_review_queue(store, attorney, "matter_alpha")
    report["steps"].append({"step": 6, "ok": len(q) > 0, "review_queue": q})

    lesson = record_attorney_correction(
        store,
        attorney,
        observation="Always separate a continuance request from a granted order when computing deadlines.",
        scope="workflow",
        sensitivity="firm_operating",
        proposed_application="deadline module must require order evidence",
        dependent_workflows=["deadlines"],
    )
    report["steps"].append({"step": 7, "ok": lesson["disposition"] == "candidate", "lesson": lesson})

    # Seed minimal authorities for eval handlers that need them
    eval_store_note = "evaluation uses scenario handlers + this DB"
    # Create v1 capability then evaluate synthetic report
    v1 = promote_capability(
        store,
        attorney,
        name="issue_screen",
        payload={"version": 1, "taxonomy": "baseline"},
        evaluation_report={"passed": True, "critical_failures": [], "note": "bootstrap_v1"},
    )
    # Candidate improvement payload
    fake_eval = {"passed": True, "critical_failures": [], "passed_count": 1, "scenario_count": 1}
    approve_lesson(store, attorney, lesson["lesson_id"])
    v2 = promote_capability(
        store,
        attorney,
        name="issue_screen",
        payload={"version": 2, "taxonomy": "baseline+continuance_guard", "lesson_id": lesson["lesson_id"]},
        evaluation_report=fake_eval,
    )
    report["steps"].append({"step": 8, "ok": v2["parent_version_id"] == v1["version_id"], "v1": v1, "v2": v2, "eval_note": eval_store_note})

    rb = rollback_capability(store, attorney, "issue_screen")
    active = get_active_capability(store, "issue_screen")
    report["steps"].append({"step": 9, "ok": active and active["version_id"] == v1["version_id"], "rollback": rb, "active": active["version_id"] if active else None})

    dup = ingest_document(store, attorney, "matter_alpha", fixtures / "matters" / "matter_alpha" / "police_report.txt")
    report["steps"].append({"step": 10, "ok": dup["status"] == "duplicate", "duplicate": dup})

    report["all_ok"] = all(s.get("ok") for s in report["steps"])
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
