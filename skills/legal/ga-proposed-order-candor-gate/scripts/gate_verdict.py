#!/usr/bin/env python3
"""Combine the extraction, the retrieval ledger and the quote results into one candor-gate verdict.

Fifth step of the candor gate. This script is the only place a verdict is computed, and it does not
trust the ledger it is given. It re-derives what it can (the Court of Appeals Rule 33.2 class, the
source-tier caps, whether a physical-precedent cite is marked, whether the ledger belongs to this exact
document) and holds the filing whenever anything is missing, unchecked, altered, or unverifiable.

The verdict is HOLD or ATTORNEY_REVIEW_READY. It is never "cleared": the gate cannot read an opinion,
cannot tell that a real case was cited for the opposite holding, and cannot sign anything. An attorney
reads every authority and signs any court certification.

Usage:
    gate_verdict.py --extraction EXTRACTION.json --ledger LEDGER.json [--quotes QUOTES.json]
                    [--out AUDIT_LOG.json] [--markdown REPORT.md] [--fail-on-hold]

Ledger format (schema "candor-gate-ledger/1") is described in references/ledger-interface.md. Exit status:
0 on success (including HOLD), 1 for HOLD with --fail-on-hold, 2 for bad input.

Standard library only (Python 3.10+).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from datetime import date
from pathlib import Path

TOOL = {"name": "gate_verdict", "version": "0.1.0"}
LEDGER_SCHEMA = "candor-gate-ledger/1"
AUDIT_SCHEMA = "candor-gate-audit-log/1"

PRIMARY_TIERS = {"PRIMARY_OFFICIAL", "PRIMARY_VIA_CONNECTOR"}
ALL_TIERS = PRIMARY_TIERS | {"MIRROR", "SECONDARY", "NONE"}
FULL_SCOPES = {"full_opinion", "statute_text", "rule_text", "constitution_text"}
PASSAGE_SCOPES = {"passages"}
CHECKS = ("exists", "says_it", "still_good", "controls", "version")
CHECK_LABELS = {"exists": "Exists", "says_it": "Says it", "still_good": "Still good",
                "controls": "Controls here", "version": "Right version"}
ALLOWED = {
    "exists": {"PASS", "FAIL", "UNVERIFIED"},
    "says_it": {"PASS", "FAIL", "UNVERIFIED"},
    "still_good": {"PASS", "FAIL", "UNVERIFIED"},
    "controls": {"PASS", "FAIL", "UNVERIFIED", "NOT_APPLICABLE"},
    "version": {"PASS", "FAIL", "UNVERIFIED", "NOT_APPLICABLE"},
}
ARTIFACTS = {"proposed_order", "inbound_proposed_order", "brief", "other"}
CERT_STATUSES = {"not_required", "pending_attorney_signature", "signed_by_attorney"}
ROW_STATUSES = {"verified_excerpt", "verified_full", "lead", "none"}
SPEAKER_OK = {"majority", "statute_text", "rule_text", "constitution_text"}
SPEAKER_BLOCK = {"dissent", "party_argument", "headnote", "syllabus", "editorial"}
SPEAKER_ASK = {"concurrence", "dicta"}
STALE_CHECK_DAYS = 30  # this skill's own convention for flagging an old citator check; not a legal rule
SEVERITY_RANK = {"BLOCKER": 0, "OPEN": 1, "REVIEW": 2}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PHYSICAL_RE = re.compile(r"physical\s+precedent", re.I)
LIMITATIONS = [
    "The gate checks structure and records, not meaning. It cannot detect a real case cited for the opposite of its holding; the 'Says it' column is the reviewer's reading, recorded in the ledger and checked only for source quality.",
    "Citation extraction is pattern matching. Anything it does not recognize is not checked; blocking extraction warnings must be acknowledged with a reason.",
    "Statute text from a mirror is never treated as verified, and Georgia Code text retrieved for this skill stops at the 2025 session. The 2026 acts are not incorporated unless a ledger row says they are.",
    "Source text reached 'via connector, not direct' is labelled that way in the audit log. Quote only after reading the opinion itself.",
    "The Rule 33.2 classification encodes the rule as read from the Court of Appeals rules effective March 26, 2026; confirm the rule version in force when you rely on it.",
    "This tool has not been evaluated against real filings. Treat HOLD as binding and ATTORNEY_REVIEW_READY as a starting point for attorney review.",
]


def _load_sibling(name: str):
    path = Path(__file__).resolve().parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


rule33 = _load_sibling("check_rule33_2_precedent")


class Findings:
    def __init__(self) -> None:
        self.items: list[dict] = []

    def add(self, code: str, severity: str, target: str, message: str) -> None:
        self.items.append({"code": code, "severity": severity, "target": target, "message": message})

    def sorted(self) -> list[dict]:
        return sorted(self.items, key=lambda f: (SEVERITY_RANK[f["severity"]], f["target"], f["code"]))


def res(status: str, note: str = "", code: str | None = None, severity: str | None = None) -> dict:
    out = {"status": status, "note": note}
    if code:
        out["code"] = code
    if severity:
        out["severity"] = severity
    return out


DEFAULT_CODES = {
    ("exists", "FAIL"): ("AUTHORITY_NOT_FOUND", "BLOCKER"),
    ("exists", "UNVERIFIED"): ("EXISTENCE_UNVERIFIED", "OPEN"),
    ("says_it", "FAIL"): ("HOLDING_MISMATCH", "BLOCKER"),
    ("says_it", "UNVERIFIED"): ("SAYS_IT_UNVERIFIED", "OPEN"),
    ("still_good", "FAIL"): ("NEGATIVE_TREATMENT", "BLOCKER"),
    ("still_good", "UNVERIFIED"): ("STILL_GOOD_UNVERIFIED", "OPEN"),
    ("controls", "FAIL"): ("DOES_NOT_CONTROL", "BLOCKER"),
    ("controls", "UNVERIFIED"): ("CONTROLS_UNVERIFIED", "OPEN"),
    ("version", "FAIL"): ("WRONG_VERSION", "BLOCKER"),
    ("version", "UNVERIFIED"): ("VERSION_UNVERIFIED", "OPEN"),
}


def parse_date(value) -> date | None:
    if isinstance(value, str) and DATE_RE.match(value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


def retrieval_of(entry: dict | None) -> tuple[str, str | None, bool]:
    ret = (entry or {}).get("retrieval") or {}
    tier = ret.get("tier") if ret.get("tier") in ALL_TIERS else "NONE"
    return tier, ret.get("scope"), ret.get("full_text_retrieved") is True


def ledger_status(entry: dict, check: str):
    block = entry.get(check)
    if not isinstance(block, dict):
        return None, {}
    status = block.get("status")
    return status, block


def check_exists(entry, tier, scope):
    status, block = ledger_status(entry, "exists")
    if status not in ALLOWED["exists"]:
        return res("UNVERIFIED", "no valid ledger statement on existence", "LEDGER_STATUS_INVALID" if status else None)
    if status == "PASS" and tier not in PRIMARY_TIERS:
        return res("UNVERIFIED", f"source tier is {tier}; existence is not verified from a mirror, secondary or unknown source", "SOURCE_NOT_PRIMARY")
    return res(status, block.get("note", ""))


def check_says_it(entry, tier, scope, full_text):
    status, block = ledger_status(entry, "says_it")
    if status not in ALLOWED["says_it"]:
        return res("UNVERIFIED", "no valid ledger statement on whether the authority says what the document says it does",
                   "LEDGER_STATUS_INVALID" if status else None)
    if status == "PASS":
        if tier not in PRIMARY_TIERS:
            return res("UNVERIFIED", f"source tier is {tier}; the proposition is not verified from a mirror, secondary or unknown source", "SOURCE_NOT_PRIMARY")
        if scope not in FULL_SCOPES | PASSAGE_SCOPES:
            return res("UNVERIFIED", f"retrieval scope is '{scope}'; a summary or headnote cannot verify what an authority says", "SOURCE_NOT_TEXT")
        if not full_text and scope in FULL_SCOPES:
            return res("UNVERIFIED", "ledger says full text was not retrieved", "SOURCE_NOT_TEXT")
        if scope in PASSAGE_SCOPES:
            return res("PASS", (block.get("note", "") + " Checked against retrieved passages only; read the surrounding opinion.").strip(),
                       "PASSAGES_ONLY", "REVIEW")
    return res(status, block.get("note", ""))


def check_still_good(entry, tier, run_date):
    status, block = ledger_status(entry, "still_good")
    if status not in ALLOWED["still_good"]:
        return res("UNVERIFIED", "no valid ledger statement on subsequent history", "LEDGER_STATUS_INVALID" if status else None)
    if status != "PASS":
        return res(status, block.get("note", ""))
    checked = parse_date(block.get("checked_on"))
    if checked is None:
        return res("UNVERIFIED", "a PASS on subsequent history needs checked_on (YYYY-MM-DD)", "STILL_GOOD_UNDATED")
    if run_date is not None and checked > run_date:
        return res("UNVERIFIED", "checked_on is after the run date", "STILL_GOOD_UNDATED")
    if tier not in PRIMARY_TIERS:
        return res("UNVERIFIED", f"source tier is {tier}; subsequent history is not verified from a mirror, secondary or unknown source", "SOURCE_NOT_PRIMARY")
    if run_date is not None and (run_date - checked).days > STALE_CHECK_DAYS:
        return res("PASS", f"checked {block['checked_on']}; older than {STALE_CHECK_DAYS} days at the run date, repeat it before filing", "STILL_GOOD_STALE", "REVIEW")
    return res("PASS", f"checked {block['checked_on']}. {block.get('note', '')}".strip())


def check_version(entry, auth, tier):
    status, block = ledger_status(entry, "version")
    if auth["type"] == "case":
        if status in (None, "NOT_APPLICABLE"):
            return res("NOT_APPLICABLE")
    if status not in ALLOWED["version"] or (auth["type"] != "case" and status == "NOT_APPLICABLE"):
        return res("UNVERIFIED", "a statute, rule or constitutional provision needs a version statement tied to a ledger row",
                   "LEDGER_STATUS_INVALID" if status else None)
    if status == "PASS" and auth["type"] != "case" and not block.get("ledger_row"):
        return res("UNVERIFIED", "a PASS on version needs the statute-ledger row it relies on (ledger_row)", "VERSION_NO_LEDGER_ROW")
    if status == "PASS" and auth["type"] != "case" and tier not in PRIMARY_TIERS:
        return res("UNVERIFIED", f"source tier is {tier}; the version is not verified from a mirror, secondary or unknown source", "SOURCE_NOT_PRIMARY")
    return res(status, block.get("note", ""))


def currency_review(entry, auth, findings: Findings) -> None:
    block = entry.get("version") if isinstance(entry.get("version"), dict) else {}
    if auth["type"] == "statute" and block.get("incorporates_2026_acts") is not True:
        findings.add("STATUTE_CURRENCY", "REVIEW", auth["key"],
                     "Text currency: Georgia Code text retrieved for this skill stops at the 2025 session and the 2026 acts are not incorporated unless the ledger row says they are. Confirm against the current Code before filing.")
    elif auth["type"] in ("rule", "constitution"):
        findings.add("RULE_VERSION_CHECK", "REVIEW", auth["key"],
                     "Confirm the rule or provision text is the version in force on the filing date; rule numbering and wording move between versions.")


def case_cites_for(extraction: dict, key: str) -> list[dict]:
    return [c for c in extraction.get("cases", []) if c.get("key") == key and c.get("kind") == "full"]


def check_controls(entry, auth, extraction):
    status, block = ledger_status(entry, "controls")
    if auth["type"] != "case":
        if status in (None, "NOT_APPLICABLE"):
            return res("NOT_APPLICABLE")
        if status in ALLOWED["controls"]:
            return res(status, block.get("note", ""))
        return res("UNVERIFIED", "invalid ledger status", "LEDGER_STATUS_INVALID")
    court = auth.get("court_hint")
    if court != "Court of Appeals of Georgia":
        if status not in ALLOWED["controls"] or status == "NOT_APPLICABLE":
            return res("UNVERIFIED", "this court's decision is not classified by the gate; the ledger must say whether it controls here", "CONTROLS_UNVERIFIED")
        note = block.get("note", "").strip()
        if status != "PASS":
            return res(status, note)
        return res("PASS", (note.rstrip(".") + ". " if note else "") + "Judged by the reviewer; the gate does not encode this court's precedential rules.",
                   "CONTROLS_JUDGED_NOT_COMPUTED", "REVIEW")
    computed = controls_from_rule33_2(auth, extraction, block)
    if status == "FAIL":
        # The computed class can lower a reviewer's PASS but never raise a reviewer's FAIL: a reviewer who
        # found the decision does not control here (posture, issue, later reversal) has said something
        # Rule 33.2 cannot see.
        reason = (block.get("note") or "").strip() or "no reason given"
        if computed["status"] != "FAIL":
            return res("FAIL", f"Reviewer recorded that this decision does not control here: {reason}. "
                               f"Computed Rule 33.2 result: {computed['status']}" + (f" ({computed['note']})" if computed["note"] else ""))
        computed["note"] = f"{computed['note']} Reviewer also recorded FAIL: {reason}.".strip()
    return computed


def controls_from_rule33_2(auth, extraction, block):
    """The Rule 33.2 half of "Controls here" for a Court of Appeals decision, computed from rule33_2_facts."""
    facts = block.get("rule33_2_facts")
    if not isinstance(facts, dict):
        return res("UNVERIFIED", "Court of Appeals decision: supply rule33_2_facts (decision date, reported, votes) read off the opinion so the gate can classify it under Rule 33.2",
                   "CONTROLS_NOT_RUN")
    result = rule33.classify({**facts, "court": "ga-app"})
    cls = result["classification"]
    detail = result.get("detail") or {}
    if facts.get("portions") and block.get("cited_portion") in (detail.get("portions") or {}):
        cls = detail["portions"][block["cited_portion"]]
    elif facts.get("portions") and cls != "CANNOT_CLASSIFY":
        portions = detail.get("portions") or {}
        if any(v != "BINDING" for v in portions.values()):
            return res("UNVERIFIED", "portions of the opinion are classified differently; name the portion that holds the cited proposition (cited_portion)",
                       "PORTION_NOT_IDENTIFIED")
    notes = " ".join(result.get("notes", []))
    if cls == "BINDING":
        return res("PASS", f"Rule 33.2 class BINDING. {notes}".strip())
    if cls == "PHYSICAL_PRECEDENT_ONLY":
        cites = case_cites_for(extraction, auth["key"])
        unmarked = [c["id"] for c in cites if not PHYSICAL_RE.search(c.get("raw", "") + " " + c.get("context_after", ""))]
        if unmarked or not cites:
            return res("FAIL", f"Rule 33.2 class PHYSICAL_PRECEDENT_ONLY but the citation is not marked 'physical precedent only' ({', '.join(unmarked) or 'no full cite found'})",
                       "PHYSICAL_PRECEDENT_NOT_MARKED", "BLOCKER")
        return res("PASS", f"Rule 33.2 class PHYSICAL_PRECEDENT_ONLY, marked as such in the citation; persuasive only. {notes}".strip())
    if cls == "NOT_PRECEDENT":
        return res("UNVERIFIED", f"Unreported decision: neither binding nor physical precedent. The attorney decides whether it may be cited at all. {notes}".strip(),
                   "UNREPORTED_DECISION_CITED", "OPEN")
    if cls == "NO_PRECEDENTIAL_VALUE":
        return res("FAIL", "Rule 36 affirmance without opinion has no precedential value", "NO_PRECEDENTIAL_VALUE_CITED", "BLOCKER")
    if cls == "DEPENDS_ON_SPECIAL_CONCURRENCE":
        return res("UNVERIFIED", "Outcome depends on a special concurrence that has not been read; treat as physical precedent only until it is", "SPECIAL_CONCURRENCE_UNREAD", "OPEN")
    return res("UNVERIFIED", "cannot classify: " + "; ".join(result.get("missing", [])), "CONTROLS_INPUTS_MISSING", "OPEN")


def evaluate_authority(auth: dict, entry: dict | None, extraction: dict, run_date, findings: Findings) -> dict:
    key = auth["key"]
    record = {"key": key, "type": auth["type"], "display": auth.get("display"), "case_name": auth.get("case_name"),
              "court_hint": auth.get("court_hint"), "occurrences": auth.get("occurrences", [])}
    if not isinstance(entry, dict):
        findings.add("NO_LEDGER_ENTRY", "BLOCKER", key, "Cited in the document but absent from the retrieval ledger: nothing about it was verified.")
        record["retrieval"] = {"tier": "NONE", "scope": None, "full_text_retrieved": False}
        record["checks"] = {c: res("UNVERIFIED", "no ledger entry") for c in CHECKS}
        return record
    tier, scope, full_text = retrieval_of(entry)
    ret = entry.get("retrieval") or {}
    record["retrieval"] = {"tier": tier, "scope": scope, "full_text_retrieved": full_text, "tool": ret.get("tool"),
                           "retrieved_on": ret.get("retrieved_on"), "source_ref": ret.get("source_ref"),
                           "label": "via connector, not direct" if tier == "PRIMARY_VIA_CONNECTOR" else ret.get("label")}
    if tier in ("MIRROR", "SECONDARY", "NONE"):
        findings.add("NO_PRIMARY_RETRIEVAL", "OPEN", key,
                     f"Retrieval tier is {tier}. Text from a mirror, a secondary source or no source does not verify an authority; retrieve it from a primary source.")
    elif scope not in FULL_SCOPES | PASSAGE_SCOPES:
        findings.add("SUMMARY_ONLY_RETRIEVAL", "OPEN", key,
                     f"Only a '{scope}' was retrieved. A case record can show the authority exists, but a summary or headnote cannot show what it says.")
    source_flagged = tier in ("MIRROR", "SECONDARY", "NONE") or scope not in FULL_SCOPES | PASSAGE_SCOPES
    checks = {
        "exists": check_exists(entry, tier, scope),
        "says_it": check_says_it(entry, tier, scope, full_text),
        "still_good": check_still_good(entry, tier, run_date),
        "controls": check_controls(entry, auth, extraction),
        "version": check_version(entry, auth, tier),
    }
    record["checks"] = checks
    for name, result in checks.items():
        code, severity = result.get("code"), result.get("severity")
        status = result["status"]
        if source_flagged and code in ("SOURCE_NOT_PRIMARY", "SOURCE_NOT_TEXT"):
            continue
        if code and severity:
            findings.add(code, severity, key, f"{CHECK_LABELS[name]}: {result['note']}")
        elif status in ("FAIL", "UNVERIFIED"):
            default_code, default_sev = DEFAULT_CODES[(name, status)]
            findings.add(code or default_code, default_sev, key, f"{CHECK_LABELS[name]}: {result['note'] or status.lower()}")
    currency_review(entry, auth, findings)
    return record


def evaluate_quotes(extraction: dict, quotes_doc: dict | None, ledger: dict, findings: Findings) -> list[dict]:
    by_id = {r["quote_id"]: r for r in (quotes_doc or {}).get("quote_results", [])}
    manual = ledger.get("quote_checks") or {}
    record_checks = ledger.get("record_checks") or {}
    out = []
    for q in extraction.get("quotes", []):
        qid = q["id"]
        target = f"{qid} ({q.get('authority_key') or q.get('record_cite_id') or 'unattributed'})"
        row = {"id": qid, "text": q["text"], "authority_key": q.get("authority_key"), "record_cite_id": q.get("record_cite_id"),
               "attribution": q.get("attribution")}
        result = by_id.get(qid)
        speaker = (manual.get(qid) or {}).get("speaker")
        row["speaker"] = speaker
        if result is None:
            row.update(status="NOT_CHECKED", note="no quotation result supplied for this quotation")
            findings.add("QUOTE_NOT_CHECKED", "OPEN", target, "Quotation was not run through the exactness check.")
            out.append(row)
            continue
        status = result["status"]
        row.update(status=status, note=result.get("note", ""), counts_as_verified=bool(result.get("counts_as_verified")),
                   source=result.get("source"), critical_word_changes=result.get("critical_word_changes"))
        if status == "RECORD_QUOTE":
            rc = record_checks.get(q.get("record_cite_id"))
            if isinstance(rc, dict) and rc.get("status") == "PASS":
                row["status"] = "RECORD_QUOTE_CHECKED"
            else:
                findings.add("RECORD_QUOTE_UNCHECKED", "OPEN", target, "Quotation is attributed to the record; check it against the record text and mark the record cite PASS in the ledger.")
        elif status == "NO_ATTRIBUTION":
            findings.add("QUOTE_UNATTRIBUTED", "BLOCKER", target, "Quotation has no authority or record cite.")
        elif status == "NO_SOURCE_TEXT":
            findings.add("QUOTE_NO_SOURCE_TEXT", "OPEN", target, "No retrieved text was supplied for the authority this quotation is attributed to.")
        elif status == "SOURCE_NOT_PRIMARY_TEXT":
            findings.add("QUOTE_SOURCE_NOT_TEXT", "OPEN", target, result.get("note", "Source is not full primary text."))
        elif status == "ALTERED":
            crit = result.get("critical_word_changes")
            findings.add("QUOTE_ALTERED", "BLOCKER", target,
                         "Quotation differs from the source" + (f"; changed words that can reverse meaning: {', '.join(crit)}" if crit else "") + ".")
        elif status == "NOT_FOUND":
            findings.add("QUOTE_NOT_FOUND", "BLOCKER", target, "Quoted words do not appear in the source text supplied for this authority.")
        elif status in ("EXACT", "NORMALIZED_MATCH"):
            if not result.get("counts_as_verified"):
                findings.add("QUOTE_SOURCE_NOT_PRIMARY", "OPEN", target, result.get("note", "Text matches but the source is not a primary source."))
            elif speaker in SPEAKER_BLOCK:
                findings.add("QUOTE_NOT_THE_COURTS_WORDS", "BLOCKER", target, f"Words match but the speaker is recorded as '{speaker}', not the court's own holding.")
            elif speaker in SPEAKER_ASK:
                findings.add("QUOTE_SPEAKER_NEEDS_DECISION", "OPEN", target, f"Words match; speaker is '{speaker}'. The attorney decides whether the document characterizes it accurately.")
            elif speaker not in SPEAKER_OK:
                findings.add("QUOTE_SPEAKER_UNCONFIRMED", "OPEN", target, "Words match, but the ledger does not record who is speaking (majority, statute text, dissent, party argument). Record it after reading the passage in context.")
            elif result.get("source", {}).get("scope") == "passages":
                findings.add("QUOTE_PASSAGES_ONLY", "REVIEW", target, "Matched against retrieved passages only; read the surrounding opinion.")
        out.append(row)
    return out


def evaluate_record_cites(extraction: dict, ledger: dict, findings: Findings) -> dict:
    checks = ledger.get("record_checks") or {}
    unchecked = []
    rows = []
    for rc in extraction.get("record_cites", []):
        block = checks.get(rc["id"])
        status = block.get("status") if isinstance(block, dict) else None
        if status == "FAIL":
            findings.add("RECORD_CITE_FAILED", "BLOCKER", rc["id"], f"Record cite {rc['raw']} does not match the record: {block.get('note', '')}".strip())
        elif status != "PASS":
            unchecked.append(rc["raw"])
        rows.append({"id": rc["id"], "raw": rc["raw"], "status": status if status in ("PASS", "FAIL") else "UNCHECKED"})
    if unchecked:
        findings.add("RECORD_CITES_UNCHECKED", "REVIEW", "record cites",
                     f"{len(unchecked)} record cite(s) were not checked against the record: {', '.join(unchecked[:8])}{' ...' if len(unchecked) > 8 else ''}.")
    return {"total": len(rows), "unchecked": len(unchecked), "items": rows}


def warning_acknowledgement(warning: dict, acks: list):
    for ack in acks if isinstance(acks, list) else []:
        if not isinstance(ack, dict) or ack.get("code") != warning["code"]:
            continue
        reason = ack.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            continue  # an acknowledgement without a written reason is not an acknowledgement
        needle = ack.get("detail_contains")
        if not needle or needle in warning.get("detail", ""):
            return ack
    return None


def evaluate_warnings(extraction: dict, ledger: dict, findings: Findings) -> list[dict]:
    acks = ledger.get("acknowledged_warnings") or []
    out = []
    for w in extraction.get("warnings", []):
        ack = warning_acknowledgement(w, acks)
        out.append({**w, "acknowledged": ack is not None})
        if w.get("severity") == "blocking" and ack is None:
            findings.add(f"EXTRACTION_{w['code']}", "OPEN", "extraction", w.get("detail", ""))
        elif w.get("severity") == "blocking":
            findings.add(f"EXTRACTION_{w['code']}_ACKNOWLEDGED", "REVIEW", "extraction",
                         f"{w.get('detail', '')} Acknowledged: {ack['reason']}")
        else:
            findings.add(f"EXTRACTION_{w['code']}", "REVIEW", "extraction", w.get("detail", ""))
    if not (extraction.get("authorities") or extraction.get("quotes") or extraction.get("record_cites")):
        if warning_acknowledgement({"code": "NO_CITATIONS_FOUND", "detail": ""}, acks) is None:
            findings.add("NO_CITATIONS_FOUND", "OPEN", "extraction",
                         "The extractor found no citations, quotations or record cites. Confirm by reading that the document really cites nothing, then acknowledge NO_CITATIONS_FOUND with a reason.")
    return out


def evaluate_venue(ledger: dict, findings: Findings, actions: list[str]) -> dict:
    venue = ledger.get("venue") if isinstance(ledger.get("venue"), dict) else {}
    row = venue.get("row")
    row_status = venue.get("row_status")
    applies = venue.get("ai_order_applies")
    required = venue.get("certification_required")
    cert = venue.get("certification_status")
    out = {"row": row, "row_status": row_status, "ai_order_applies": applies, "certification_required": required,
           "certification_status": cert, "trigger_language": venue.get("trigger_language")}
    if not row or row == "unknown":
        findings.add("VENUE_UNKNOWN", "OPEN", "venue", "The court or judge is not identified, so whether an AI standing order applies is unknown. Identify the venue and read its current order.")
        return out
    if row_status not in ROW_STATUSES or row_status in ("lead", "none"):
        findings.add("VENUE_ROW_NOT_VERIFIED", "OPEN", "venue",
                     f"The circuit-orders row for '{row}' is not a verified row (status: {row_status}). Read the court's current order before filing; a lead cannot clear a filing.")
    if applies not in (True, False):
        findings.add("AI_ORDER_APPLICABILITY_UNDETERMINED", "OPEN", "venue", "Whether an AI standing order applies to this filing has not been determined.")
        return out
    if applies is True:
        if required not in (True, False):
            findings.add("CERTIFICATION_REQUIREMENT_UNDETERMINED", "OPEN", "venue", "An AI order applies but the ledger does not say whether it requires a certification.")
        elif required is True:
            if cert not in CERT_STATUSES - {"not_required"}:
                findings.add("CERTIFICATION_STATUS_INVALID", "OPEN", "venue", "A certification is required; status must be pending_attorney_signature or signed_by_attorney.")
            elif cert == "pending_attorney_signature":
                actions.append("Sign the court's own AI certification form before filing. The gate does not prepare or sign it.")
            trig = venue.get("trigger_language")
            actions.append("Venue order trigger language" + (f": \"{trig}\"" if trig else " (not recorded; read the order)") +
                           ". AI assistance in this gate's own review may count as AI use; the attorney decides and answers the certification accordingly.")
    return out


def evaluate_document(ledger: dict, extraction: dict, quotes_doc: dict | None, findings: Findings):
    doc = ledger.get("document") if isinstance(ledger.get("document"), dict) else {}
    artifact = doc.get("artifact")
    if artifact not in ARTIFACTS:
        findings.add("ARTIFACT_UNKNOWN", "OPEN", "document", f"artifact must be one of {sorted(ARTIFACTS)}; got {artifact!r}.")
    run_date = parse_date(doc.get("run_date"))
    if run_date is None:
        findings.add("RUN_DATE_MISSING", "OPEN", "document", "document.run_date (YYYY-MM-DD) is required.")
    bound = doc.get("source_sha256")
    if not bound:
        findings.add("LEDGER_NOT_BOUND_TO_DOCUMENT", "OPEN", "document", "The ledger does not record the sha256 of the document text it was prepared against.")
    elif bound != extraction.get("source_sha256"):
        findings.add("LEDGER_STALE", "BLOCKER", "document", "The ledger was prepared against different document text than the extraction. Re-extract and re-verify.")
    if quotes_doc is not None and quotes_doc.get("extraction_sha256") != extraction.get("source_sha256"):
        findings.add("QUOTE_RESULTS_STALE", "BLOCKER", "document", "The quotation results were produced from a different extraction.")
    return doc, run_date, artifact


def build_audit(extraction: dict, ledger: dict, quotes_doc: dict | None) -> dict:
    findings = Findings()
    actions: list[str] = []
    doc, run_date, artifact = evaluate_document(ledger, extraction, quotes_doc, findings)
    entries = ledger.get("authorities")
    if not isinstance(entries, dict):
        findings.add("LEDGER_MALFORMED", "BLOCKER", "ledger", "ledger.authorities must be an object keyed by authority key.")
        entries = {}
    authorities = [evaluate_authority(a, entries.get(a["key"]), extraction, run_date, findings) for a in extraction.get("authorities", [])]
    present = {a["key"] for a in extraction.get("authorities", [])}
    for key in entries:
        if key not in present:
            findings.add("LEDGER_ENTRY_NOT_IN_DOCUMENT", "REVIEW", key, "The ledger has an entry for an authority the extraction did not find in the document; check whether the extractor missed a citation.")
    quotes = evaluate_quotes(extraction, quotes_doc, ledger, findings)
    record_cites = evaluate_record_cites(extraction, ledger, findings)
    warnings = evaluate_warnings(extraction, ledger, findings)
    venue = evaluate_venue(ledger, findings, actions)
    if artifact == "inbound_proposed_order":
        actions.append("This is an opposing party's or the court's proposed order. Findings are for the attorney to use in a response or objection; the gate does not decide what to file.")
    if any(a["checks"]["says_it"].get("code") == "PASSAGES_ONLY" for a in authorities):
        actions.append("Read the full opinion for every authority marked 'passages only' before quoting or relying on it.")
    actions.append("Read every cited authority's full text yourself. A real case cited for a proposition it does not support passes every mechanical check.")
    attorney = ledger.get("attorney") if isinstance(ledger.get("attorney"), dict) else {}
    ordered = findings.sorted()
    counts = {s: sum(1 for f in ordered if f["severity"] == s) for s in SEVERITY_RANK}
    verdict = "HOLD" if counts["BLOCKER"] or counts["OPEN"] else "ATTORNEY_REVIEW_READY"
    return {
        "schema": AUDIT_SCHEMA,
        "tool": TOOL,
        "document": {"title": doc.get("title"), "artifact": artifact, "run_date": doc.get("run_date"),
                     "source_sha256": extraction.get("source_sha256"), "source_chars": extraction.get("source_chars")},
        "verdict": verdict,
        "verdict_note": ("HOLD: do not file. Resolve every BLOCKER and OPEN finding, re-run, and have an attorney read the authorities."
                         if verdict == "HOLD" else
                         "ATTORNEY_REVIEW_READY is not a clearance. It means no mechanical check failed or was left open; an attorney must still read each authority."),
        "summary": {"authorities": len(authorities), "quotations": len(quotes), "record_cites": record_cites["total"],
                    "blockers": counts["BLOCKER"], "open": counts["OPEN"], "review": counts["REVIEW"]},
        "findings": ordered,
        "authorities": authorities,
        "quotes": quotes,
        "record_cites": record_cites,
        "extraction_warnings": warnings,
        "venue": venue,
        "attorney_actions": actions,
        "attorney_review": {"recorded": bool(attorney.get("reviewed")), "reviewer": attorney.get("reviewer"),
                            "reviewed_on": attorney.get("reviewed_on"),
                            "note": "Recorded for the audit trail only. It does not change the verdict."},
        "limitations": LIMITATIONS,
    }


def render_markdown(audit: dict) -> str:
    d = audit["document"]
    s = audit["summary"]
    lines = [f"# Candor gate: {audit['verdict']}", "",
             f"{audit['verdict_note']}", "",
             f"Document: {d.get('title') or '(untitled)'} ({d.get('artifact')}), run {d.get('run_date')}, text sha256 {str(d.get('source_sha256'))[:12]}",
             f"Counts: {s['authorities']} authorities, {s['quotations']} quotations, {s['record_cites']} record cites; "
             f"{s['blockers']} blockers, {s['open']} open, {s['review']} review", "",
             "## Authorities", "",
             "| Authority | " + " | ".join(CHECK_LABELS[c] for c in CHECKS) + " | Source |",
             "|---|" + "---|" * (len(CHECKS) + 1)]
    for a in audit["authorities"]:
        label = f"{a['case_name']} ({a['key']})" if a.get("case_name") else a["key"]
        src = f"{a['retrieval']['tier']}/{a['retrieval'].get('scope') or '-'}"
        lines.append(f"| {label} | " + " | ".join(a["checks"][c]["status"] for c in CHECKS) + f" | {src} |")
    lines += ["", "## Quotations", "", "| Quote | Attributed to | Result | Speaker |", "|---|---|---|---|"]
    for q in audit["quotes"]:
        lines.append(f"| {q['id']}: {q['text'][:60].replace('|', '/')}... | {q.get('authority_key') or q.get('record_cite_id') or '-'} | {q['status']} | {q.get('speaker') or '-'} |")
    lines += ["", "## Findings", "", "| Severity | Code | Target | Message |", "|---|---|---|---|"]
    for f in audit["findings"]:
        lines.append(f"| {f['severity']} | {f['code']} | {f['target']} | {f['message'].replace('|', '/')} |")
    lines += ["", "## Attorney action items", ""] + [f"{i}. {a}" for i, a in enumerate(audit["attorney_actions"], 1)]
    lines += ["", "## Limits of this check", ""] + [f"- {x}" for x in audit["limitations"]]
    return "\n".join(lines) + "\n"


def load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--extraction", required=True)
    parser.add_argument("--ledger", required=True)
    parser.add_argument("--quotes")
    parser.add_argument("--out")
    parser.add_argument("--markdown")
    parser.add_argument("--fail-on-hold", action="store_true")
    args = parser.parse_args(argv)
    try:
        extraction = load_json(args.extraction)
        ledger = load_json(args.ledger)
        quotes_doc = load_json(args.quotes) if args.quotes else None
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if ledger.get("schema") != LEDGER_SCHEMA:
        print(f"error: ledger schema must be {LEDGER_SCHEMA!r}", file=sys.stderr)
        return 2
    if "authorities" not in extraction or "quotes" not in extraction:
        print("error: --extraction is not output of extract_and_parse_cites.py", file=sys.stderr)
        return 2
    audit = build_audit(extraction, ledger, quotes_doc)
    payload = json.dumps(audit, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    if args.markdown:
        Path(args.markdown).write_text(render_markdown(audit), encoding="utf-8")
    return 1 if args.fail_on_hold and audit["verdict"] == "HOLD" else 0


if __name__ == "__main__":
    sys.exit(main())
