"""Tests for scripts/check_rule33_2_precedent.py. Votes and dates are invented."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support
from support import rule33


def classify(**facts) -> dict:
    facts.setdefault("court", "ga-app")
    facts.setdefault("reported", True)
    return rule33.classify(facts)


def cls(**facts) -> str:
    return classify(**facts)["classification"]


class AfterCutoff(unittest.TestCase):
    """On or after 2020-08-01: binding where a majority fully concur."""

    def test_unanimous_is_binding(self):
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "full", "full"]), "BINDING")

    def test_two_of_three_with_dissent_is_binding(self):
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "full", "dissent"]), "BINDING")

    def test_two_of_three_with_judgment_only_is_binding(self):
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "full", "judgment-only"]), "BINDING")

    def test_one_full_two_others_is_physical_precedent_only(self):
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "judgment-only", "dissent"]), "PHYSICAL_PRECEDENT_ONLY")

    def test_en_banc_majority_of_seven(self):
        votes = ["full"] * 4 + ["dissent"] * 3
        self.assertEqual(cls(decision_date="2023-01-10", votes=votes), "BINDING")

    def test_en_banc_without_majority(self):
        votes = ["full"] * 3 + ["judgment-only"] * 2 + ["dissent"] * 2
        self.assertEqual(cls(decision_date="2023-01-10", votes=votes), "PHYSICAL_PRECEDENT_ONLY")

    def test_even_split_is_not_a_majority(self):
        self.assertEqual(cls(decision_date="2023-01-10", votes=["full", "full", "dissent", "dissent"]), "PHYSICAL_PRECEDENT_ONLY")


class Cutoff(unittest.TestCase):
    def test_day_before_cutoff_uses_the_old_test(self):
        # two full concurrences and a dissent: binding after the cutoff, physical precedent before it
        self.assertEqual(cls(decision_date="2020-07-31", votes=["full", "full", "dissent"]), "PHYSICAL_PRECEDENT_ONLY")

    def test_cutoff_day_uses_the_new_test(self):
        self.assertEqual(cls(decision_date="2020-08-01", votes=["full", "full", "dissent"]), "BINDING")

    def test_before_cutoff_unanimous_is_binding(self):
        self.assertEqual(cls(decision_date="2018-05-02", votes=["full", "full", "full"]), "BINDING")

    def test_before_cutoff_special_concurrence_without_agreement_is_physical(self):
        self.assertEqual(cls(decision_date="2018-05-02", votes=["full", "full", "special-without-agreement"]), "PHYSICAL_PRECEDENT_ONLY")

    def test_notes_name_which_test_applied(self):
        before = " ".join(classify(decision_date="2019-01-01", votes=["full"] * 3)["notes"])
        after = " ".join(classify(decision_date="2021-01-01", votes=["full"] * 3)["notes"])
        self.assertIn("before August 1, 2020", before)
        self.assertIn("on or after August 1, 2020", after)


class EnBancBeforeCutoff(unittest.TestCase):
    """Before 2020-08-01 a division needs all three judges; the Court sitting en banc needs a majority of
    the participating judges (Ct. App. R. 33.2(a)(3) as then in effect; the facts must say it sat en banc)."""

    def test_en_banc_majority_is_binding(self):
        votes = ["full"] * 7 + ["dissent"] * 3
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=True, votes=votes), "BINDING")

    def test_en_banc_without_a_majority_is_physical_precedent_only(self):
        votes = ["full"] * 4 + ["judgment-only"] * 3 + ["dissent"] * 3
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=True, votes=votes), "PHYSICAL_PRECEDENT_ONLY")

    def test_en_banc_even_split_is_not_a_majority(self):
        votes = ["full"] * 5 + ["dissent"] * 5
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=True, votes=votes), "PHYSICAL_PRECEDENT_ONLY")

    def test_en_banc_note_says_the_en_banc_test_applied(self):
        out = classify(decision_date="2018-05-02", en_banc=True, votes=["full"] * 5 + ["dissent"] * 2)
        self.assertTrue(any("en banc before August 1, 2020" in n for n in out["notes"]))

    def test_many_votes_without_the_en_banc_fact_cannot_be_classified(self):
        # the old code called this physical precedent; the gate does not guess which court sat
        out = classify(decision_date="2018-05-02", votes=["full"] * 7)
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")
        self.assertTrue(any("en_banc" in m for m in out["missing"]))

    def test_en_banc_false_with_many_votes_cannot_be_classified(self):
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=False, votes=["full"] * 7), "CANNOT_CLASSIFY")

    def test_a_division_of_three_needs_no_en_banc_fact(self):
        self.assertEqual(cls(decision_date="2018-05-02", votes=["full"] * 3), "BINDING")
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=False, votes=["full", "full", "dissent"]), "PHYSICAL_PRECEDENT_ONLY")

    def test_en_banc_does_not_loosen_the_division_test(self):
        # en_banc true is a statement about the court; a three-vote division set is then judged by majority
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=True, votes=["full", "full", "dissent"]), "BINDING")

    def test_en_banc_flag_changes_nothing_after_the_cutoff(self):
        votes = ["full", "full", "dissent"]
        self.assertEqual(cls(decision_date="2021-03-04", votes=votes), cls(decision_date="2021-03-04", en_banc=True, votes=votes))

    def test_after_the_cutoff_many_votes_need_no_en_banc_fact(self):
        self.assertEqual(cls(decision_date="2023-01-10", votes=["full"] * 4 + ["dissent"] * 3), "BINDING")

    def test_en_banc_must_be_a_boolean(self):
        out = classify(decision_date="2018-05-02", en_banc="yes", votes=["full"] * 3)
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")
        self.assertTrue(any("en_banc" in m for m in out["missing"]))

    def test_portions_before_the_cutoff_use_the_en_banc_test(self):
        out = classify(decision_date="2018-05-02", en_banc=True,
                       portions={"Division 1": ["full"] * 6 + ["dissent"] * 2, "Division 2": ["full"] * 3 + ["judgment-only"] * 5})
        self.assertEqual(out["detail"]["portions"]["Division 1"], "BINDING")
        self.assertEqual(out["detail"]["portions"]["Division 2"], "PHYSICAL_PRECEDENT_ONLY")

    def test_unread_special_concurrence_en_banc_can_decide_the_outcome(self):
        votes = ["full"] * 3 + ["special"] + ["dissent"] * 3
        self.assertEqual(cls(decision_date="2018-05-02", en_banc=True, votes=votes), "DEPENDS_ON_SPECIAL_CONCURRENCE")


class SpecialConcurrence(unittest.TestCase):
    def test_unread_special_concurrence_that_cannot_change_the_outcome(self):
        # after the cutoff: two full + one special is binding whether or not the special agrees
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "full", "special"]), "BINDING")
        # one full + two dissents + one special cannot reach a majority even if the special agrees
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "dissent", "dissent", "special"]), "PHYSICAL_PRECEDENT_ONLY")

    def test_unread_special_concurrence_that_decides_the_outcome(self):
        # one full + one dissent + one special: a majority only if the special concurrence fully agrees
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "special", "dissent"]), "DEPENDS_ON_SPECIAL_CONCURRENCE")
        self.assertEqual(cls(decision_date="2021-03-04", votes=["full", "special", "special"]), "DEPENDS_ON_SPECIAL_CONCURRENCE")

    def test_before_cutoff_unread_special_depends(self):
        self.assertEqual(cls(decision_date="2018-05-02", votes=["full", "full", "special"]), "DEPENDS_ON_SPECIAL_CONCURRENCE")

    def test_dependent_result_tells_the_reader_to_read_it(self):
        out = classify(decision_date="2018-05-02", votes=["full", "full", "special"])
        self.assertIn("Read the special concurrence", out["use"])


class Portions(unittest.TestCase):
    def test_portions_are_classified_separately(self):
        out = classify(decision_date="2018-05-02",
                       portions={"Division 1": ["full", "full", "full"], "Division 2": ["full", "judgment-only", "full"]})
        self.assertEqual(out["detail"]["portions"]["Division 1"], "BINDING")
        self.assertEqual(out["detail"]["portions"]["Division 2"], "PHYSICAL_PRECEDENT_ONLY")

    def test_whole_binding_opinion_with_a_weaker_portion_says_to_use_the_portion(self):
        out = classify(decision_date="2021-03-04", votes=["full", "full", "dissent"],
                       portions={"Division 2": ["full", "judgment-only", "judgment-only"]})
        self.assertEqual(out["classification"], "BINDING")
        self.assertTrue(any("portion" in n for n in out["notes"]))


class NotPrecedent(unittest.TestCase):
    def test_unreported_decision_is_not_precedent(self):
        self.assertEqual(cls(decision_date="2021-03-04", reported=False, votes=["full"] * 3), "NOT_PRECEDENT")

    def test_rule_36_affirmance_has_no_precedential_value(self):
        self.assertEqual(cls(disposition="rule36"), "NO_PRECEDENTIAL_VALUE")

    def test_rule_36_wins_over_everything_else(self):
        self.assertEqual(cls(disposition="rule36", decision_date="2021-03-04", votes=["full"] * 3), "NO_PRECEDENTIAL_VALUE")


class OtherCourts(unittest.TestCase):
    def test_supreme_court_is_not_encoded(self):
        self.assertEqual(cls(court="ga-sup", decision_date="2021-03-04", votes=["full"] * 7), "NOT_ENCODED")

    def test_federal_court_is_not_encoded(self):
        self.assertEqual(rule33.classify({"court": "11th-cir"})["classification"], "NOT_ENCODED")


class MissingOrBadInputs(unittest.TestCase):
    def test_no_court(self):
        out = rule33.classify({})
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")
        self.assertIn("court", out["missing"])

    def test_missing_date_and_votes(self):
        out = rule33.classify({"court": "ga-app", "reported": True})
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")
        self.assertTrue(any("decision_date" in m for m in out["missing"]))
        self.assertTrue(any("votes" in m for m in out["missing"]))

    def test_missing_reported_flag(self):
        out = rule33.classify({"court": "ga-app", "decision_date": "2021-03-04", "votes": ["full"] * 3})
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")
        self.assertIn("reported", out["missing"])

    def test_bad_date_format(self):
        out = classify(decision_date="March 4, 2021", votes=["full"] * 3)
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")

    def test_unknown_vote_value(self):
        out = classify(decision_date="2021-03-04", votes=["full", "full", "agrees-mostly"])
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY")
        self.assertTrue(any("unknown vote" in m for m in out["missing"]))

    def test_dissent_adds_a_read_the_dissent_note(self):
        out = classify(decision_date="2021-03-04", votes=["full", "full", "dissent"])
        self.assertTrue(any("dissent" in n.lower() for n in out["notes"]))

    def test_every_classification_has_a_use_instruction(self):
        for facts in ({}, {"court": "ga-app"}, {"court": "x"}, {"court": "ga-app", "disposition": "rule36"}):
            self.assertTrue(rule33.classify(facts)["use"])

    def test_notes_say_the_rule_text_was_not_checked_beyond_march_2026(self):
        out = classify(decision_date="2021-03-04", votes=["full"] * 3)
        self.assertTrue(any("March 26, 2026" in n for n in out["notes"]))


class InputTypesFailClosed(unittest.TestCase):
    """A fact of the wrong type is a missing fact, never a guess and never a crash."""

    def assert_cannot_classify(self, field, **facts):
        out = classify(**facts)
        self.assertEqual(out["classification"], "CANNOT_CLASSIFY", repr(facts))
        self.assertTrue(any(field in m for m in out["missing"]), (field, out["missing"]))

    def test_reported_must_be_a_boolean(self):
        for bad in ("yes", "no", "false", "true", 0, 1, [], {}):
            self.assert_cannot_classify("reported", decision_date="2021-03-04", votes=["full"] * 3, reported=bad)

    def test_a_string_no_is_not_read_as_a_reported_opinion(self):
        out = classify(decision_date="2021-03-04", votes=["full"] * 3, reported="no")
        self.assertNotEqual(out["classification"], "BINDING")

    def test_disposition_must_be_opinion_or_rule36(self):
        for bad in ("Rule36", "rule 36", "opinion ", "affirmed", 36, None, ""):
            self.assert_cannot_classify("disposition", decision_date="2021-03-04", votes=["full"] * 3, disposition=bad)

    def test_a_stated_rule36_disposition_is_still_read(self):
        self.assertEqual(cls(decision_date="2021-03-04", disposition="rule36"), "NO_PRECEDENTIAL_VALUE")

    def test_votes_must_be_a_list_of_vote_strings(self):
        for bad in ("full", 3, {"full": 3}, [1, 2, 3], [None, "full", "full"], [["full"]]):
            self.assert_cannot_classify("votes", decision_date="2021-03-04", votes=bad)

    def test_portions_must_be_an_object_of_lists(self):
        for bad in (["full"], "Division 2", 2, {"Division 2": "full"}, {"Division 2": 3}, {"Division 2": [1, 2, 3]}):
            self.assert_cannot_classify("portions", decision_date="2021-03-04", portions=bad)

    def test_decision_date_of_the_wrong_type_cannot_classify(self):
        for bad in (20210304, 2021, ["2021-03-04"], {"y": 2021}):
            self.assert_cannot_classify("decision_date", decision_date=bad, votes=["full"] * 3)

    def test_en_banc_must_be_a_boolean(self):
        for bad in ("true", 1, "yes"):
            self.assert_cannot_classify("en_banc", decision_date="2018-05-02", votes=["full"] * 5, en_banc=bad)

    def test_court_of_the_wrong_type_is_not_encoded_not_a_crash(self):
        out = rule33.classify({"court": ["ga-app"]})
        self.assertIn(out["classification"], ("NOT_ENCODED", "CANNOT_CLASSIFY"))

    def test_facts_that_are_not_an_object_cannot_classify(self):
        for bad in (None, [], "ga-app", 3):
            self.assertEqual(rule33.classify(bad)["classification"], "CANNOT_CLASSIFY")


class CommandLine(unittest.TestCase):
    script = str(support.SCRIPTS / "check_rule33_2_precedent.py")

    def run_cli(self, *args, cwd=None):
        return subprocess.run([sys.executable, "-B", self.script, *args], capture_output=True, text=True, cwd=cwd)

    def test_flags(self):
        proc = self.run_cli("--court", "ga-app", "--decision-date", "2018-05-02", "--reported", "yes", "--votes", "full,full,dissent")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["classification"], "PHYSICAL_PRECEDENT_ONLY")

    def test_en_banc_flag(self):
        base = ("--court", "ga-app", "--decision-date", "2018-05-02", "--reported", "yes", "--votes", "full,full,full,full,dissent")
        without = self.run_cli(*base)
        self.assertEqual(without.returncode, 0, without.stderr)
        self.assertEqual(json.loads(without.stdout)["classification"], "CANNOT_CLASSIFY")
        with_flag = self.run_cli("--en-banc", *base)
        self.assertEqual(with_flag.returncode, 0, with_flag.stderr)
        self.assertEqual(json.loads(with_flag.stdout)["classification"], "BINDING")

    def test_input_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "facts.json"
            path.write_text(json.dumps({"court": "ga-app", "decision_date": "2021-03-04", "reported": True, "votes": ["full"] * 3}), encoding="utf-8")
            proc = self.run_cli("--input", str(path), cwd=tmp)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["classification"], "BINDING")

    def test_bad_input_file_exits_2(self):
        proc = self.run_cli("--input", "/nonexistent/facts.json")
        self.assertEqual(proc.returncode, 2)

    def test_malformed_json_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "facts.json"
            path.write_text("{not json", encoding="utf-8")
            proc = self.run_cli("--input", str(path), cwd=tmp)
        self.assertEqual(proc.returncode, 2)


if __name__ == "__main__":
    unittest.main()
