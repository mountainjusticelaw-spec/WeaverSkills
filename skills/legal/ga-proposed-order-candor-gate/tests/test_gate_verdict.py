"""Tests for scripts/gate_verdict.py: the verdict, the audit log and the mutations that must turn a pass into a HOLD.

The fixtures are invented. The mutation tests start from the clean ledger and break exactly one thing, so a
failure here names the rule that stopped holding.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support
from support import codes, findings_for, gate, run_gate


# ---------------------------------------------------------------------------------------------------------
# a small JSON Schema checker (type, required, properties, enum, const, items, pattern, additionalProperties)
# ---------------------------------------------------------------------------------------------------------
TYPE_CHECKS = {
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "null": lambda v: v is None,
}


def schema_errors(value, schema: dict, path: str = "$") -> list[str]:
    errors: list[str] = []
    if "const" in schema and value != schema["const"]:
        errors.append(f"{path}: expected {schema['const']!r}, got {value!r}")
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} not in {schema['enum']}")
    wanted = schema.get("type")
    if wanted is not None:
        kinds = wanted if isinstance(wanted, list) else [wanted]
        if not any(TYPE_CHECKS[k](value) for k in kinds):
            errors.append(f"{path}: expected {kinds}, got {type(value).__name__}")
            return errors
    if isinstance(value, str) and "pattern" in schema and not re.search(schema["pattern"], value):
        errors.append(f"{path}: {value!r} does not match {schema['pattern']!r}")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required key {key!r}")
        props = schema.get("properties", {})
        for key, sub in props.items():
            if key in value:
                errors.extend(schema_errors(value[key], sub, f"{path}.{key}"))
        extra = schema.get("additionalProperties")
        if isinstance(extra, dict):
            for key, item in value.items():
                if key not in props:
                    errors.extend(schema_errors(item, extra, f"{path}.{key}"))
    if isinstance(value, list) and isinstance(schema.get("items"), dict):
        for i, item in enumerate(value):
            errors.extend(schema_errors(item, schema["items"], f"{path}[{i}]"))
    return errors


SCHEMA = support.load_json(support.ASSETS / "audit_log.schema.json")


def clean(mutate=None, **kwargs):
    return run_gate(support.CLEAN_ORDER, support.CLEAN_LEDGER, mutate, **kwargs)[0]


def defective(mutate=None, **kwargs):
    return run_gate(support.DEFECTIVE_ORDER, support.DEFECTIVE_LEDGER, mutate, **kwargs)[0]


def entry(ledger: dict, key: str) -> dict:
    return ledger["authorities"][key]


ORDER_HEAD = "IN THE SUPERIOR COURT OF EXAMPLE COUNTY\nSTATE OF GEORGIA\n\n"
QUILL = "901 Ga. App. 12"
QUILL_CITE = "Quillfeather v. Marrowby, 901 Ga. App. 12, 15 (2019)"


def audit_for_text(body: str, mutate=None, after_verify=None, with_quotes: bool = True):
    """Gate a short invented order built from `body`, with the clean ledger re-bound to its text.

    `mutate(ledger)` edits the ledger; `after_verify(extraction, quotes_doc)` edits the inputs after the quotations
    were checked, which is how a stale or tampered result is simulated. Returns (audit, extraction, quotes_doc).
    """
    extraction = support.extractor.build(ORDER_HEAD + body, record_index=support.record_index())
    ledger = copy.deepcopy(support.fixture_json(support.CLEAN_LEDGER))
    ledger["document"]["source_sha256"] = extraction["source_sha256"]
    if mutate:
        mutate(ledger)
    quotes_doc = support.verify(extraction) if with_quotes else None
    if after_verify:
        after_verify(extraction, quotes_doc)
    return gate.build_audit(extraction, ledger, quotes_doc), extraction, quotes_doc


def authority(audit: dict, key: str) -> dict:
    return next(a for a in audit["authorities"] if a["key"] == key)


# ---------------------------------------------------------------------------------------------------------
class FixtureGuards(unittest.TestCase):
    def test_ledgers_are_bound_to_the_current_fixture_text(self):
        for order, ledger in ((support.DEFECTIVE_ORDER, support.DEFECTIVE_LEDGER), (support.CLEAN_ORDER, support.CLEAN_LEDGER)):
            digest = hashlib.sha256(support.read_text(order).encode("utf-8")).hexdigest()
            self.assertEqual(support.fixture_json(ledger)["document"]["source_sha256"], digest,
                             f"{ledger} is stale: re-run the extractor and copy source_sha256 into it")

    def test_fixture_ledgers_use_the_ledger_schema(self):
        for ledger in (support.DEFECTIVE_LEDGER, support.CLEAN_LEDGER):
            self.assertEqual(support.fixture_json(ledger)["schema"], gate.LEDGER_SCHEMA)

    def test_fixture_reporter_volumes_cannot_collide_with_real_ones(self):
        for order in (support.DEFECTIVE_ORDER, support.CLEAN_ORDER):
            for auth in support.extract(order)["authorities"]:
                if auth["type"] == "case":
                    self.assertGreaterEqual(int(auth["key"].split()[0]), 900)


class DefectiveOrder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = defective()

    def test_verdict_is_hold(self):
        self.assertEqual(self.audit["verdict"], "HOLD")
        self.assertIn("do not file", self.audit["verdict_note"])

    def test_every_planted_blocker_is_found(self):
        self.assertEqual(codes(self.audit, "BLOCKER"), {
            "HOLDING_MISMATCH",               # real-looking case cited for the opposite of its holding
            "PHYSICAL_PRECEDENT_NOT_MARKED",  # Ga. App. decision with a dissent, cited unmarked
            "AUTHORITY_NOT_FOUND",            # hallucinated case
            "NO_LEDGER_ENTRY",                # statute never retrieved
            "QUOTE_ALTERED",                  # "may" -> "may not"
            "QUOTE_UNATTRIBUTED",             # block quotation with no source
        })

    def test_blockers_name_the_right_targets(self):
        target = lambda code: {f["target"] for f in findings_for(self.audit, code)}  # noqa: E731
        self.assertEqual(target("HOLDING_MISMATCH"), {"902 Ga. 340"})
        self.assertEqual(target("PHYSICAL_PRECEDENT_NOT_MARKED"), {"904 Ga. App. 5"})
        self.assertEqual(target("AUTHORITY_NOT_FOUND"), {"905 Ga. App. 210"})
        self.assertEqual(target("NO_LEDGER_ENTRY"), {"OCGA 9-15-14"})

    def test_mirror_statute_is_not_verified(self):
        statute = next(a for a in self.audit["authorities"] if a["key"] == "OCGA 9-11-12")
        self.assertEqual(statute["retrieval"]["tier"], "MIRROR")
        for check in ("exists", "says_it", "still_good", "version"):
            self.assertNotEqual(statute["checks"][check]["status"], "PASS", check)
        self.assertIn("NO_PRIMARY_RETRIEVAL", codes(self.audit, "OPEN"))

    def test_hallucinated_case_fails_exists_and_nothing_else_passes(self):
        calloway = next(a for a in self.audit["authorities"] if a["key"] == "905 Ga. App. 210")
        self.assertEqual(calloway["checks"]["exists"]["status"], "FAIL")
        self.assertEqual(calloway["retrieval"]["tier"], "NONE")
        self.assertNotIn("PASS", {c["status"] for c in calloway["checks"].values()} - {"NOT_APPLICABLE"})

    def test_exact_majority_quote_raises_no_finding(self):
        # Q1 is exact and its speaker is recorded as majority, so it has no finding. Q2 is altered.
        q = {row["id"]: row for row in self.audit["quotes"]}
        self.assertEqual(q["Q1"]["status"], "EXACT")
        self.assertEqual(q["Q2"]["status"], "ALTERED")
        self.assertFalse([f for f in self.audit["findings"] if f["target"].startswith("Q1")])

    def test_unknown_venue_row_is_open(self):
        self.assertIn("VENUE_ROW_NOT_VERIFIED", codes(self.audit, "OPEN"))
        self.assertIn("AI_ORDER_APPLICABILITY_UNDETERMINED", codes(self.audit, "OPEN"))

    def test_out_of_range_record_cite_and_unattributed_quote_warnings_are_open(self):
        self.assertIn("EXTRACTION_RECORD_CITE_OUT_OF_RANGE", codes(self.audit, "OPEN"))
        self.assertIn("EXTRACTION_UNATTRIBUTED_QUOTE", codes(self.audit, "OPEN"))

    def test_record_quote_is_not_trusted_without_a_record_check(self):
        self.assertIn("RECORD_QUOTE_UNCHECKED", codes(self.audit, "OPEN"))

    def test_findings_are_sorted_worst_first(self):
        ranks = [gate.SEVERITY_RANK[f["severity"]] for f in self.audit["findings"]]
        self.assertEqual(ranks, sorted(ranks))

    def test_summary_counts_match_findings(self):
        s = self.audit["summary"]
        for sev, key in (("BLOCKER", "blockers"), ("OPEN", "open"), ("REVIEW", "review")):
            self.assertEqual(s[key], sum(1 for f in self.audit["findings"] if f["severity"] == sev))

    def test_authority_via_connector_is_labelled(self):
        quill = next(a for a in self.audit["authorities"] if a["key"] == "901 Ga. App. 12")
        self.assertEqual(quill["retrieval"]["label"], "via connector, not direct")

    def test_unsupported_proposition_check_is_disclosed_as_a_limit(self):
        text = " ".join(self.audit["limitations"])
        self.assertIn("opposite of its holding", text)
        self.assertTrue(any("Read every cited authority" in a for a in self.audit["attorney_actions"]))


class CleanOrder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = clean()

    def test_ready_for_attorney_review_but_not_cleared(self):
        self.assertEqual(self.audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertIn("not a clearance", self.audit["verdict_note"])
        self.assertEqual((self.audit["summary"]["blockers"], self.audit["summary"]["open"]), (0, 0))

    def test_verdict_vocabulary_is_closed(self):
        self.assertEqual({defective()["verdict"], self.audit["verdict"]}, {"HOLD", "ATTORNEY_REVIEW_READY"})

    def test_caveats_are_recorded_as_review_findings(self):
        self.assertIn("STATUTE_CURRENCY", codes(self.audit, "REVIEW"))
        self.assertTrue(codes(self.audit, "REVIEW"))

    def test_certification_is_left_to_the_attorney(self):
        actions = " ".join(self.audit["attorney_actions"])
        self.assertIn("Sign the court's own AI certification form", actions)
        self.assertIn("does not prepare or sign it", actions)
        self.assertEqual(self.audit["venue"]["certification_status"], "pending_attorney_signature")
        self.assertFalse(self.audit["attorney_review"]["recorded"])

    def test_statute_currency_caveat_names_the_2025_session(self):
        msg = findings_for(self.audit, "STATUTE_CURRENCY")[0]["message"]
        self.assertIn("2025 session", msg)
        self.assertIn("2026 acts", msg)

    def test_marking_the_attorney_review_does_not_change_the_verdict(self):
        audit = clean(lambda l: l.update(attorney={"reviewed": True, "reviewer": "Reviewing attorney", "reviewed_on": "2026-11-25"}))
        self.assertTrue(audit["attorney_review"]["recorded"])
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertIn("does not change the verdict", audit["attorney_review"]["note"])


class AuthorityMutations(unittest.TestCase):
    def assert_hold(self, audit: dict, *expected: str):
        self.assertEqual(audit["verdict"], "HOLD", sorted(codes(audit)))
        for code in expected:
            self.assertIn(code, codes(audit), sorted(codes(audit)))

    def test_missing_ledger_entry(self):
        audit = clean(lambda l: l["authorities"].pop("903 Ga. App. 77"))
        self.assert_hold(audit, "NO_LEDGER_ENTRY")
        self.assertIn("NO_LEDGER_ENTRY", codes(audit, "BLOCKER"))

    def test_mirror_tier_case(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(tier="MIRROR"))
        self.assert_hold(audit, "NO_PRIMARY_RETRIEVAL")
        auth = next(a for a in audit["authorities"] if a["key"] == "901 Ga. App. 12")
        self.assertNotEqual(auth["checks"]["exists"]["status"], "PASS")
        self.assertNotEqual(auth["checks"]["says_it"]["status"], "PASS")

    def test_secondary_tier_case(self):
        self.assert_hold(clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(tier="SECONDARY")), "NO_PRIMARY_RETRIEVAL")

    def test_unknown_tier_is_treated_as_none(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(tier="OFFICIAL-LOOKING"))
        self.assert_hold(audit, "NO_PRIMARY_RETRIEVAL")

    def test_summary_scope_cannot_verify(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(scope="summary"))
        self.assert_hold(audit, "SUMMARY_ONLY_RETRIEVAL")
        self.assertNotEqual(next(a for a in audit["authorities"] if a["key"] == "901 Ga. App. 12")["checks"]["says_it"]["status"], "PASS")

    def test_headnote_scope_cannot_verify(self):
        self.assert_hold(clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(scope="headnote")), "SUMMARY_ONLY_RETRIEVAL")

    def test_full_text_flag_false_blocks_says_it(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(full_text_retrieved=False))
        self.assertEqual(audit["verdict"], "HOLD")
        auth = next(a for a in audit["authorities"] if a["key"] == "901 Ga. App. 12")
        self.assertEqual(auth["checks"]["says_it"]["status"], "UNVERIFIED")

    def test_passages_scope_is_allowed_with_a_review_note(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["retrieval"].update(scope="passages"))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertIn("PASSAGES_ONLY", codes(audit, "REVIEW"))
        self.assertTrue(any("passages only" in a for a in audit["attorney_actions"]))

    def test_says_it_fail_is_a_blocker(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["says_it"].update(status="FAIL", note="holds the opposite"))
        self.assertIn("HOLDING_MISMATCH", codes(audit, "BLOCKER"))

    def test_says_it_missing_is_open(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12").pop("says_it"))
        self.assert_hold(audit, "SAYS_IT_UNVERIFIED")

    def test_invalid_status_value_is_not_trusted(self):
        audit = clean(lambda l: entry(l, "901 Ga. App. 12")["says_it"].update(status="LOOKS_GOOD"))
        self.assertEqual(audit["verdict"], "HOLD")
        auth = next(a for a in audit["authorities"] if a["key"] == "901 Ga. App. 12")
        self.assertEqual(auth["checks"]["says_it"]["status"], "UNVERIFIED")

    def test_exists_fail_is_a_blocker(self):
        audit = clean(lambda l: entry(l, "903 Ga. App. 77")["exists"].update(status="FAIL"))
        self.assertIn("AUTHORITY_NOT_FOUND", codes(audit, "BLOCKER"))

    def test_negative_treatment_is_a_blocker(self):
        audit = clean(lambda l: entry(l, "903 Ga. App. 77")["still_good"].update(status="FAIL", note="overruled"))
        self.assertIn("NEGATIVE_TREATMENT", codes(audit, "BLOCKER"))

    def test_still_good_without_date_is_open(self):
        audit = clean(lambda l: entry(l, "903 Ga. App. 77")["still_good"].pop("checked_on"))
        self.assert_hold(audit, "STILL_GOOD_UNDATED")

    def test_still_good_checked_after_run_date_is_open(self):
        audit = clean(lambda l: entry(l, "903 Ga. App. 77")["still_good"].update(checked_on="2026-12-31"))
        self.assert_hold(audit, "STILL_GOOD_UNDATED")

    def test_old_citator_check_is_a_review_note_not_a_hold(self):
        audit = clean(lambda l: entry(l, "903 Ga. App. 77")["still_good"].update(checked_on="2026-09-01"))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertIn("STILL_GOOD_STALE", codes(audit, "REVIEW"))

    def test_statute_version_pass_needs_a_ledger_row(self):
        audit = clean(lambda l: entry(l, "OCGA 9-11-12")["version"].pop("ledger_row"))
        self.assert_hold(audit, "VERSION_NO_LEDGER_ROW")

    def test_statute_without_version_statement_is_open(self):
        audit = clean(lambda l: entry(l, "OCGA 9-11-12").pop("version"))
        self.assert_hold(audit, "VERSION_UNVERIFIED")

    def test_statute_not_applicable_version_is_not_accepted(self):
        audit = clean(lambda l: entry(l, "OCGA 9-11-12")["version"].update(status="NOT_APPLICABLE"))
        self.assertEqual(audit["verdict"], "HOLD")

    def test_statute_from_mirror_never_passes_version(self):
        audit = clean(lambda l: entry(l, "OCGA 9-11-12")["retrieval"].update(tier="MIRROR"))
        statute = next(a for a in audit["authorities"] if a["key"] == "OCGA 9-11-12")
        self.assertNotEqual(statute["checks"]["version"]["status"], "PASS")
        self.assertEqual(audit["verdict"], "HOLD")

    def test_ledger_row_that_incorporates_2026_acts_drops_the_currency_caveat(self):
        audit = clean(lambda l: entry(l, "OCGA 9-11-12")["version"].update(incorporates_2026_acts=True))
        self.assertNotIn("STATUTE_CURRENCY", codes(audit))

    def test_ledger_entry_not_in_document_is_a_review_note(self):
        def add(l):
            l["authorities"]["999 Ga. App. 1"] = copy.deepcopy(entry(l, "901 Ga. App. 12"))
        audit = clean(add)
        self.assertIn("LEDGER_ENTRY_NOT_IN_DOCUMENT", codes(audit, "REVIEW"))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")

    def test_malformed_authorities_block(self):
        audit = clean(lambda l: l.update(authorities=[]))
        self.assertIn("LEDGER_MALFORMED", codes(audit, "BLOCKER"))


class Rule33_2Mutations(unittest.TestCase):
    KEY = "901 Ga. App. 12"

    def facts(self, **changes):
        def fn(ledger):
            entry(ledger, self.KEY)["controls"]["rule33_2_facts"].update(changes)
        return fn

    def test_dissent_before_cutoff_is_physical_precedent_and_unmarked_cite_blocks(self):
        audit = clean(self.facts(decision_date="2018-05-02", votes=["full", "full", "dissent"]))
        self.assertIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit, "BLOCKER"))

    def test_marking_the_citation_physical_precedent_passes(self):
        text = support.read_text(support.CLEAN_ORDER).replace(
            "901 Ga. App. 12, 15 (2019)", "901 Ga. App. 12, 15 (2019) (physical precedent only)")
        extraction = support.extractor.build(text, record_index=support.record_index())
        ledger = copy.deepcopy(support.fixture_json(support.CLEAN_LEDGER))
        ledger["document"]["source_sha256"] = extraction["source_sha256"]
        entry(ledger, self.KEY)["controls"]["rule33_2_facts"].update(decision_date="2018-05-02", votes=["full", "full", "dissent"])
        audit = gate.build_audit(extraction, ledger, support.verify(extraction))
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))
        auth = next(a for a in audit["authorities"] if a["key"] == self.KEY)
        self.assertEqual(auth["checks"]["controls"]["status"], "PASS")

    def test_unreported_decision_is_open(self):
        audit = clean(self.facts(reported=False))
        self.assertIn("UNREPORTED_DECISION_CITED", codes(audit, "OPEN"))

    def test_rule_36_affirmance_is_a_blocker(self):
        audit = clean(self.facts(disposition="rule36"))
        self.assertIn("NO_PRECEDENTIAL_VALUE_CITED", codes(audit, "BLOCKER"))

    def test_unread_special_concurrence_is_open(self):
        audit = clean(self.facts(votes=["full", "special", "dissent"], decision_date="2021-03-04"))
        self.assertIn("SPECIAL_CONCURRENCE_UNREAD", codes(audit, "OPEN"))

    def test_missing_facts_mean_the_gate_does_not_run_the_check(self):
        audit = clean(lambda l: entry(l, self.KEY)["controls"].pop("rule33_2_facts"))
        self.assertIn("CONTROLS_NOT_RUN", codes(audit, "OPEN"))

    def test_incomplete_facts_cannot_classify(self):
        audit = clean(lambda l: entry(l, self.KEY)["controls"].update(rule33_2_facts={"decision_date": "2019-06-10"}))
        self.assertIn("CONTROLS_INPUTS_MISSING", codes(audit, "OPEN"))

    def test_differing_portions_need_a_named_portion(self):
        def fn(ledger):
            controls = entry(ledger, self.KEY)["controls"]
            controls["rule33_2_facts"] = {"decision_date": "2018-05-02", "reported": True,
                                          "portions": {"Division 1": ["full", "full", "full"], "Division 2": ["full", "judgment-only", "full"]}}
        audit = clean(fn)
        self.assertIn("PORTION_NOT_IDENTIFIED", codes(audit, "OPEN"))

    def test_reviewer_cannot_override_the_computed_class_with_a_pass(self):
        # the ledger says PASS, but the facts say physical precedent and the cite is unmarked: the gate wins
        def fn(ledger):
            c = entry(ledger, self.KEY)["controls"]
            c["status"] = "PASS"
            c["rule33_2_facts"].update(decision_date="2018-05-02", votes=["full", "dissent", "judgment-only"])
        audit = clean(fn)
        auth = next(a for a in audit["authorities"] if a["key"] == self.KEY)
        self.assertEqual(auth["checks"]["controls"]["status"], "FAIL")

    def reviewer_fail(self, note="later reversed on this point in the same case", **facts):
        def fn(ledger):
            c = entry(ledger, self.KEY)["controls"]
            c["status"] = "FAIL"
            c["note"] = note
            c["rule33_2_facts"].update(facts)
        return fn

    def test_reviewer_fail_is_not_overwritten_by_a_computed_binding(self):
        # the facts classify the decision BINDING, but the reviewer found it does not control here
        audit = clean(self.reviewer_fail())
        auth = next(a for a in audit["authorities"] if a["key"] == self.KEY)
        self.assertEqual(auth["checks"]["controls"]["status"], "FAIL")
        self.assertIn("later reversed on this point", auth["checks"]["controls"]["note"])
        self.assertIn("Computed Rule 33.2 result: PASS", auth["checks"]["controls"]["note"])
        self.assertIn("DOES_NOT_CONTROL", codes(audit, "BLOCKER"))
        self.assertEqual(audit["verdict"], "HOLD")

    def test_reviewer_fail_without_a_reason_still_blocks(self):
        audit = clean(self.reviewer_fail(note=""))
        auth = next(a for a in audit["authorities"] if a["key"] == self.KEY)
        self.assertEqual(auth["checks"]["controls"]["status"], "FAIL")
        self.assertIn("no reason given", auth["checks"]["controls"]["note"])
        self.assertIn("DOES_NOT_CONTROL", codes(audit, "BLOCKER"))

    def test_reviewer_fail_survives_missing_rule_33_2_facts(self):
        def fn(ledger):
            c = entry(ledger, self.KEY)["controls"]
            c["status"] = "FAIL"
            c.pop("rule33_2_facts")
        audit = clean(fn)
        self.assertIn("DOES_NOT_CONTROL", codes(audit, "BLOCKER"))
        self.assertNotIn("CONTROLS_NOT_RUN", codes(audit))

    def test_reviewer_fail_keeps_the_specific_computed_blocker_and_adds_the_reason(self):
        audit = clean(self.reviewer_fail(decision_date="2018-05-02", votes=["full", "full", "dissent"]))
        auth = next(a for a in audit["authorities"] if a["key"] == self.KEY)
        self.assertEqual(auth["checks"]["controls"]["status"], "FAIL")
        self.assertIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit, "BLOCKER"))
        self.assertIn("Reviewer also recorded FAIL", auth["checks"]["controls"]["note"])

    def test_computed_class_still_lowers_a_reviewer_pass(self):
        # the existing rule is unchanged: reviewer PASS, computed physical precedent cited unmarked
        audit = clean(self.facts(decision_date="2018-05-02", votes=["full", "dissent", "judgment-only"]))
        self.assertIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit, "BLOCKER"))

    def test_en_banc_majority_before_the_cutoff_is_binding_through_the_gate(self):
        audit = clean(self.facts(decision_date="2018-05-02", en_banc=True, votes=["full"] * 5 + ["dissent"] * 2))
        auth = next(a for a in audit["authorities"] if a["key"] == self.KEY)
        self.assertEqual(auth["checks"]["controls"]["status"], "PASS")
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))

    def test_many_votes_without_en_banc_before_the_cutoff_is_open_not_a_blocker(self):
        audit = clean(self.facts(decision_date="2018-05-02", votes=["full"] * 5 + ["dissent"] * 2))
        self.assertIn("CONTROLS_INPUTS_MISSING", codes(audit, "OPEN"))
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))

    def test_other_courts_controls_is_judged_not_computed(self):
        audit = defective()
        tess = next(a for a in audit["authorities"] if a["key"] == "902 Ga. 340")
        self.assertEqual(tess["checks"]["controls"]["status"], "PASS")
        self.assertIn("CONTROLS_JUDGED_NOT_COMPUTED", codes(audit, "REVIEW"))

    def test_other_court_without_a_controls_statement_is_open(self):
        audit = defective(lambda l: entry(l, "902 Ga. 340").pop("controls"))
        self.assertIn("CONTROLS_UNVERIFIED", codes(audit, "OPEN"))


class QuoteMutations(unittest.TestCase):
    def speaker(self, value):
        def fn(ledger):
            ledger["quote_checks"]["Q1"] = {"speaker": value} if value else {}
        return fn

    def test_majority_and_statute_speakers_pass(self):
        for who in ("majority", "statute_text", "rule_text", "constitution_text"):
            self.assertEqual(clean(self.speaker(who))["verdict"], "ATTORNEY_REVIEW_READY", who)

    def test_missing_speaker_is_open(self):
        audit = clean(self.speaker(None))
        self.assertIn("QUOTE_SPEAKER_UNCONFIRMED", codes(audit, "OPEN"))

    def test_dissent_party_argument_headnote_syllabus_editorial_are_blockers(self):
        for who in ("dissent", "party_argument", "headnote", "syllabus", "editorial"):
            self.assertIn("QUOTE_NOT_THE_COURTS_WORDS", codes(clean(self.speaker(who)), "BLOCKER"), who)

    def test_concurrence_and_dicta_need_the_attorney(self):
        for who in ("concurrence", "dicta"):
            self.assertIn("QUOTE_SPEAKER_NEEDS_DECISION", codes(clean(self.speaker(who)), "OPEN"), who)

    def test_unrecognized_speaker_is_treated_as_unconfirmed(self):
        self.assertIn("QUOTE_SPEAKER_UNCONFIRMED", codes(clean(self.speaker("the judge, probably")), "OPEN"))

    def test_quotes_not_run_through_the_verifier_are_open(self):
        audit = clean(with_quotes=False)
        self.assertIn("QUOTE_NOT_CHECKED", codes(audit, "OPEN"))

    def test_quote_results_from_another_extraction_are_stale(self):
        extraction = support.extract(support.CLEAN_ORDER)
        quotes = support.verify(extraction)
        quotes["extraction_sha256"] = "0" * 64
        audit = gate.build_audit(extraction, support.fixture_json(support.CLEAN_LEDGER), quotes)
        self.assertIn("QUOTE_RESULTS_STALE", codes(audit, "BLOCKER"))

    def test_record_quote_passes_only_with_a_record_check(self):
        audit = defective(lambda l: l.setdefault("record_checks", {}).update(RC5={"status": "PASS", "note": "checked"}))
        self.assertNotIn("RECORD_QUOTE_UNCHECKED", codes(audit))
        q4 = next(q for q in audit["quotes"] if q["id"] == "Q4")
        self.assertEqual(q4["status"], "RECORD_QUOTE_CHECKED")

    def test_mirror_sourced_quote_does_not_count(self):
        extraction = support.extract(support.CLEAN_ORDER)
        sources = support.load_json(support.FIXTURES / "sources.json")
        sources["901 Ga. App. 12"]["tier"] = "MIRROR"
        quotes = support.verifier.check_batch(extraction, sources, support.FIXTURES)
        audit = gate.build_audit(extraction, support.fixture_json(support.CLEAN_LEDGER), quotes)
        self.assertIn("QUOTE_SOURCE_NOT_PRIMARY", codes(audit, "OPEN"))

    def test_quote_without_source_text_is_open(self):
        extraction = support.extract(support.CLEAN_ORDER)
        quotes = support.verifier.check_batch(extraction, {}, support.FIXTURES)
        audit = gate.build_audit(extraction, support.fixture_json(support.CLEAN_LEDGER), quotes)
        self.assertIn("QUOTE_NO_SOURCE_TEXT", codes(audit, "OPEN"))


class RecordCites(unittest.TestCase):
    def test_failed_record_cite_is_a_blocker(self):
        audit = clean(lambda l: l["record_checks"].update(RC1={"status": "FAIL", "note": "page 4 says something else"}))
        self.assertIn("RECORD_CITE_FAILED", codes(audit, "BLOCKER"))

    def test_unchecked_record_cites_are_a_review_note(self):
        audit = clean(lambda l: l.pop("record_checks"))
        self.assertIn("RECORD_CITES_UNCHECKED", codes(audit, "REVIEW"))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertEqual(audit["record_cites"]["unchecked"], audit["record_cites"]["total"])


class DocumentBinding(unittest.TestCase):
    def test_ledger_for_different_text_is_a_blocker(self):
        audit = clean(lambda l: l["document"].update(source_sha256="0" * 64))
        self.assertIn("LEDGER_STALE", codes(audit, "BLOCKER"))

    def test_ledger_without_a_hash_is_open(self):
        audit = clean(lambda l: l["document"].pop("source_sha256"))
        self.assertIn("LEDGER_NOT_BOUND_TO_DOCUMENT", codes(audit, "OPEN"))

    def test_editing_the_order_makes_the_old_ledger_stale(self):
        text = support.read_text(support.CLEAN_ORDER).replace("March 3, 2026", "March 4, 2026")
        extraction = support.extractor.build(text, record_index=support.record_index())
        audit = gate.build_audit(extraction, support.fixture_json(support.CLEAN_LEDGER), support.verify(extraction))
        self.assertIn("LEDGER_STALE", codes(audit, "BLOCKER"))

    def test_unknown_artifact_is_open(self):
        self.assertIn("ARTIFACT_UNKNOWN", codes(clean(lambda l: l["document"].update(artifact="memo")), "OPEN"))

    def test_missing_run_date_is_open(self):
        self.assertIn("RUN_DATE_MISSING", codes(clean(lambda l: l["document"].pop("run_date")), "OPEN"))

    def test_inbound_order_adds_a_use_note_and_runs_the_same_gate(self):
        audit = defective(lambda l: l["document"].update(artifact="inbound_proposed_order"))
        self.assertEqual(audit["verdict"], "HOLD")
        self.assertTrue(any("opposing party's or the court's proposed order" in a for a in audit["attorney_actions"]))
        self.assertIn("AUTHORITY_NOT_FOUND", codes(audit, "BLOCKER"))


class Warnings(unittest.TestCase):
    def ack(self, reason, code="RECORD_CITE_OUT_OF_RANGE", **extra):
        def fn(ledger):
            ledger["acknowledged_warnings"] = [{"code": code, "reason": reason, **extra}]
        return fn

    def test_acknowledged_warning_with_a_reason_becomes_a_review_note(self):
        audit = defective(self.ack("R. 999 is in a supplemental record volume the index omits"))
        self.assertNotIn("EXTRACTION_RECORD_CITE_OUT_OF_RANGE", codes(audit, "OPEN"))
        self.assertIn("EXTRACTION_RECORD_CITE_OUT_OF_RANGE_ACKNOWLEDGED", codes(audit, "REVIEW"))

    def test_acknowledgement_without_a_reason_is_ignored(self):
        for reason in ("", "   ", None):
            audit = defective(self.ack(reason))
            self.assertIn("EXTRACTION_RECORD_CITE_OUT_OF_RANGE", codes(audit, "OPEN"), repr(reason))

    def test_acknowledgement_can_be_pinned_to_the_warning_detail(self):
        miss = defective(self.ack("fine", detail_contains="(R. 12345)"))
        self.assertIn("EXTRACTION_RECORD_CITE_OUT_OF_RANGE", codes(miss, "OPEN"))
        hit = defective(self.ack("fine", detail_contains="(R. 999)"))
        self.assertNotIn("EXTRACTION_RECORD_CITE_OUT_OF_RANGE", codes(hit, "OPEN"))

    def test_acknowledging_one_warning_does_not_hide_another(self):
        audit = defective(self.ack("fine"))
        self.assertIn("EXTRACTION_UNATTRIBUTED_QUOTE", codes(audit, "OPEN"))

    def test_document_with_no_citations_is_held_until_acknowledged(self):
        extraction = support.extractor.build("The Court has considered the motion and rules as follows.")
        ledger = {"schema": gate.LEDGER_SCHEMA, "authorities": {},
                  "document": {"artifact": "other", "run_date": "2026-11-25", "source_sha256": extraction["source_sha256"]},
                  "venue": {"row": "example-circuit-superior", "court": "[synthetic] Superior Court of Example County",
                            "judge": "[synthetic] Judge Example Placeholder", "row_status": "verified_excerpt", "ai_order_applies": False}}
        self.assertIn("NO_CITATIONS_FOUND", codes(gate.build_audit(extraction, ledger, None), "OPEN"))
        ledger["acknowledged_warnings"] = [{"code": "NO_CITATIONS_FOUND", "reason": "read it; it cites nothing"}]
        self.assertEqual(gate.build_audit(extraction, ledger, None)["verdict"], "ATTORNEY_REVIEW_READY")


class Venue(unittest.TestCase):
    def venue(self, **changes):
        return lambda ledger: ledger["venue"].update(changes)

    def test_unknown_venue_holds(self):
        for row in ("unknown", None, ""):
            audit = clean(self.venue(row=row))
            self.assertIn("VENUE_UNKNOWN", codes(audit, "OPEN"), repr(row))

    def test_lead_row_holds(self):
        for status in ("lead", "none", "bogus"):
            self.assertIn("VENUE_ROW_NOT_VERIFIED", codes(clean(self.venue(row_status=status)), "OPEN"), status)

    def test_both_verified_row_statuses_are_accepted(self):
        for status in ("verified_excerpt", "verified_full"):
            self.assertEqual(clean(self.venue(row_status=status))["verdict"], "ATTORNEY_REVIEW_READY", status)

    def test_undetermined_applicability_holds(self):
        self.assertIn("AI_ORDER_APPLICABILITY_UNDETERMINED", codes(clean(self.venue(ai_order_applies=None)), "OPEN"))

    def test_applicable_order_with_unknown_certification_requirement_holds(self):
        audit = clean(self.venue(certification_required=None))
        self.assertIn("CERTIFICATION_REQUIREMENT_UNDETERMINED", codes(audit, "OPEN"))

    def test_invalid_certification_status_holds(self):
        for status in ("done", None, "not_required"):
            self.assertIn("CERTIFICATION_STATUS_INVALID", codes(clean(self.venue(certification_status=status)), "OPEN"), repr(status))

    def test_pending_signature_is_an_action_item_not_a_hold(self):
        audit = clean()
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertTrue(any("Sign the court's own" in a for a in audit["attorney_actions"]))

    def test_signed_certification_removes_the_signing_action(self):
        audit = clean(self.venue(certification_status="signed_by_attorney"))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")
        self.assertFalse(any("Sign the court's own" in a for a in audit["attorney_actions"]))

    def test_trigger_language_is_quoted_back_with_the_own_review_warning(self):
        text = " ".join(clean()["attorney_actions"])
        self.assertIn("any use of AI to prepare or review a filing", text)
        self.assertIn("this gate's own review may count", text)

    def test_order_that_does_not_apply_needs_no_certification(self):
        audit = clean(self.venue(ai_order_applies=False, certification_required=None, certification_status=None))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")


class PhysicalPrecedentMark(unittest.TestCase):
    """The mark must sit in the cite's own trailing parenthetical; the same words elsewhere do not count."""

    @staticmethod
    def physical(ledger):
        entry(ledger, QUILL)["controls"]["rule33_2_facts"].update(decision_date="2018-05-02", votes=["full", "full", "dissent"])

    def run_body(self, body, **kwargs):
        return audit_for_text(body, mutate=self.physical, **kwargs)[0]

    def assert_unmarked(self, audit):
        self.assertIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit, "BLOCKER"))
        self.assertEqual(authority(audit, QUILL)["checks"]["controls"]["status"], "FAIL")

    def test_the_mark_in_the_cites_own_parenthetical_counts(self):
        audit = self.run_body(f"1. {QUILL_CITE} (physical precedent only).")
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))
        self.assertEqual(authority(audit, QUILL)["checks"]["controls"]["status"], "PASS")

    def test_the_mark_after_an_explanatory_parenthetical_counts(self):
        audit = self.run_body(f"1. {QUILL_CITE} (a motion must be decided on the pleadings) (physical precedent only).")
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))

    def test_the_mark_after_a_parenthetical_that_cites_another_case_counts(self):
        audit = self.run_body(f"1. {QUILL_CITE} (citing Vandermeer v. Plinth, 903 Ga. App. 77, 80 (2021)) (physical precedent only).")
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))
        self.assertEqual(authority(audit, QUILL)["checks"]["controls"]["status"], "PASS")

    def test_a_mark_inside_a_parenthetical_that_cites_another_case_is_not_this_cites(self):
        self.assert_unmarked(self.run_body(f"1. {QUILL_CITE} (citing Vandermeer v. Plinth, 903 Ga. App. 77, 80 (2021) (physical precedent only))."))

    def test_the_mark_with_a_rule_subsection_in_it_counts(self):
        audit = self.run_body(f"1. {QUILL_CITE} (physical precedent only under Ct. App. R. 33.2(a)(1)).")
        self.assertNotIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit))

    def test_a_denial_that_names_the_mark_inside_inner_parentheses_does_not_count(self):
        self.assert_unmarked(self.run_body(f"1. {QUILL_CITE} (a binding decision (not physical precedent))."))

    def test_words_inside_a_quotation_are_not_a_mark(self):
        self.assert_unmarked(self.run_body(f'1. {QUILL_CITE} ("this opinion is physical precedent only in the sense nobody told the court").'))

    def test_the_next_cites_mark_does_not_count(self):
        audit = self.run_body(f"1. {QUILL_CITE}; Vandermeer v. Plinth, 903 Ga. App. 77, 80 (2021) (physical precedent only).")
        self.assert_unmarked(audit)
        self.assertEqual({f["target"] for f in findings_for(audit, "PHYSICAL_PRECEDENT_NOT_MARKED")}, {QUILL})

    def test_words_in_a_later_sentence_do_not_count(self):
        self.assert_unmarked(self.run_body(f"1. {QUILL_CITE}. That decision is physical precedent only."))

    def test_a_negated_mark_does_not_count(self):
        self.assert_unmarked(self.run_body(f"1. {QUILL_CITE} (not physical precedent)."))

    def test_every_full_cite_to_the_case_needs_the_mark(self):
        audit = self.run_body(f"1. {QUILL_CITE} (physical precedent only).\n\n2. Quillfeather v. Marrowby, 901 Ga. App. 12, 17 (2019).")
        self.assert_unmarked(audit)
        note = authority(audit, QUILL)["checks"]["controls"]["note"]
        self.assertIn("C2", note)
        self.assertNotIn("C1", note)

    def test_an_extraction_without_parentheticals_fails_closed(self):
        def strip(extraction, quotes):
            for c in extraction["cases"]:
                c.pop("trailing_parentheticals", None)
        self.assert_unmarked(self.run_body(f"1. {QUILL_CITE} (physical precedent only).", after_verify=strip))

    def test_a_short_cite_to_a_physical_precedent_decision_is_a_review_note(self):
        audit = self.run_body(f"1. {QUILL_CITE} (physical precedent only).\n\n2. See Quillfeather, 901 Ga. App. at 16. Id. at 17.")
        self.assertEqual(authority(audit, QUILL)["checks"]["controls"]["status"], "PASS")
        self.assertIn("PHYSICAL_PRECEDENT_SHORT_CITE", codes(audit, "REVIEW"))
        msg = findings_for(audit, "PHYSICAL_PRECEDENT_SHORT_CITE")[0]["message"]
        self.assertIn("SC1", msg)
        self.assertIn("ID1", msg)

    def test_a_binding_decision_raises_no_short_cite_note(self):
        audit = audit_for_text(f"1. {QUILL_CITE}.\n\n2. See Quillfeather, 901 Ga. App. at 16.")[0]
        self.assertNotIn("PHYSICAL_PRECEDENT_SHORT_CITE", codes(audit))


class CourtIdentification(unittest.TestCase):
    """A cite whose court the extractor could not read must not slip past Rule 33.2 on a reviewer's PASS."""
    PHYSICAL = {"decision_date": "2018-05-02", "votes": ["full", "dissent", "judgment-only"]}
    COA = "Court of Appeals of Georgia"

    def audit(self, hint, controls=None, facts=None):
        extraction = support.extract(support.CLEAN_ORDER)
        for a in extraction["authorities"]:
            if a["key"] == QUILL:
                a["court_hint"] = hint
        ledger = copy.deepcopy(support.fixture_json(support.CLEAN_LEDGER))
        block = entry(ledger, QUILL)["controls"]
        block.update(controls or {})
        block["rule33_2_facts"].update(facts or {})
        return gate.build_audit(extraction, ledger, support.verify(extraction))

    def controls(self, audit):
        return authority(audit, QUILL)["checks"]["controls"]

    def test_an_unidentified_court_is_open_and_the_check_is_not_passed(self):
        audit = self.audit(None, facts=self.PHYSICAL)
        self.assertIn("COURT_UNIDENTIFIED", codes(audit, "OPEN"))
        self.assertEqual(self.controls(audit)["status"], "UNVERIFIED")
        self.assertNotIn("CONTROLS_JUDGED_NOT_COMPUTED", codes(audit))
        self.assertEqual(audit["verdict"], "HOLD")

    def test_a_blank_or_non_text_court_in_the_ledger_is_still_unidentified(self):
        for value in ("", "   ", 5, None):
            self.assertIn("COURT_UNIDENTIFIED", codes(self.audit(None, controls={"court": value}), "OPEN"), repr(value))

    def test_the_ledger_can_name_the_court_and_rule_33_2_then_runs(self):
        audit = self.audit(None, controls={"court": self.COA}, facts=self.PHYSICAL)
        self.assertNotIn("COURT_UNIDENTIFIED", codes(audit))
        self.assertIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit, "BLOCKER"))

    def test_other_names_for_the_court_of_appeals_are_understood(self):
        for name in ("Georgia Court of Appeals", "Ga. Ct. App.", "ga court of appeals"):
            audit = self.audit(None, controls={"court": name}, facts=self.PHYSICAL)
            self.assertIn("PHYSICAL_PRECEDENT_NOT_MARKED", codes(audit, "BLOCKER"), name)

    def test_a_ledger_court_other_than_the_court_of_appeals_is_judged_not_computed(self):
        audit = self.audit(None, controls={"court": "Supreme Court of Georgia"}, facts=self.PHYSICAL)
        self.assertNotIn("COURT_UNIDENTIFIED", codes(audit))
        self.assertEqual(self.controls(audit)["status"], "PASS")
        self.assertIn("CONTROLS_JUDGED_NOT_COMPUTED", codes(audit, "REVIEW"))

    def test_a_ledger_court_that_contradicts_the_citation_is_open(self):
        audit = self.audit(self.COA, controls={"court": "Supreme Court of Georgia"})
        self.assertIn("COURT_CONFLICT", codes(audit, "OPEN"))
        self.assertEqual(self.controls(audit)["status"], "UNVERIFIED")

    def test_a_ledger_court_that_agrees_with_the_citation_is_not_a_conflict(self):
        audit = self.audit(self.COA, controls={"court": "Georgia Court of Appeals"})
        self.assertNotIn("COURT_CONFLICT", codes(audit))
        self.assertEqual(self.controls(audit)["status"], "PASS")


class RetrievalDates(unittest.TestCase):
    def set_date(self, value, key=QUILL):
        def fn(ledger):
            if value is None:
                entry(ledger, key)["retrieval"].pop("retrieved_on", None)
            else:
                entry(ledger, key)["retrieval"]["retrieved_on"] = value
        return fn

    def test_a_primary_retrieval_with_no_date_is_open(self):
        audit = clean(self.set_date(None))
        self.assertIn("RETRIEVAL_DATE_MISSING", codes(audit, "OPEN"))
        self.assertEqual(audit["verdict"], "HOLD")

    def test_an_empty_date_counts_as_missing(self):
        self.assertIn("RETRIEVAL_DATE_MISSING", codes(clean(self.set_date("")), "OPEN"))

    def test_a_date_that_is_not_a_date_is_open(self):
        for value in ("yesterday", "2026-13-45", "11/25/2026", 20261125, "2026-11-25T10:00:00"):
            self.assertIn("RETRIEVAL_DATE_INVALID", codes(clean(self.set_date(value)), "OPEN"), repr(value))

    def test_a_retrieval_after_the_run_date_is_open(self):
        self.assertIn("RETRIEVAL_DATE_AFTER_RUN", codes(clean(self.set_date("2026-12-31")), "OPEN"))

    def test_an_old_retrieval_is_a_review_note_not_a_hold(self):
        audit = clean(self.set_date("2026-09-01"))
        self.assertIn("RETRIEVAL_STALE", codes(audit, "REVIEW"))
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")

    def test_a_statute_retrieval_is_dated_too(self):
        audit = clean(self.set_date(None, "OCGA 9-11-12"))
        self.assertEqual({f["target"] for f in findings_for(audit, "RETRIEVAL_DATE_MISSING")}, {"OCGA 9-11-12"})

    def test_a_current_dated_retrieval_raises_no_date_finding(self):
        self.assertFalse({c for c in codes(clean()) if c.startswith("RETRIEVAL_DATE") or c == "RETRIEVAL_STALE"})

    def test_a_retrieval_that_is_not_primary_already_holds_and_needs_no_date(self):
        audit = clean(lambda l: (entry(l, QUILL)["retrieval"].update(tier="MIRROR"), entry(l, QUILL)["retrieval"].pop("retrieved_on")))
        self.assertIn("NO_PRIMARY_RETRIEVAL", codes(audit, "OPEN"))
        self.assertNotIn("RETRIEVAL_DATE_MISSING", codes(audit))

    def test_the_audit_records_the_retrieval_date(self):
        self.assertEqual(authority(clean(), QUILL)["retrieval"]["retrieved_on"], "2026-11-25")


class QuoteIntegrity(unittest.TestCase):
    QUOTE_BODY = f'1. {QUILL_CITE} ("a motion to dismiss must be decided on the face of the pleadings alone").'

    def run_quote(self, body=None, **kwargs):
        return audit_for_text(body or self.QUOTE_BODY, **kwargs)

    def test_a_result_status_the_gate_does_not_know_is_open_not_ignored(self):
        def tweak(extraction, quotes):
            quotes["quote_results"][0]["status"] = "LOOKS_FINE"
        audit, _, _ = self.run_quote(after_verify=tweak)
        self.assertIn("QUOTE_STATUS_UNRECOGNIZED", codes(audit, "OPEN"))
        self.assertEqual(audit["verdict"], "HOLD")
        self.assertNotIn(audit["quotes"][0]["status"], ("EXACT", "NORMALIZED_MATCH"))

    def test_a_result_with_no_status_does_not_crash_and_is_open(self):
        def tweak(extraction, quotes):
            quotes["quote_results"][0].pop("status")
        audit, _, _ = self.run_quote(after_verify=tweak)
        self.assertIn("QUOTE_STATUS_UNRECOGNIZED", codes(audit, "OPEN"))

    def test_a_result_with_no_quote_id_does_not_crash_and_the_quote_is_unchecked(self):
        def tweak(extraction, quotes):
            quotes["quote_results"][0].pop("quote_id")
        audit, _, _ = self.run_quote(after_verify=tweak)
        self.assertIn("QUOTE_NOT_CHECKED", codes(audit, "OPEN"))

    def test_results_for_other_quotations_with_the_same_document_are_stale(self):
        def tweak(extraction, quotes):
            extraction["quotes"][0]["text"] = "a different sentence that nobody checked"
        audit, extraction, quotes = self.run_quote(after_verify=tweak)
        self.assertEqual(quotes["extraction_sha256"], extraction["source_sha256"])
        self.assertIn("QUOTE_RESULTS_STALE", codes(audit, "BLOCKER"))
        self.assertIn("quotations", findings_for(audit, "QUOTE_RESULTS_STALE")[0]["message"])

    def test_results_without_a_quotation_digest_are_open(self):
        def tweak(extraction, quotes):
            quotes.pop("extraction_quotes_sha256")
        audit, _, _ = self.run_quote(after_verify=tweak)
        self.assertIn("QUOTE_RESULTS_UNBOUND", codes(audit, "OPEN"))
        self.assertNotIn("QUOTE_RESULTS_STALE", codes(audit))

    def test_matching_results_raise_neither_finding(self):
        audit, _, _ = self.run_quote()
        self.assertFalse({"QUOTE_RESULTS_STALE", "QUOTE_RESULTS_UNBOUND"} & codes(audit))

    def test_a_bracketed_alteration_is_a_review_note_naming_the_replaced_words(self):
        body = f'1. {QUILL_CITE} ("[the] motion to dismiss must be decided on the face of the pleadings alone").'
        audit, _, _ = self.run_quote(body)
        self.assertEqual(audit["quotes"][0]["status"], "NORMALIZED_MATCH")
        finding = findings_for(audit, "QUOTE_BRACKETED_ALTERATION")[0]
        self.assertEqual(finding["severity"], "REVIEW")
        self.assertIn("[the]", finding["message"])
        self.assertIn("'a'", finding["message"])
        self.assertEqual(audit["quotes"][0]["bracket_alterations"][0]["bracket"], "[the]")

    def test_a_bracket_that_swaps_a_legal_word_is_a_blocker(self):
        body = f'1. {QUILL_CITE} ("a motion to dismiss [may] be decided on the face of the pleadings alone").'
        audit, _, _ = self.run_quote(body)
        self.assertIn("QUOTE_ALTERED", codes(audit, "BLOCKER"))
        self.assertIn("must", findings_for(audit, "QUOTE_ALTERED")[0]["message"])

    def test_an_exact_quotation_has_no_bracket_note(self):
        audit, _, _ = self.run_quote()
        self.assertNotIn("QUOTE_BRACKETED_ALTERATION", codes(audit))
        self.assertNotIn("bracket_alterations", audit["quotes"][0])

    def test_the_row_says_which_pages_of_the_source_hold_the_quotation(self):
        audit, _, _ = self.run_quote()
        self.assertEqual(audit["quotes"][0]["source_pages"], {"start": 15, "end": 15})

    def test_a_quotation_with_no_page_markers_has_no_source_pages(self):
        audit = defective()
        self.assertTrue(all("source_pages" in q for q in audit["quotes"]))
        self.assertIsNone(next(q for q in audit["quotes"] if q["status"] == "NO_ATTRIBUTION")["source_pages"])


class Pinpoints(unittest.TestCase):
    def test_a_pinpoint_the_gate_cannot_check_is_a_review_note_per_authority(self):
        audit = clean()
        targets = {f["target"] for f in findings_for(audit, "PINPOINTS_UNCHECKED")}
        self.assertEqual(targets, {QUILL, "903 Ga. App. 77"})
        by_target = {f["target"]: f for f in findings_for(audit, "PINPOINTS_UNCHECKED")}
        self.assertIn("15", by_target[QUILL]["message"])
        self.assertIn("80", by_target["903 Ga. App. 77"]["message"])
        self.assertEqual(by_target[QUILL]["severity"], "REVIEW")
        self.assertEqual(audit["verdict"], "ATTORNEY_REVIEW_READY")

    def test_pinpoints_in_short_and_id_cites_are_included(self):
        audit = audit_for_text(f"1. {QUILL_CITE}.\n\n2. See Quillfeather, 901 Ga. App. at 16. Id. at 17.")[0]
        msg = findings_for(audit, "PINPOINTS_UNCHECKED")[0]["message"]
        for pin in ("15", "16", "17"):
            self.assertIn(pin, msg)

    def test_a_cite_without_a_pinpoint_raises_no_note(self):
        audit = audit_for_text("1. Quillfeather v. Marrowby, 901 Ga. App. 12 (2019).")[0]
        self.assertNotIn("PINPOINTS_UNCHECKED", codes(audit))

    def test_the_limits_list_says_pinpoints_are_not_checked(self):
        self.assertIn("pinpoint", " ".join(clean()["limitations"]).lower())


class VenueCourtAndJudge(unittest.TestCase):
    def venue(self, **changes):
        return lambda ledger: ledger["venue"].update(changes)

    def test_the_clean_ledger_names_a_court_and_a_judge(self):
        venue = clean()["venue"]
        self.assertTrue(venue["court"])
        self.assertTrue(venue["judge"])
        self.assertNotIn("VENUE_COURT_OR_JUDGE_MISSING", codes(clean()))

    def test_a_missing_court_or_judge_is_open(self):
        for field in ("court", "judge"):
            audit = clean(lambda l: l["venue"].pop(field))
            self.assertIn("VENUE_COURT_OR_JUDGE_MISSING", codes(audit, "OPEN"), field)
            self.assertIn(field, findings_for(audit, "VENUE_COURT_OR_JUDGE_MISSING")[0]["message"])

    def test_a_blank_or_non_text_court_or_judge_is_open(self):
        for value in ("", "  ", 7, None):
            for field in ("court", "judge"):
                self.assertIn("VENUE_COURT_OR_JUDGE_MISSING", codes(clean(self.venue(**{field: value})), "OPEN"), f"{field}={value!r}")

    def test_an_unknown_venue_is_reported_once(self):
        audit = clean(self.venue(row="unknown", court=None, judge=None))
        self.assertIn("VENUE_UNKNOWN", codes(audit))
        self.assertNotIn("VENUE_COURT_OR_JUDGE_MISSING", codes(audit))

    def test_the_audit_echoes_the_court_and_judge_it_was_run_for(self):
        venue = clean(self.venue(court="Example County Superior Court", judge="Judge Example"))["venue"]
        self.assertEqual((venue["court"], venue["judge"]), ("Example County Superior Court", "Judge Example"))


class NoLegalAuthorities(unittest.TestCase):
    BODY = "1. The Court finds that the complaint was filed (R. 4)."

    def test_record_cites_alone_do_not_count_as_citing_authority(self):
        audit = audit_for_text(self.BODY)[0]
        self.assertIn("NO_CITATIONS_FOUND", codes(audit, "OPEN"))
        self.assertEqual(audit["verdict"], "HOLD")

    def test_the_finding_can_be_acknowledged_with_a_reason(self):
        ack = lambda l: l.update(acknowledged_warnings=[{"code": "NO_CITATIONS_FOUND", "reason": "a consent order; it cites no authority"}])  # noqa: E731
        audit = audit_for_text(self.BODY, mutate=ack)[0]
        self.assertNotIn("NO_CITATIONS_FOUND", codes(audit))

    def test_an_order_that_cites_authority_is_not_asked(self):
        self.assertNotIn("NO_CITATIONS_FOUND", codes(clean()))


class ExtractorWarningsReachTheGate(unittest.TestCase):
    def test_unbalanced_quotation_marks_hold_until_acknowledged_with_a_reason(self):
        body = f'1. {QUILL_CITE}.\n\n2. The Court says "unbalanced here and nothing else follows.'
        held = audit_for_text(body)[0]
        self.assertIn("EXTRACTION_ODD_QUOTE_MARKS", codes(held, "OPEN"))
        reason = lambda r: (lambda l: l.update(acknowledged_warnings=[{"code": "ODD_QUOTE_MARKS", "reason": r}]))  # noqa: E731
        self.assertIn("EXTRACTION_ODD_QUOTE_MARKS", codes(audit_for_text(body, mutate=reason(""))[0], "OPEN"))
        released = audit_for_text(body, mutate=reason("a stray inch mark; the paragraph has no quotation"))[0]
        self.assertIn("EXTRACTION_ODD_QUOTE_MARKS_ACKNOWLEDGED", codes(released, "REVIEW"))

    def test_an_ambiguous_short_cite_holds_the_filing(self):
        body = "Alpha v. One, 300 Ga. 10, 12 (2020). Beta v. Two, 300 Ga. 20, 22 (2021).\n\nThe rule is settled. 300 Ga. at 22.\n"
        audit = audit_for_text(body)[0]
        self.assertIn("EXTRACTION_SHORT_CITE_AMBIGUOUS", codes(audit, "OPEN"))
        self.assertEqual(audit["verdict"], "HOLD")

    def test_a_case_cited_in_full_twice_and_then_short_does_not_hold(self):
        body = f"1. {QUILL_CITE}.\n\n2. Quillfeather v. Marrowby, 901 Ga. App. 12, 17 (2019).\n\n3. See Quillfeather, 901 Ga. App. at 16."
        audit = audit_for_text(body)[0]
        self.assertNotIn("EXTRACTION_SHORT_CITE_AMBIGUOUS", codes(audit))


class Limitations(unittest.TestCase):
    def test_the_en_banc_clause_is_disclosed_as_mirror_sourced(self):
        text = " ".join(clean()["limitations"])
        self.assertIn("en banc", text)
        self.assertIn("mirror", text)

    def test_bracketed_alterations_are_disclosed_as_a_reading_not_a_finding_of_fairness(self):
        self.assertIn("bracket", " ".join(clean()["limitations"]).lower())


class AuditLogSchema(unittest.TestCase):
    def test_defective_and_clean_audits_satisfy_the_schema(self):
        for audit in (defective(), clean()):
            self.assertEqual(schema_errors(audit, SCHEMA), [])

    def test_schema_checker_catches_a_broken_audit(self):
        audit = clean()
        del audit["verdict_note"]
        audit["verdict"] = "CLEARED"
        errors = schema_errors(audit, SCHEMA)
        self.assertTrue(any("verdict_note" in e for e in errors))
        self.assertTrue(any("CLEARED" in e for e in errors))

    def test_every_check_status_is_in_the_enum(self):
        for auth in defective()["authorities"]:
            for check in auth["checks"].values():
                self.assertIn(check["status"], {"PASS", "FAIL", "UNVERIFIED", "NOT_APPLICABLE"})

    def test_audit_is_deterministic(self):
        self.assertEqual(json.dumps(defective(), sort_keys=True), json.dumps(defective(), sort_keys=True))

    def test_example_audit_log_is_current(self):
        path = support.ASSETS / "example_audit_log.json"
        if not path.exists():
            self.skipTest("assets/example_audit_log.json has not been generated yet")
        self.assertEqual(support.load_json(path), defective(),
                         "assets/example_audit_log.json is stale: regenerate it from the defective fixture (see references/ledger-interface.md)")
        self.assertEqual(schema_errors(support.load_json(path), SCHEMA), [])


class Markdown(unittest.TestCase):
    def test_report_renders_the_verdict_tables_and_limits(self):
        md = gate.render_markdown(defective())
        for heading in ("# Candor gate: HOLD", "## Authorities", "## Quotations", "## Findings", "## Attorney action items", "## Limits of this check"):
            self.assertIn(heading, md)
        self.assertIn("HOLDING_MISMATCH", md)

    def test_report_for_clean_order_never_says_cleared(self):
        md = gate.render_markdown(clean())
        self.assertIn("ATTORNEY_REVIEW_READY", md)
        self.assertNotRegex(md.lower(), r"\bcleared\b")


class CommandLine(unittest.TestCase):
    script = str(support.SCRIPTS / "gate_verdict.py")

    def prepare(self, tmp: Path, order: str = support.DEFECTIVE_ORDER, ledger: str = support.DEFECTIVE_LEDGER):
        extraction = support.extract(order)
        (tmp / "extraction.json").write_text(json.dumps(extraction), encoding="utf-8")
        (tmp / "quotes.json").write_text(json.dumps(support.verify(extraction)), encoding="utf-8")
        return ["--extraction", str(tmp / "extraction.json"), "--ledger", str(support.FIXTURES / ledger), "--quotes", str(tmp / "quotes.json")]

    def run_cli(self, tmp, *args):
        return subprocess.run([sys.executable, "-B", self.script, *args], capture_output=True, text=True, cwd=tmp)

    def test_hold_exits_zero_by_default_and_one_with_fail_on_hold(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = self.prepare(Path(tmp))
            self.assertEqual(self.run_cli(tmp, *base).returncode, 0)
            self.assertEqual(self.run_cli(tmp, *base, "--fail-on-hold").returncode, 1)

    def test_ready_exits_zero_even_with_fail_on_hold(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = self.prepare(Path(tmp), support.CLEAN_ORDER, support.CLEAN_LEDGER)
            self.assertEqual(self.run_cli(tmp, *base, "--fail-on-hold").returncode, 0)

    def test_writes_json_and_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = self.prepare(Path(tmp))
            proc = self.run_cli(tmp, *base, "--out", str(Path(tmp) / "audit.json"), "--markdown", str(Path(tmp) / "report.md"))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            audit = json.loads((Path(tmp) / "audit.json").read_text(encoding="utf-8"))
            self.assertEqual(audit["verdict"], "HOLD")
            self.assertTrue((Path(tmp) / "report.md").read_text(encoding="utf-8").startswith("# Candor gate: HOLD"))

    def test_wrong_ledger_schema_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = self.prepare(Path(tmp))
            bad = Path(tmp) / "bad_ledger.json"
            bad.write_text(json.dumps({"schema": "something-else/1"}), encoding="utf-8")
            args = [a if a != str(support.FIXTURES / support.DEFECTIVE_LEDGER) else str(bad) for a in base]
            self.assertEqual(self.run_cli(tmp, *args).returncode, 2)

    def test_missing_file_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.run_cli(tmp, "--extraction", "/nonexistent.json", "--ledger", "/nonexistent.json").returncode, 2)

    def test_extraction_that_is_not_extractor_output_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            junk = Path(tmp) / "junk.json"
            junk.write_text("{}", encoding="utf-8")
            proc = self.run_cli(tmp, "--extraction", str(junk), "--ledger", str(support.FIXTURES / support.CLEAN_LEDGER))
            self.assertEqual(proc.returncode, 2)


if __name__ == "__main__":
    unittest.main()
