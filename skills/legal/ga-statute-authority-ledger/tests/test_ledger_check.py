"""Unit tests for scripts/ledger_check.py (standard library only).

Fixtures are built in code from invented text. Nothing here depends on the wording of
any real statute, and the tests that read the shipped ledger assert invariants, not
content.

Run from the repository root:
    python3 -B -m unittest discover -s skills/legal/ga-statute-authority-ledger/tests -p "test_*.py"
"""
from __future__ import annotations

import contextlib
import copy
import datetime as dt
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
PACKAGE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PACKAGE / "scripts"))

import ledger_check as lc  # noqa: E402

TODAY = dt.date(2026, 11, 25)
TODAY_S = TODAY.isoformat()
OFFICIAL = "https://www.legis.ga.gov/api/document/docs/default-source/joint-features-document-library/"
MIRROR = "https://georgiacommons.org/code/"
SUMMARY = "https://www.legis.ga.gov/api/document/docs/default-source/general-statutes/"
FOX = "The quick brown fox jumps over the lazy dog."
ACT = {"act": "HB 1 / Act 1", "effective": "2026-07-01", "reflected_in_text": False}

# Sections the shipped ledger must keep holding (a guard against an accidental delete).
EXPECTED_SECTIONS = (
    "17-4-20", "17-4-40", "17-4-41", "17-5-30", "17-6-1", "17-6-15", "17-6-73", "17-7-70.1",
    "17-7-110", "17-7-170", "17-10-3.2", "17-10-21", "17-16-2", "17-16-4", "17-16-20",
    "24-4-404", "40-5-55", "40-5-67.1", "40-6-391", "40-6-392", "40-6-395",
)


# --------------------------------------------------------------------------- fixtures

def registry() -> dict:
    def tier(prefixes, supports):
        return {"description": "invented tier", "url_prefixes": prefixes,
                "supports": supports, "notes": "what this tier cannot establish"}

    return {"schema": 1, "updated": TODAY_S, "tiers": {
        "official": tier([OFFICIAL], ["VERIFIED"]),
        "mirror": tier([MIRROR], ["CONFIRMED-CHECK"]),
        "enrolled-act": tier([], ["later_acts"]),
        "summary": tier([SUMMARY], ["LEAD"]),
        "lead": tier([], ["LEAD"]),
    }}


def ex(pin: str, quote: str = FOX, proposition: str = "An invented proposition.") -> dict:
    return {"pin": pin, "proposition": proposition, "quote": quote}


def sealed(row: dict) -> dict:
    out = copy.deepcopy(row)
    for excerpt in out.get("excerpts") or []:
        excerpt["quote_sha256"] = lc.quote_hash(excerpt["quote"])
    return out


def cc_row(section: str = "99-9-1", excerpts=None, **over) -> dict:
    row = {
        "section": section, "citation": f"O.C.G.A. § {section}", "title_as_reported": "Invented title",
        "status": "CONFIRMED-CHECK", "trust_tier": "candidate", "source_tier": "mirror",
        "source_url": MIRROR + section, "official_page_url": OFFICIAL + "t99.pdf#page=1",
        "source_file": "t99.pdf", "source_edition": "Volume V1, 2024 edition, pages 1 to 2",
        "mirror_merge_action": "annotated", "mirror_file_sha256_prefix": "0123456789ab",
        "current_through": "2025 Regular Session", "history_last_act": "Ga. L. 2024, p. 1",
        "later_acts": [], "later_acts_check": "partial", "in_force_as_of": None,
        "retrieved_on": TODAY_S, "via": "invented fixture", "modules": ["dui"],
        "revalidate_by": "2027-07-01", "text_scope": "excerpts", "notes": "Invented fixture.",
        "excerpts": excerpts if excerpts is not None else [ex("(a)")],
    }
    row.update(over)
    return row


def lead_row(section: str = "99-9-9", **over) -> dict:
    row = {
        "section": section, "citation": f"O.C.G.A. § {section}", "title_as_reported": "Invented lead",
        "status": "LEAD", "trust_tier": "lead", "source_tier": "lead",
        "lead_reason": "An act is reported to have touched this section; the text was not read.",
        "lead_source": {"name": "Invented summary", "url": SUMMARY + "x.pdf", "read_via": "search excerpt"},
        "later_acts": [dict(ACT)], "later_acts_check": "partial", "in_force_as_of": None,
        "retrieved_on": TODAY_S, "via": "invented fixture", "modules": ["dui"],
        "revalidate_by": "2026-12-31", "text_scope": "none", "notes": "Invented fixture.", "excerpts": [],
    }
    row.update(over)
    return row


def verified_row(section: str = "99-9-1", **over) -> dict:
    row = cc_row(section)
    del row["mirror_merge_action"], row["mirror_file_sha256_prefix"]
    row.update(status="VERIFIED", trust_tier="verified", source_tier="official",
               source_url=OFFICIAL + "t99.pdf#page=3", later_acts_check="complete",
               in_force_as_of=TODAY_S,
               official_read={"method": "read the file bytes", "read_on": TODAY_S, "pdf_sha256": "a" * 64})
    row.update(over)
    return sealed(row)


def check(row: dict, stem: str | None = None, today: dt.date = TODAY, require_seal: bool = True):
    return lc.validate_row(row, stem or row.get("section", "x"), registry(), today, require_seal)


def run(*argv: str, stdin: str | None = None) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        if stdin is None:
            code = lc.main(list(argv))
        else:
            with mock.patch("sys.stdin", io.StringIO(stdin)):
                code = lc.main(list(argv))
    return code, out.getvalue()


class Base(unittest.TestCase):
    def assertHas(self, messages, fragment):
        self.assertTrue(any(fragment in m for m in messages), f"{fragment!r} not found in {messages}")

    def assertLacks(self, messages, fragment):
        self.assertFalse(any(fragment in m for m in messages), f"{fragment!r} unexpectedly in {messages}")


class LedgerCase(Base):
    """A test with a scratch directory and a helper that writes a ledger into it."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def ledger(self, rows, reg=None, name="ledger") -> Path:
        root = self.tmp / name
        (root / "sections").mkdir(parents=True, exist_ok=True)
        (root / "sources.json").write_text(json.dumps(reg or registry()), encoding="utf-8")
        for row in rows:
            (root / "sections" / f"{row['section']}.json").write_text(lc.dump_row(row), encoding="utf-8")
        return root

    def argv(self, root: Path, *rest: str) -> list[str]:
        return ["--ledger", str(root), "--today", TODAY_S, *rest]


# --------------------------------------------------------------------------- helpers

class TestNormalizeAndPins(Base):
    def test_curly_quotes_become_straight(self):
        self.assertEqual(lc.normalize_quote("it’s “quoted”"), "it's \"quoted\"")

    def test_doubled_apostrophe_becomes_double_quote(self):
        self.assertEqual(lc.normalize_quote("say ''hello'' now"), 'say "hello" now')

    def test_whitespace_collapses_and_ends_trim(self):
        self.assertEqual(lc.normalize_quote("  a  b\n c\t"), "a b c")

    def test_nfc(self):
        self.assertEqual(lc.normalize_quote("é"), "é")

    def test_hash_ignores_quote_style_but_not_words(self):
        self.assertEqual(lc.quote_hash("it’s here"), lc.quote_hash("it's  here"))
        self.assertNotEqual(lc.quote_hash("it's here"), lc.quote_hash("it's there"))
        self.assertRegex(lc.quote_hash("x"), r"^[0-9a-f]{64}$")

    def test_pin_groups(self):
        self.assertEqual(lc.pin_groups("(a)(3)(A) sentence 2"), ("a", "3", "A"))
        self.assertEqual(lc.pin_groups("(b) closing paragraph"), ("b",))
        self.assertEqual(lc.pin_groups("closing paragraph"), ())
        self.assertEqual(lc.pin_groups(""), ())

    def test_pin_slug(self):
        self.assertEqual(lc.pin_slug("(a)(5) sentence 2"), "a-5-sentence-2")
        self.assertEqual(lc.pin_slug("()"), "section")

    def test_section_sort_is_numeric(self):
        order = sorted(["17-10-21", "17-7-110", "17-7-70.1", "17-4-20", "17-10-3.2"], key=lc.section_sort_key)
        self.assertEqual(order, ["17-4-20", "17-7-70.1", "17-7-110", "17-10-3.2", "17-10-21"])

    def test_parse_date(self):
        self.assertEqual(lc.parse_date("2026-11-25"), TODAY)
        for bad in ("2026-02-30", "11/25/2026", None, 20261125):
            self.assertIsNone(lc.parse_date(bad), bad)


class TestDumpRow(Base):
    def test_round_trip_and_trailing_newline(self):
        row = sealed(cc_row())
        text = lc.dump_row(row)
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(json.loads(text), row)

    def test_short_string_arrays_stay_on_one_line(self):
        text = lc.dump_row(cc_row(modules=["dui", "als"]))
        self.assertIn('"modules": ["dui", "als"]', text)

    def test_curly_quotes_are_not_escaped(self):
        text = lc.dump_row(cc_row(excerpts=[ex("(a)", "The officer’s duty is to read the notice.")]))
        self.assertIn("’", text)
        self.assertNotIn("\\u2019", text)


# --------------------------------------------------------------------------- registry

class TestValidateRegistry(Base):
    def mutate(self, fn):
        reg = registry()
        fn(reg)
        return lc.validate_registry(reg)

    def test_valid_registry(self):
        self.assertEqual(lc.validate_registry(registry()), [])

    def test_rules(self):
        def drop_official(r): del r["tiers"]["official"]

        def add_extra(r): r["tiers"]["extra"] = copy.deepcopy(r["tiers"]["lead"])

        cases = [
            (lambda r: r.update(schema=2), "'schema' must be 1"),
            (lambda r: r.update(updated="soon"), "'updated' must be YYYY-MM-DD"),
            (lambda r: r.update(tiers=[]), "'tiers' must be an object"),
            (drop_official, "tier 'official' is missing"),
            (add_extra, "unknown tier 'extra'"),
            (lambda r: r["tiers"]["mirror"].update(url_prefixes=["http://insecure.example/"]), "https:// prefixes"),
            (lambda r: r["tiers"]["mirror"].update(supports=["MAYBE"]), "supports must list"),
            (lambda r: r["tiers"]["mirror"].update(notes=""), "needs notes"),
            (lambda r: r["tiers"]["mirror"].update(description=""), "needs a description"),
        ]
        for fn, fragment in cases:
            with self.subTest(fragment=fragment):
                self.assertHas(self.mutate(fn), fragment)

    def test_url_helpers(self):
        reg = registry()
        self.assertTrue(lc.url_in_tier(reg, MIRROR + "99-9-1", "mirror"))
        self.assertFalse(lc.url_in_tier(reg, MIRROR + "99-9-1", "official"))
        self.assertFalse(lc.url_in_tier(reg, None, "mirror"))
        self.assertFalse(lc.url_in_tier(reg, "https://example.com/x", "enrolled-act"))
        self.assertTrue(lc.url_registered(reg, SUMMARY + "x.pdf"))
        self.assertFalse(lc.url_registered(reg, "https://example.com/x"))


# --------------------------------------------------------------------------- rows

class TestValidateRow(Base):
    def test_valid_rows_pass(self):
        for row in (sealed(cc_row()), lead_row(), verified_row()):
            with self.subTest(status=row["status"]):
                errs, warns = check(row)
                self.assertEqual((errs, warns), ([], []))

    def test_missing_field_stops_further_checks(self):
        row = sealed(cc_row())
        del row["via"]
        errs, _ = check(row)
        self.assertEqual(errs, ["99-9-1: missing field 'via'"])

    def test_unknown_field(self):
        row = sealed(cc_row())
        row["bogus"] = 1
        self.assertHas(check(row)[0], "unknown field 'bogus'")

    def test_section_citation_and_status(self):
        self.assertHas(check(sealed(cc_row()), stem="99-9-2")[0], "does not match file name")
        self.assertHas(check(sealed(cc_row(section="abc")))[0], "not a Code section number")
        self.assertHas(check(sealed(cc_row(citation="O.C.G.A. § 99-9-9")))[0], "must be 'O.C.G.A. § 99-9-1'")
        self.assertHas(check(sealed(cc_row(status="MAYBE")))[0], "must be one of")

    def test_tier_must_match_status(self):
        self.assertHas(check(sealed(cc_row(trust_tier="verified")))[0], "requires trust_tier 'candidate'")
        self.assertHas(check(sealed(cc_row(source_tier="official")))[0], "requires source_tier 'mirror'")
        self.assertHas(check(lead_row(trust_tier="candidate"))[0], "requires trust_tier 'lead'")

    def test_confirmed_check_cannot_claim_in_force(self):
        errs, _ = check(sealed(cc_row(in_force_as_of=TODAY_S)))
        self.assertHas(errs, "in_force_as_of may be set only")

    def test_unresolved_later_act_forces_lead(self):
        errs, _ = check(sealed(cc_row(later_acts=[dict(ACT)])))
        self.assertHas(errs, "unresolved")
        errs, _ = check(sealed(cc_row(later_acts=[dict(ACT, reflected_in_text=True)])))
        self.assertEqual(errs, [])

    def test_lead_row_may_carry_unresolved_acts(self):
        self.assertEqual(check(lead_row(later_acts=[dict(ACT), dict(ACT, act="SB 2 / Act 2")]))[0], [])

    def test_later_act_needs_date_or_note(self):
        act = dict(ACT, effective=None, reflected_in_text=True)
        self.assertHas(check(sealed(cc_row(later_acts=[act])))[0], "no effective date and no effective_note")
        act["effective_note"] = "signed; effective date not read"
        self.assertEqual(check(sealed(cc_row(later_acts=[act])))[0], [])
        bad = dict(ACT, effective="July 1", reflected_in_text=True)
        self.assertHas(check(sealed(cc_row(later_acts=[bad])))[0], "effective must be YYYY-MM-DD or null")
        self.assertHas(check(lead_row(later_acts=[{"effective": TODAY_S}]))[0], "needs an 'act' name")

    def test_verified_needs_official_read(self):
        row = verified_row()
        del row["official_read"]
        self.assertHas(check(row)[0], "needs official_read")

    def test_verified_official_read_fields(self):
        cases = (({"method": ""}, "official_read.method"), ({"read_on": "later"}, "official_read.read_on"),
                 ({"pdf_sha256": "abc"}, "pdf_sha256"))
        for patch, fragment in cases:
            with self.subTest(fragment=fragment):
                row = verified_row()
                row["official_read"].update(patch)
                self.assertHas(check(row)[0], fragment)

    def test_verified_needs_complete_check_and_in_force_date(self):
        errs, _ = check(verified_row(later_acts_check="partial"))
        self.assertHas(errs, "needs later_acts_check 'complete'")
        self.assertHas(errs, "in_force_as_of may be set only")
        self.assertHas(check(verified_row(in_force_as_of=None))[0], "needs in_force_as_of")

    def test_dates_cannot_be_in_the_future(self):
        tomorrow = (TODAY + dt.timedelta(days=1)).isoformat()
        for future in ("2099-01-01", tomorrow):
            with self.subTest(in_force_as_of=future):
                self.assertHas(check(verified_row(in_force_as_of=future))[0],
                               f"in_force_as_of {future} is later than the date of this check")
        self.assertHas(check(sealed(cc_row(retrieved_on=tomorrow)))[0], f"retrieved_on {tomorrow} is later")
        self.assertHas(check(lead_row(retrieved_on=tomorrow))[0], f"retrieved_on {tomorrow} is later")
        row = verified_row()
        row["official_read"]["read_on"] = tomorrow
        self.assertHas(check(row)[0], f"official_read.read_on {tomorrow} is later")

    def test_in_force_date_may_be_today_or_earlier_than_the_read(self):
        # in_force_as_of is the date the later-act check covers, so it need not equal the read date.
        self.assertEqual(check(verified_row(in_force_as_of=TODAY_S))[0], [])
        self.assertEqual(check(verified_row(in_force_as_of="2026-11-20"))[0], [])

    def test_verified_is_always_sealed(self):
        row = verified_row()
        del row["excerpts"][0]["quote_sha256"]
        self.assertHas(check(row, require_seal=False)[0], "no quote_sha256")

    def test_lead_rules(self):
        cases = [
            (dict(excerpts=[ex("(a)")]), "no excerpts"),
            (dict(text_scope="excerpts"), "text_scope 'none'"),
            (dict(lead_reason=" "), "lead_reason must say why"),
            (dict(lead_source={"name": "n", "url": "https://example.com/x", "read_via": "r"}),
             "not under any registered source"),
            (dict(lead_source={"name": "n", "url": SUMMARY + "x"}), "needs name, url and read_via"),
            (dict(later_acts=[{"act": "HB 1", "effective": None}]), "no effective date"),
        ]
        for over, fragment in cases:
            with self.subTest(fragment=fragment):
                self.assertHas(check(lead_row(**over))[0], fragment)
        row = lead_row()
        del row["lead_reason"]
        self.assertHas(check(row)[0], "needs 'lead_reason'")

    def test_retrieved_row_rules(self):
        proof = {"method": "m", "read_on": TODAY_S, "pdf_sha256": "a" * 64}
        cases = [
            (dict(text_scope="none"), "needs text_scope 'excerpts' or 'full'"),
            (dict(text_scope="all"), "text_scope must be one of"),
            (dict(excerpts=[]), "needs at least one excerpt"),
            (dict(source_url="https://example.com/x"), "not under a registered 'mirror' source"),
            (dict(official_page_url="https://example.com/x"), "not under a registered 'official' source"),
            (dict(mirror_file_sha256_prefix="XYZ"), "12 lowercase hex"),
            (dict(mirror_merge_action=""), "needs a non-empty 'mirror_merge_action'"),
            (dict(official_read=proof), "belongs only on a VERIFIED row"),
            (dict(source_file=""), "needs a non-empty 'source_file'"),
            (dict(modules=[]), "modules must be a non-empty list"),
            (dict(notes=" "), "notes must be a non-empty string"),
            (dict(via=""), "via must say how"),
            (dict(applies_by="whenever"), "applies_by must be one of"),
            (dict(retrieved_on="yesterday"), "retrieved_on must be YYYY-MM-DD"),
            (dict(revalidate_by="2026-02-30"), "revalidate_by must be YYYY-MM-DD"),
            (dict(later_acts_check="maybe"), "later_acts_check must be one of"),
        ]
        for over, fragment in cases:
            with self.subTest(fragment=fragment):
                self.assertHas(check(sealed(cc_row(**over)))[0], fragment)

    def test_applies_by_values(self):
        for value in lc.APPLIES_BY:
            self.assertEqual(check(sealed(cc_row(applies_by=value)))[0], [], value)

    def test_excerpt_rules(self):
        cases = [
            ([ex("(a)"), ex("(a)", "Another quotation of enough length here.")], "duplicates pin"),
            ([ex("(a)", "A quote with an ellipsis ... in the middle of it")], "ellipsis"),
            ([ex("(a)", "A quote with an ellipsis … in the middle of it")], "ellipsis"),
            ([ex("(a)", "")], "needs a non-empty 'quote'"),
            ([ex("", FOX)], "needs a non-empty 'pin'"),
            ([{**ex("(a)"), "extra": 1}], "unknown key 'extra'"),
            (["not an object"], "must be an object"),
        ]
        for excerpts, fragment in cases:
            with self.subTest(fragment=fragment):
                errs, _ = check(cc_row(excerpts=excerpts), require_seal=False)
                self.assertHas(errs, fragment)

    def test_seal_rules(self):
        row = sealed(cc_row())
        row["excerpts"][0]["quote"] += " Changed."
        self.assertHas(check(row)[0], "does not match the quote")
        row = sealed(cc_row())
        row["excerpts"][0]["quote_sha256"] = "XYZ"
        self.assertHas(check(row)[0], "64 lowercase hex")
        self.assertHas(check(cc_row())[0], "no quote_sha256")
        self.assertEqual(check(cc_row(), require_seal=False)[0], [])

    def test_revalidate_dates(self):
        errs, _ = check(sealed(cc_row(revalidate_by="2026-11-01")))
        self.assertHas(errs, "earlier than retrieved_on")
        errs, warns = check(sealed(cc_row(retrieved_on="2026-01-01", revalidate_by="2026-06-01")))
        self.assertEqual(errs, [])
        self.assertHas(warns, "past revalidate_by 2026-06-01")


class TestValidateLedger(LedgerCase):
    def test_clean_ledger(self):
        root = self.ledger([sealed(cc_row()), lead_row()])
        self.assertEqual(lc.validate_ledger(root, TODAY), ([], []))

    def test_missing_registry(self):
        root = self.ledger([sealed(cc_row())])
        (root / "sources.json").unlink()
        self.assertHas(lc.validate_ledger(root, TODAY)[0], "sources.json: cannot read")

    def test_bad_registry_is_reported(self):
        reg = registry()
        reg["schema"] = 2
        root = self.ledger([sealed(cc_row())], reg=reg)
        self.assertHas(lc.validate_ledger(root, TODAY)[0], "'schema' must be 1")

    def test_unreadable_and_non_object_rows(self):
        root = self.ledger([sealed(cc_row())])
        (root / "sections" / "bad.json").write_text("{not json", encoding="utf-8")
        (root / "sections" / "list.json").write_text("[]", encoding="utf-8")
        errs, _ = lc.validate_ledger(root, TODAY)
        self.assertHas(errs, "bad.json: cannot read")
        self.assertHas(errs, "list.json: must be a JSON object")

    def test_non_utf8_files_are_load_errors_not_crashes(self):
        root = self.ledger([sealed(cc_row())])
        (root / "sections" / "bad.json").write_bytes(b"\xff\xfe{")
        self.assertHas(lc.validate_ledger(root, TODAY)[0], "bad.json: cannot read")
        self.assertEqual(run(*self.argv(root, "validate"))[0], 1)
        (root / "sources.json").write_bytes(b"\xff\xfe{")
        self.assertHas(lc.validate_ledger(root, TODAY)[0], "sources.json: cannot read")

    def test_empty_ledger_and_missing_sections_directory(self):
        self.assertHas(lc.validate_ledger(self.ledger([]), TODAY)[0], "ledger has no rows")
        bare = self.tmp / "bare"
        bare.mkdir()
        (bare / "sources.json").write_text(json.dumps(registry()), encoding="utf-8")
        self.assertHas(lc.validate_ledger(bare, TODAY)[0], "sections directory not found")

    def test_file_name_must_match_section(self):
        root = self.ledger([sealed(cc_row())])
        (root / "sections" / "99-9-1.json").rename(root / "sections" / "99-9-2.json")
        self.assertHas(lc.validate_ledger(root, TODAY)[0], "99-9-2: section '99-9-1' does not match file name")

    def test_warnings_flow_through(self):
        root = self.ledger([sealed(cc_row(retrieved_on="2026-01-01", revalidate_by="2026-06-01"))])
        errs, warns = lc.validate_ledger(root, TODAY)
        self.assertEqual(errs, [])
        self.assertHas(warns, "past revalidate_by")


# --------------------------------------------------------------------------- seal

class TestSeal(LedgerCase):
    def path(self, root: Path, section: str = "99-9-1") -> Path:
        return root / "sections" / f"{section}.json"

    def test_seal_adds_hashes_and_is_idempotent(self):
        root = self.ledger([cc_row(excerpts=[ex("(a)"), ex("(b)", "A second invented passage of text.")])])
        self.assertHas(lc.validate_ledger(root, TODAY)[0], "no quote_sha256")
        changes, errors = lc.seal_ledger(root)
        self.assertEqual((len(changes), errors), (2, []))
        data = json.loads(self.path(root).read_text(encoding="utf-8"))
        self.assertEqual(data["excerpts"][0]["quote_sha256"], lc.quote_hash(FOX))
        self.assertEqual(lc.validate_ledger(root, TODAY)[0], [])
        self.assertEqual(lc.seal_ledger(root), ([], []))

    def test_changed_quote_needs_an_explicit_reseal(self):
        root = self.ledger([sealed(cc_row())])
        data = json.loads(self.path(root).read_text(encoding="utf-8"))
        data["excerpts"][0]["quote"] += " Edited."
        self.path(root).write_text(lc.dump_row(data), encoding="utf-8")
        before = self.path(root).read_bytes()
        changes, errors = lc.seal_ledger(root)
        self.assertEqual(changes, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("seal --reseal 99-9-1", errors[0])
        self.assertEqual(self.path(root).read_bytes(), before)
        changes, errors = lc.seal_ledger(root, {"99-9-1"})
        self.assertEqual(errors, [])
        self.assertIn("resealed", changes[0])
        self.assertEqual(lc.validate_ledger(root, TODAY)[0], [])

    def test_reseal_all(self):
        root = self.ledger([sealed(cc_row("99-9-1")), sealed(cc_row("99-9-2"))])
        for section in ("99-9-1", "99-9-2"):
            data = json.loads(self.path(root, section).read_text(encoding="utf-8"))
            data["excerpts"][0]["quote"] += " Edited."
            self.path(root, section).write_text(lc.dump_row(data), encoding="utf-8")
        changes, errors = lc.seal_ledger(root, {"all"})
        self.assertEqual((len(changes), errors), (2, []))

    def test_lead_rows_are_left_alone(self):
        root = self.ledger([cc_row(), lead_row()])
        before = self.path(root, "99-9-9").read_bytes()
        lc.seal_ledger(root)
        self.assertEqual(self.path(root, "99-9-9").read_bytes(), before)

    def test_curly_quotes_survive_sealing(self):
        root = self.ledger([cc_row(excerpts=[ex("(a)", "The officer’s duty is to read the notice.")])])
        lc.seal_ledger(root)
        text = self.path(root).read_text(encoding="utf-8")
        self.assertIn("’", text)
        self.assertNotIn("\\u2019", text)


# --------------------------------------------------------------------------- banner and render

class TestBanner(Base):
    def test_no_rows(self):
        self.assertTrue(lc.build_banner([], TODAY).startswith("LAW AS OF: none"))

    def test_only_lead_rows(self):
        text = lc.build_banner([lead_row()], TODAY)
        self.assertTrue(text.startswith("LAW AS OF: none"))
        self.assertIn("1 LEAD row(s) are not citable", text)

    def test_mirror_rows_use_the_oldest_read_date(self):
        rows = [sealed(cc_row("99-9-1", retrieved_on="2026-11-20")), sealed(cc_row("99-9-2")), lead_row()]
        text = lc.build_banner(rows, TODAY)
        self.assertTrue(text.startswith("LAW AS OF 2026-11-20 "))
        self.assertIn("not a confirmed in-force date unless every row is VERIFIED", text)
        self.assertIn("2 row(s): 0 VERIFIED, 2 CONFIRMED-CHECK", text)
        self.assertIn("currency through: 2025 Regular Session", text)
        self.assertIn("later-act check is partial for 2 row(s)", text)
        self.assertIn("1 LEAD row(s) are not citable", text)
        self.assertNotIn("STALE", text)

    def test_stale_rows_are_flagged(self):
        text = lc.build_banner([sealed(cc_row(retrieved_on="2025-12-01", revalidate_by="2026-01-01"))], TODAY)
        self.assertIn("STALE: rows past revalidate_by (2026-01-01)", text)

    def test_verified_rows_use_in_force_date(self):
        text = lc.build_banner([verified_row(retrieved_on="2026-11-20")], TODAY)
        self.assertTrue(text.startswith("LAW AS OF 2026-11-25 "))
        self.assertIn("1 row(s): 1 VERIFIED, 0 CONFIRMED-CHECK", text)
        self.assertNotIn("partial", text)
        self.assertNotIn("mirror reports", text)

    def test_mixed_rows_report_the_oldest_date(self):
        text = lc.build_banner([verified_row(), sealed(cc_row("99-9-2", retrieved_on="2026-10-01"))], TODAY)
        self.assertTrue(text.startswith("LAW AS OF 2026-10-01 "))
        self.assertIn("1 VERIFIED, 1 CONFIRMED-CHECK", text)


class TestRender(Base):
    def test_retrieved_row(self):
        row = sealed(cc_row())
        text = lc.render_row(row)
        self.assertIn("[CONFIRMED-CHECK]", text)
        self.assertIn(f"[{lc.quote_hash(FOX)[:8]}]", text)
        self.assertIn(FOX, text)
        self.assertIn("in force as of: not confirmed", text)

    def test_unsealed_excerpt_is_marked(self):
        self.assertIn("[unsealed]", lc.render_row(cc_row()))

    def test_lead_row(self):
        text = lc.render_row(lead_row())
        self.assertIn("NOT CITABLE (LEAD)", text)
        self.assertIn("lead act: HB 1 / Act 1 (2026-07-01)", text)

    def test_row_notes_are_shown_because_they_carry_section_specific_cautions(self):
        for row in (sealed(cc_row(notes="Do not cite this row for a standing rule.")),
                    lead_row(notes="Read the Act before relying on this section.")):
            with self.subTest(status=row["status"]):
                self.assertIn(f"notes: {row['notes']}", lc.render_row(row))

    def test_index_is_sorted_numerically(self):
        rows = {"99-9-10": sealed(cc_row("99-9-10")), "99-9-2": sealed(cc_row("99-9-2"))}
        text = lc.render_index(rows)
        self.assertLess(text.index("99-9-2 "), text.index("99-9-10"))


# --------------------------------------------------------------------------- cite-check

def citation_rows() -> dict:
    pins = ("(a)", "(b)(2)", "(d)(1)(A)", "(e) sentence 2", "(e) sentence 3")
    rows = (
        sealed(cc_row("99-9-1", excerpts=[ex(p, f"{FOX} {p}") for p in pins])),
        sealed(cc_row("99-9-2", text_scope="full")),
        lead_row("99-9-9"),
        sealed(cc_row("99-9-3", retrieved_on="2025-12-01", revalidate_by="2026-01-01")),
    )
    return {row["section"]: row for row in rows}


class TestCitations(LedgerCase):
    def levels(self, text: str) -> list[tuple[str, str]]:
        return [(item["text"], item["level"]) for item in lc.check_citations(text, citation_rows(), TODAY)]

    def one(self, text: str) -> dict:
        results = lc.check_citations(text, citation_rows(), TODAY)
        self.assertEqual(len(results), 1, results)
        return results[0]

    def test_exact_pins_are_ok(self):
        for cite in ("(a)", "(b)(2)", "(d)(1)(A)", "(e)"):
            with self.subTest(cite=cite):
                self.assertEqual(self.one(f"O.C.G.A. § 99-9-1{cite}")["level"], "OK")

    def test_sentence_pins_match_their_base_pin(self):
        self.assertIn("(e) sentence 2", self.one("§ 99-9-1(e)")["message"])

    def test_broader_excerpt_warns(self):
        item = self.one("§ 99-9-1(a)(3)")
        self.assertEqual(item["level"], "WARN")
        self.assertIn("broader excerpt (a)", item["message"])

    def test_sub_parts_only_warns(self):
        for cite in ("(b)", "(d)(1)"):
            with self.subTest(cite=cite):
                item = self.one(f"§ 99-9-1{cite}")
                self.assertEqual(item["level"], "WARN")
                self.assertIn("sub-parts", item["message"])

    def test_unknown_pin_fails(self):
        item = self.one("§ 99-9-1(z)")
        self.assertEqual(item["level"], "FAIL")
        self.assertIn("no ledger excerpt for this pin", item["message"])

    def test_no_pin(self):
        item = self.one("§ 99-9-1")
        self.assertEqual(item["level"], "WARN")
        self.assertIn("cited without a pin", item["message"])
        self.assertEqual(self.one("§ 99-9-2")["level"], "OK")

    def test_lead_stale_and_unknown_sections_fail(self):
        lead = self.one("§ 99-9-9(a)")
        self.assertEqual(lead["level"], "FAIL")
        self.assertIn("LEAD row, not citable", lead["message"])
        stale = self.one("§ 99-9-3(a)")
        self.assertEqual(stale["level"], "FAIL")
        self.assertIn("STALE", stale["message"])
        missing = self.one("§ 99-9-8(a)")
        self.assertEqual(missing["level"], "FAIL")
        self.assertIn("not in the ledger", missing["message"])

    def test_citation_forms(self):
        for text in ("O.C.G.A. § 99-9-1(a)", "OCGA § 99-9-1(a)", "O.C.G.A. §99-9-1(a)",
                     "see § 99-9-1(a).", "O. C. G. A. § 99-9-1(a)"):
            with self.subTest(text=text):
                self.assertEqual(self.levels(text), [("§ 99-9-1(a)", "OK")])

    def test_pins_after_whitespace_or_a_line_break_are_read(self):
        # Without this, the pin was dropped: a wrong pin on a full row passed as OK and a wrong pin
        # on an excerpts-only row was only a WARN.
        for text in ("§ 99-9-1 (a)", "§ 99-9-1\n(a)", "O.C.G.A. § 99-9-1  (a)", "§ 99-9-1\t(a)"):
            with self.subTest(text=text):
                self.assertEqual(self.levels(text), [("§ 99-9-1(a)", "OK")])
        # Only the first group may be spaced; the rest of a nested pin is written with no space.
        self.assertEqual(self.levels("§ 99-9-1 (b)(2)"), [("§ 99-9-1(b)(2)", "OK")])
        self.assertEqual(self.levels("§ 99-9-1\n(b)(2)"), [("§ 99-9-1(b)(2)", "OK")])

    def test_a_wrong_pin_after_whitespace_fails_on_a_full_and_an_excerpts_row(self):
        for text in ("§ 99-9-2 (z)", "§ 99-9-1 (z)", "§ 99-9-1\n(z)"):
            with self.subTest(text=text):
                item = self.one(text)
                self.assertEqual(item["level"], "FAIL", item)
                self.assertIn("no ledger excerpt for this pin", item["message"])

    def test_spaced_and_flush_pins_are_the_same_citation(self):
        self.assertEqual(len(lc.find_citations("§ 99-9-1(a) and again § 99-9-1 (a)")), 1)

    def test_whitespace_pins_in_a_section_list(self):
        self.assertEqual(self.levels("§§ 99-9-1 (a) and 99-9-2 (z)"),
                         [("§ 99-9-1(a)", "OK"), ("§ 99-9-2(z)", "FAIL")])

    def test_a_year_in_parentheses_after_a_citation_is_not_a_pin(self):
        self.assertEqual(self.levels("§ 99-9-2 (2024)"), [("§ 99-9-2", "OK")])

    def test_prose_in_parentheses_is_not_a_pin(self):
        self.assertEqual(self.levels("§ 99-9-2 (the arraignment statute)"), [("§ 99-9-2", "OK")])

    def test_spaced_pin_ranges_are_still_unread(self):
        for text in ("§ 99-9-1 (a)-(c)", "§ 99-9-1 (a) through (c)", "§ 99-9-1 (a), (b)", "§ 99-9-1\n(a)-(z)"):
            with self.subTest(text=text):
                self.assertTrue(any(item.get("unread") for item in
                                    lc.check_citations(text, citation_rows(), TODAY)), text)

    def unread_in(self, text):
        return [r for r in lc.check_citations(text, citation_rows(), TODAY) if r.get("unread")]

    def test_a_spaced_group_after_a_pin_is_a_sibling_not_a_nested_pin(self):
        # "(a) (b)" was read as the one pin (a)(b); the sibling (b) then reached no check at all.
        for text in ("§ 99-9-1 (a) (b)", "§ 99-9-1(a) (b)", "§ 99-9-1 (a) (b) (c)", "§ 99-9-1 (b) (2)",
                     "§ 99-9-1(a)\t(b)", "§ 99-9-1 (a)\n(b)"):
            with self.subTest(text=text):
                self.assertEqual(len(self.unread_in(text)), 1, text)
                self.assertEqual(self.unread_in(text)[0]["level"], "FAIL")
        # The citation itself is the first group only, never the invented pin "(b)(2)".
        self.assertEqual([c["text"] for c in lc.find_citations("§ 99-9-1 (b) (2)")], ["§ 99-9-1(b)"])

    def test_a_line_that_starts_with_a_marker_after_a_citation_is_unread(self):
        # A heading line followed by a quotation that opens with "(1)", or a citation that ends a hard-wrapped
        # line, must not have the next marker read as part of the pin or passed unseen.
        for text in ("O.C.G.A. § 99-9-1(a)\n(1) Upon the request of the person", "see § 99-9-1(a)\n(b) The court may",
                     "see § 99-9-1\n(a)\n(1) text"):
            with self.subTest(text=text):
                self.assertEqual(len(self.unread_in(text)), 1, text)

    def test_a_blank_line_ends_a_citation(self):
        # A new paragraph that opens with a marker is not part of the citation before it.
        self.assertEqual(self.levels("§ 99-9-1(a)\n\n(b) The court may order it."), [("§ 99-9-1(a)", "OK")])
        self.assertEqual(self.unread_in("§ 99-9-1(a)\n\n(b) The court may order it."), [])
        self.assertEqual(self.levels("§ 99-9-1\n\n(a) The court may order it."), [("§ 99-9-1", "WARN")])

    def test_a_spaced_hyphen_between_sections_is_unread(self):
        for text in ("O.C.G.A. § 99-9-1 -99-9-2", "O.C.G.A. § 99-9-1 - 99-9-2", "§ 99-9-1 – 99-9-2",
                     "§ 99-9-1 — 99-9-2", "§ 99-9-1(a) -99-9-2", "§ 99-9-1(a) - 99-9-2", "§ 99-9-1 -\n99-9-2"):
            with self.subTest(text=text):
                unread = self.unread_in(text)
                self.assertEqual(len(unread), 1, unread)  # reported once, not again as a bare section number
                self.assertIn("99-9-2", unread[0]["text"])

    def test_a_date_after_a_dash_is_not_a_second_section(self):
        for text in ("§ 99-9-2 - 2026-11-25", "§ 99-9-2(a) — 2026-11-25", "§ 99-9-2 - 03-03-2026 hearing"):
            with self.subTest(text=text):
                self.assertEqual(self.unread_in(text), [])

    def test_unicode_dashes_and_a_slash_make_a_range_or_list_too(self):
        for text in ("§ 99-9-1(a)‑(c)", "§ 99-9-1(a)‐(c)", "§ 99-9-1(a)−(c)", "§ 99-9-1(a)‒(c)",
                     "§ 99-9-1(a)/(b)", "§ 99-9-1(a) / (b)", "§ 99-9-1 ‑ 99-9-2", "§ 99-9-1(a)‑‑ 99-9-2",
                     "§ 99-9-1–99-9-2"):
            with self.subTest(text=text):
                unread = self.unread_in(text)
                self.assertEqual(len(unread), 1, (text, unread))

    def test_no_break_and_other_unicode_spaces_are_spaces(self):
        self.assertEqual(self.levels("§ 99-9-1 (a)"), [("§ 99-9-1(a)", "OK")])
        self.assertEqual(self.levels("§ 99-9-1 (a)"), [("§ 99-9-1(a)", "OK")])
        self.assertEqual(len(self.unread_in("§ 99-9-1(a) (b)")), 1)
        self.assertEqual(len(self.unread_in("§ 99-9-1(a) - 99-9-2")), 1)

    def test_decimal_sections_and_deep_pins(self):
        found = lc.find_citations("§ 12-3-4.5(a)(1)(B)(ii)")
        self.assertEqual((found[0]["section"], found[0]["pins"]), ("12-3-4.5", ("a", "1", "B", "ii")))

    def test_section_lists(self):
        self.assertEqual(self.levels("O.C.G.A. §§ 99-9-1(a) and 99-9-2"),
                         [("§ 99-9-1(a)", "OK"), ("§ 99-9-2", "OK")])
        self.assertEqual(self.levels("§§ 99-9-1(a), 99-9-8, and 99-9-2"),
                         [("§ 99-9-1(a)", "OK"), ("§ 99-9-8", "FAIL"), ("§ 99-9-2", "OK")])
        self.assertEqual(self.levels("§§ 99-9-1(a); 99-9-2 & 99-9-9"),
                         [("§ 99-9-1(a)", "OK"), ("§ 99-9-2", "OK"), ("§ 99-9-9", "FAIL")])

    def test_single_section_sign_does_not_swallow_a_following_citation(self):
        self.assertEqual(len(lc.find_citations("§ 99-9-1(a) and 99-9-2")), 1)

    def test_other_codes_are_not_read(self):
        self.assertEqual(lc.find_citations("18 U.S.C. § 1001 and 42 U.S.C. § 1983(a)"), [])

    def test_the_word_section_is_not_read_as_a_citation(self):
        # Known limit, stated in the skill: write citations with the section symbol.
        self.assertEqual(lc.find_citations("Section 99-9-1(a) applies"), [])

    def test_unread_forms_fail_instead_of_passing_unseen(self):
        # A draft whose only citations are in forms the reader skips must not come back clean.
        for text in ("Section 99-9-1(a) applies", "Code Section 99-9-8 applies", "OCGA 99-9-2 applies",
                     "O.C.G.A. Section 99-9-1(a) applies"):
            with self.subTest(text=text):
                results = lc.check_citations(text, citation_rows(), TODAY)
                self.assertEqual(len(results), 1, results)
                self.assertEqual(results[0]["level"], "FAIL")
                self.assertTrue(results[0]["unread"])
                self.assertIn("UNREAD", results[0]["message"])

    def test_second_end_of_a_range_is_unread(self):
        results = lc.check_citations("§§ 99-9-1(a) through 99-9-2", citation_rows(), TODAY)
        self.assertEqual([(r["text"], r["level"]) for r in results],
                         [("§ 99-9-1(a)", "OK"), ("99-9-2", "FAIL")])

    def test_subsection_ranges_and_lists_are_unread(self):
        # Only the first part of these would be judged, so the rest must not pass unseen.
        for text in ("O.C.G.A. § 99-9-1(a)-(z)", "§ 99-9-1(a)–(c)", "§ 99-9-1(a) — (c)",
                     "§ 99-9-1(a) through (c)", "§ 99-9-1(a) thru (c)", "§ 99-9-1(a) to (c)",
                     "§ 99-9-1(a) and (b)", "§ 99-9-1(a), (b)", "§ 99-9-1(a); (b)", "§ 99-9-1(a) & (b)",
                     "§ 99-9-1(a) or (b)", "§ 99-9-1(b)(2)-(4)", "§§ 99-9-1(a) and 99-9-2(b)-(d)"):
            with self.subTest(text=text):
                results = lc.check_citations(text, citation_rows(), TODAY)
                unread = [r for r in results if r.get("unread")]
                self.assertEqual(len(unread), 1, results)
                self.assertEqual(unread[0]["level"], "FAIL")
                self.assertIn("UNREAD", unread[0]["message"])

    def test_the_unread_range_shows_what_was_written(self):
        results = lc.check_citations("see O.C.G.A. § 99-9-1(a)-(z) here", citation_rows(), TODAY)
        unread = [r for r in results if r.get("unread")]
        self.assertEqual((unread[0]["text"], unread[0]["section"], unread[0]["line"]),
                         ("O.C.G.A. § 99-9-1(a)-(z)", "99-9-1", 1))

    def test_hyphen_joined_second_section_is_unread(self):
        for text in ("O.C.G.A. § 99-9-1-99-9-2", "O.C.G.A. § 99-9-1(a)-99-9-2"):
            with self.subTest(text=text):
                unread = [r for r in lc.check_citations(text, citation_rows(), TODAY) if r.get("unread")]
                self.assertEqual(len(unread), 1)
                self.assertIn("99-9-2", unread[0]["text"])

    def test_hyphen_chains_of_sections_are_unread_in_every_form(self):
        # The reader refused any section-shaped number that touched a hyphen, so only a clean two-section
        # range written with a § symbol was caught. A third or later section, or a chain with no § symbol
        # ("17-4-20-17-4-25", "Section 17-4-20-17-4-25"), passed unseen or was judged on its first part.
        for text, last in (
            ("§ 99-9-1-99-9-2-99-9-3", "99-9-3"),
            ("§§ 99-9-1-99-9-2-99-9-3", "99-9-3"),
            ("O.C.G.A. § 99-9-1(a)-99-9-2-99-9-3", "99-9-3"),
            ("§ 99-9-1-99-9-2-99-9-3-99-9-4", "99-9-4"),
            ("§ 99-9-1 - 99-9-2 - 99-9-3", "99-9-3"),
            ("§ 99-9-1 ‑ 99-9-2 ‑ 99-9-3", "99-9-3"),
            ("§ 99-9-1 -99-9-2 -99-9-3", "99-9-3"),
            ("§ 99-9-1-99-9-2-30", "99-9-2"),
            ("§ 99-9-1-99-9-2.1", "99-9-2.1"),
            ("99-9-1-99-9-2", "99-9-2"),
            ("Section 99-9-1-99-9-2", "99-9-2"),
            ("Section 99-9-1-99-9-2-99-9-3", "99-9-3"),
            ("OCGA 99-9-1-99-9-2", "99-9-2"),
            ("O.C.G.A. 99-9-1 - 99-9-2", "99-9-2"),
            ("99-9-1 -99-9-2 -99-9-3", "99-9-3"),
            ("99-9-1.1-99-9-2.2", "99-9-2.2"),
            ("99-9-1\n-99-9-2", "99-9-2"),
        ):
            with self.subTest(text=text):
                unread = self.unread_in(text)
                self.assertEqual(len(unread), 1, (text, unread))  # one finding, not one per section number
                self.assertEqual(unread[0]["level"], "FAIL")
                self.assertTrue(unread[0]["text"].endswith(last), (text, unread[0]["text"]))

    def test_hyphen_chain_of_sections_fails_the_cli_check(self):
        root = self.ledger(list(citation_rows().values()))
        for text in ("Section 99-9-1-99-9-2", "99-9-1-99-9-2-99-9-3", "§ 99-9-1(a)-99-9-2-99-9-3"):
            with self.subTest(text=text):
                code, out = run(*self.argv(root, "cite-check", "-"), stdin=text)
                self.assertEqual(code, 1, out)
                self.assertIn("UNREAD", out)

    def test_hyphenated_numbers_that_are_not_two_sections_are_left_alone(self):
        # The chain rule needs a second section-shaped number after the dash; it is not a hyphen ban.
        for text in ("Call 404-555-1234 about it.", "Filed 2026-11-25-0500.", "Bates 12-34-56-78 and 03-03-2026.",
                     "§ 99-9-2 - 03-03-2026 hearing", "§ 99-9-2(a) — 2026-11-25"):
            with self.subTest(text=text):
                self.assertEqual(self.unread_in(text), [])

    def test_prose_after_a_citation_is_not_a_continuation(self):
        for text in ("§ 99-9-1(a) and the court agreed", "§ 99-9-1(a), which the officer read",
                     "§ 99-9-1(a) (2024)", "§ 99-9-1(a) (see below)", "§ 99-9-1(a) to the jury",
                     "§ 99-9-1(a)(1) - the next point",
                     "§§ 99-9-1(a) and 99-9-2"):
            with self.subTest(text=text):
                self.assertFalse(any(r.get("unread") for r in lc.check_citations(text, citation_rows(), TODAY)))

    def test_range_unread_is_reported_once_per_wording(self):
        text = "§ 99-9-1(a)-(z) first.\n§ 99-9-1(a)-(z) again."
        unread = [r for r in lc.check_citations(text, citation_rows(), TODAY) if r.get("unread")]
        self.assertEqual(len(unread), 1)
        self.assertEqual(unread[0]["line"], 1)

    def test_read_citations_are_not_also_reported_unread(self):
        for text in ("O.C.G.A. § 99-9-1(a)", "§§ 99-9-1(a), 99-9-2 and 99-9-8", "see § 12-3-4.5(a)."):
            with self.subTest(text=text):
                self.assertFalse(any(r.get("unread") for r in lc.check_citations(text, citation_rows(), TODAY)))

    def test_dates_phones_case_numbers_and_pages_are_not_section_shaped(self):
        text = "Filed 2026-11-25, call 706-555-1234, case 21-CR-123, pages 1462 to 1466, Ga. L. 2024, p. 1052."
        self.assertEqual(lc.check_citations(text, citation_rows(), TODAY), [])

    def test_unread_findings_are_deduplicated_and_ordered_by_line(self):
        text = "Section 99-9-8 first.\n§ 99-9-1(a) read.\nSection 99-9-8 again, and Section 99-9-2."
        results = lc.check_citations(text, citation_rows(), TODAY)
        self.assertEqual([(r["line"], r["text"]) for r in results],
                         [(1, "99-9-8"), (2, "§ 99-9-1(a)"), (3, "99-9-2")])

    def test_ranges_are_not_expanded(self):
        found = lc.find_citations("§ 99-9-1(a)-(c)")
        self.assertEqual([(c["section"], c["pins"]) for c in found], [("99-9-1", ("a",))])

    def test_duplicates_collapse_and_lines_are_reported(self):
        text = "first line\n\nsee § 99-9-1(a) here\nand again § 99-9-1(a)\n"
        results = lc.check_citations(text, citation_rows(), TODAY)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["line"], 3)

    def test_cli_exit_codes(self):
        root = self.ledger(list(citation_rows().values()))
        draft = self.tmp / "draft.txt"
        cases = (
            ("O.C.G.A. § 99-9-1(a) supports this.", [], 0),
            ("O.C.G.A. § 99-9-8 is not held.", [], 1),
            ("O.C.G.A. § 99-9-1 is cited without a pin.", [], 0),
            ("O.C.G.A. § 99-9-1 is cited without a pin.", ["--strict"], 1),
            ("No citations here.", [], 0),
            ("Section 99-9-1(a) applies.", [], 1),
            ("§§ 99-9-1(a) through 99-9-2 apply.", [], 1),
            ("O.C.G.A. § 99-9-1(a)-(z) applies.", [], 1),
            ("O.C.G.A. § 99-9-1(a) and (b) apply.", [], 1),
        )
        for text, extra, want in cases:
            with self.subTest(text=text, extra=extra):
                draft.write_text(text, encoding="utf-8")
                code, out = run(*self.argv(root, "cite-check", str(draft), *extra))
                self.assertEqual(code, want, out)

    def test_cli_summary_and_standard_input(self):
        root = self.ledger(list(citation_rows().values()))
        code, out = run(*self.argv(root, "cite-check", "-"), stdin="§ 99-9-1 and § 99-9-8")
        self.assertEqual(code, 1)
        self.assertIn("WARN line 1: § 99-9-1", out)
        self.assertIn("FAIL line 1: § 99-9-8", out)
        self.assertIn("2 citation(s), 1 FAIL, 1 WARN", out)

    def test_cli_summary_counts_unread_separately(self):
        root = self.ledger(list(citation_rows().values()))
        code, out = run(*self.argv(root, "cite-check", "-"), stdin="Section 99-9-1(a) and § 99-9-2")
        self.assertEqual(code, 1)
        self.assertIn("FAIL line 1: 99-9-1: UNREAD", out)
        self.assertIn("1 citation(s), 1 unread, 1 FAIL, 0 WARN", out)

    def test_cli_summary_counts_a_range_as_unread(self):
        root = self.ledger(list(citation_rows().values()))
        code, out = run(*self.argv(root, "cite-check", "-"), stdin="O.C.G.A. § 99-9-1(a)-(z)")
        self.assertEqual(code, 1)
        self.assertIn("FAIL line 1: O.C.G.A. § 99-9-1(a)-(z): UNREAD", out)
        self.assertIn("1 citation(s), 1 unread, 1 FAIL, 0 WARN", out)

    def test_cli_unreadable_input_and_ledger(self):
        root = self.ledger(list(citation_rows().values()))
        self.assertEqual(run(*self.argv(root, "cite-check", str(self.tmp / "missing.txt")))[0], 2)
        self.assertEqual(run(*self.argv(self.tmp / "nowhere", "cite-check", "-"), stdin="x")[0], 2)

    def test_cli_binary_input_is_an_input_error_not_a_crash(self):
        # A Word or PDF file handed over by mistake is not UTF-8 text.
        root = self.ledger(list(citation_rows().values()))
        blob = self.tmp / "draft.docx"
        blob.write_bytes(b"PK\x03\x04\xff\xfe\x00not text")
        for argv in (("cite-check", str(blob)), ("quote-check", "99-9-1", "--file", str(blob))):
            with self.subTest(argv=argv):
                code, out = run(*self.argv(root, *argv))
                self.assertEqual(code, 2, out)
                self.assertIn("cannot read input", out)


# --------------------------------------------------------------------------- quote-check

class TestQuoteCheck(LedgerCase):
    def row(self) -> dict:
        return sealed(cc_row(excerpts=[
            ex("(a)", "The officer’s duty is to read the whole notice aloud."),
            ex("(b)(2)", "A separate passage that sits under a sub-paragraph."),
            ex("(e) sentence 2", "Second sentence of subsection e, written for the test."),
            ex("(e) sentence 3", "Third sentence of subsection e, written for the test."),
        ]))

    def test_straight_apostrophe_matches_curly_text(self):
        ok, message = lc.check_quote(self.row(), "The officer's duty is to read", None)
        self.assertTrue(ok, message)
        self.assertIn("(a)", message)

    def test_whole_and_partial_passages(self):
        self.assertTrue(lc.check_quote(self.row(), "duty is to read the whole notice aloud.", "(a)")[0])
        self.assertTrue(lc.check_quote(self.row(), "  The  officer's duty\nis to read the whole  notice aloud. ", None)[0])

    def test_order_matters(self):
        self.assertFalse(lc.check_quote(self.row(), "notice aloud read the whole duty is to", None)[0])

    def test_text_that_is_not_in_the_row_fails(self):
        ok, message = lc.check_quote(self.row(), "A passage that appears nowhere in this row at all.", None)
        self.assertFalse(ok)
        self.assertIn("not a contiguous part", message)

    def test_too_short_and_ellipsis_fail(self):
        self.assertIn("too short", lc.check_quote(self.row(), "The officer", None)[1])
        self.assertIn("ellipsis", lc.check_quote(self.row(), "The officer's duty ... whole notice", None)[1])

    def test_lead_row_fails(self):
        ok, message = lc.check_quote(lead_row(), "A passage long enough to be checked.", None)
        self.assertFalse(ok)
        self.assertIn("LEAD row", message)

    def test_pins(self):
        row = self.row()
        self.assertTrue(lc.check_quote(row, "A separate passage that sits under", "(b)(2)")[0])
        ok, message = lc.check_quote(row, "A separate passage that sits under", "(a)")
        self.assertFalse(ok)
        self.assertIn("not in the pin you cited", message)
        self.assertFalse(lc.check_quote(row, "A separate passage that sits under", "(b)")[0])

    def test_sentence_pins(self):
        row = self.row()
        self.assertTrue(lc.check_quote(row, "Second sentence of subsection e", "(e) sentence 2")[0])
        self.assertTrue(lc.check_quote(row, "Second sentence of subsection e", "(e)")[0])
        self.assertFalse(lc.check_quote(row, "Second sentence of subsection e", "(e) sentence 3")[0])

    def test_a_qualifier_after_the_pin_is_compared_exactly_not_by_keyword(self):
        # Only a lowercase "sentence" in the cited pin used to make the qualifier count, so "(e) Sentence 3"
        # or "(e) sent. 3" fell back to the base pin (e) and accepted a quotation from sentence 2.
        row = self.row()
        quoted = "Second sentence of subsection e"
        for pin in ("(e) sentence 2", "(e) Sentence 2", "(e) SENTENCE 2", "(e)  sentence   2", "(e)\tSentence 2"):
            with self.subTest(pin=pin):
                self.assertTrue(lc.check_quote(row, quoted, pin)[0], pin)
        for pin in ("(e) sentence 3", "(e) Sentence 3", "(e) SENTENCE 3", "(e) sent. 3", "(e) 3rd sentence",
                    "(e) sentence", "(e) second sentence", "(e) lead-in", "(E) sentence 2", "(E)"):
            with self.subTest(pin=pin):
                self.assertFalse(lc.check_quote(row, quoted, pin)[0], pin)
        self.assertIn("not in the pin you cited", lc.check_quote(row, quoted, "(e) Sentence 3")[1])

    def test_a_qualifier_other_than_sentence_does_not_fall_back_to_the_base_pin(self):
        row = sealed(cc_row(excerpts=[
            ex("(f)(1) proviso", "The proviso of paragraph one, written for the test."),
            ex("(f)(1) sentence 1", "The first sentence of paragraph one, written for the test."),
            ex("full text", "The whole section in one excerpt, written for the test."),
        ]))
        self.assertTrue(lc.check_quote(row, "The proviso of paragraph one", "(f)(1) proviso")[0])
        self.assertTrue(lc.check_quote(row, "The proviso of paragraph one", "(f)(1)")[0])
        self.assertFalse(lc.check_quote(row, "The first sentence of paragraph one", "(f)(1) proviso")[0])
        self.assertFalse(lc.check_quote(row, "The proviso of paragraph one", "(f)(1) Sentence 1")[0])
        self.assertTrue(lc.check_quote(row, "The whole section in one excerpt", "full text")[0])
        self.assertTrue(lc.check_quote(row, "The whole section in one excerpt", "Full Text")[0])
        self.assertFalse(lc.check_quote(row, "The whole section in one excerpt", "")[0])
        self.assertFalse(lc.check_quote(row, "The proviso of paragraph one", "proviso")[0])

    def test_cli(self):
        root = self.ledger([self.row()])
        base = self.argv(root, "quote-check", "99-9-1")
        self.assertEqual(run(*base, "--text", "The officer's duty is to read")[0], 0)
        self.assertEqual(run(*base, "--text", "The officer's duty is to read", "--pin", "(b)(2)")[0], 1)
        self.assertEqual(run(*self.argv(root, "quote-check", "99-9-8", "--text", "x" * 30))[0], 1)
        self.assertEqual(run(*base, "--text", "")[0], 2)
        quote_file = self.tmp / "quote.txt"
        quote_file.write_text("duty is to read the whole notice aloud.", encoding="utf-8")
        self.assertEqual(run(*base, "--file", str(quote_file))[0], 0)
        self.assertEqual(run(*base, "--file", str(self.tmp / "missing.txt"))[0], 2)


# --------------------------------------------------------------------------- verify-capture

class TestVerifyCapture(LedgerCase):
    def row(self, *quotes: str) -> dict:
        return sealed(cc_row(excerpts=[ex(f"({chr(97 + i)})", q) for i, q in enumerate(quotes)]))

    def test_markdown_anchors_and_links_are_stripped(self):
        page = ("# 99-9-1\n\nThe quick brown fox jumps over [the lazy dog](https://example.test/dog). "
                "[#](https://georgiacommons.org/code/99-9-1#a)\n")
        results, problem = lc.verify_capture(self.row(FOX), page)
        self.assertEqual((results, problem), ([("(a)", True)], None))

    def test_html_entities_and_quote_styles(self):
        row = self.row("Fish & chips, said the officer’s lawyer, are served here.")
        page = "99-9-1 Fish &amp; chips, said the officer's lawyer, are served here."
        self.assertEqual(lc.verify_capture(row, page)[0], [("(a)", True)])

    def test_one_missing_excerpt_is_reported_by_pin(self):
        row = self.row(FOX, "A passage that the saved page never printed.")
        results, _ = lc.verify_capture(row, f"99-9-1 {FOX}")
        self.assertEqual(results, [("(a)", True), ("(b)", False)])

    def test_changed_quote_is_not_found(self):
        results, _ = lc.verify_capture(self.row(FOX.replace("quick", "slow")), f"99-9-1 {FOX}")
        self.assertEqual(results, [("(a)", False)])

    def test_wrong_page_is_a_problem(self):
        results, problem = lc.verify_capture(self.row(FOX), f"98-8-8 {FOX}")
        self.assertEqual(results, [])
        self.assertIn("never mentions section 99-9-1", problem)

    def test_lead_row_is_a_problem(self):
        self.assertIn("no excerpts", lc.verify_capture(lead_row(), "99-9-9")[1])

    def test_cli(self):
        root = self.ledger([self.row(FOX, "A passage that the saved page never printed.")])
        page = self.tmp / "page.md"
        page.write_text(f"99-9-1 {FOX}", encoding="utf-8")
        code, out = run(*self.argv(root, "verify-capture", "99-9-1", str(page)))
        self.assertEqual(code, 1)
        self.assertIn("FAIL 99-9-1 (b)", out)
        self.assertIn("1 of 2 excerpt(s) found verbatim", out)
        root = self.ledger([self.row(FOX)], name="ok")
        code, out = run(*self.argv(root, "verify-capture", "99-9-1", str(page)))
        self.assertEqual(code, 0, out)
        self.assertEqual(run(*self.argv(root, "verify-capture", "99-9-1", str(self.tmp / "gone.md")))[0], 2)
        self.assertEqual(run(*self.argv(root, "verify-capture", "99-9-8", str(page)))[0], 1)
        wrong = self.tmp / "wrong.md"
        wrong.write_text(f"98-8-8 {FOX}", encoding="utf-8")
        self.assertEqual(run(*self.argv(root, "verify-capture", "99-9-1", str(wrong)))[0], 1)


# --------------------------------------------------------------------------- export

REQUIRED_RECORD_FIELDS = ("id", "key", "kind", "citation", "jurisdiction", "proposition", "tag",
                          "source_url", "verified_on", "revalidate_by", "trust_tier", "modules")


class TestExport(LedgerCase):
    def rows(self) -> dict:
        built = (
            sealed(cc_row("99-9-1", excerpts=[ex("(a)"), ex("(e) sentence 2", f"{FOX} again.")])),
            lead_row("99-9-9"),
            verified_row("99-9-2", applies_by="offense_date"),
        )
        return {row["section"]: row for row in built}

    def by_id(self, records: list[dict]) -> dict:
        return {record["id"]: record for record in records}

    def test_every_record_has_the_required_fields(self):
        records = lc.export_records(self.rows())
        self.assertEqual(len(records), 4)
        for record in records:
            with self.subTest(id=record["id"]):
                for field in REQUIRED_RECORD_FIELDS:
                    self.assertIn(field, record)
                self.assertEqual((record["kind"], record["jurisdiction"]), ("statute", "GA"))

    def test_ids_keys_and_citations(self):
        records = self.by_id(lc.export_records(self.rows()))
        self.assertEqual(sorted(records), ["GA-STAT-99-9-1-a", "GA-STAT-99-9-1-e-sentence-2",
                                           "GA-STAT-99-9-2-a", "GA-STAT-99-9-9-lead"])
        sentence = records["GA-STAT-99-9-1-e-sentence-2"]
        self.assertEqual(sentence["key"], "ga-99-9-1-e-sentence-2")
        self.assertEqual(sentence["citation"], "O.C.G.A. § 99-9-1(e)")
        self.assertEqual(sentence["pin"], "(e) sentence 2")

    def test_status_maps_to_tag_and_trust(self):
        records = self.by_id(lc.export_records(self.rows()))
        self.assertEqual((records["GA-STAT-99-9-1-a"]["tag"], records["GA-STAT-99-9-1-a"]["trust_tier"]),
                         ("A", "candidate"))
        self.assertEqual((records["GA-STAT-99-9-9-lead"]["tag"], records["GA-STAT-99-9-9-lead"]["trust_tier"]),
                         ("U", "candidate"))
        self.assertEqual((records["GA-STAT-99-9-2-a"]["tag"], records["GA-STAT-99-9-2-a"]["trust_tier"]),
                         ("V", "reviewed"))

    def test_applies_by_is_defaulted_unless_a_person_set_it(self):
        records = self.by_id(lc.export_records(self.rows()))
        defaulted = records["GA-STAT-99-9-1-a"]
        self.assertEqual(defaulted["applies_by"], "per_act_clause")
        self.assertTrue(defaulted["applies_by_defaulted"])
        chosen = records["GA-STAT-99-9-2-a"]
        self.assertEqual(chosen["applies_by"], "offense_date")
        self.assertNotIn("applies_by_defaulted", chosen)

    def test_lead_record_carries_the_reason_and_no_quotation(self):
        lead = self.by_id(lc.export_records(self.rows()))["GA-STAT-99-9-9-lead"]
        self.assertEqual(lead["proposition"], self.rows()["99-9-9"]["lead_reason"])
        self.assertIsNone(lead["pin"])
        self.assertEqual(lead["source_url"], SUMMARY + "x.pdf")
        self.assertNotIn("quote", lead)
        self.assertEqual(lead["ledger_status"], "LEAD")

    def test_verified_record_points_at_the_official_page(self):
        record = self.by_id(lc.export_records(self.rows()))["GA-STAT-99-9-2-a"]
        self.assertEqual(record["source_url"], record["official_page_url"])
        self.assertEqual(record["verified_on"], TODAY_S)
        self.assertEqual(record["ledger_in_force_as_of"], TODAY_S)

    def test_quote_and_hash_travel_together(self):
        record = self.by_id(lc.export_records(self.rows()))["GA-STAT-99-9-1-a"]
        self.assertEqual(record["quote"], FOX)
        self.assertEqual(record["quote_sha256"], lc.quote_hash(FOX))
        self.assertEqual(record["ledger_later_acts_check"], "partial")

    def test_colliding_keys_are_refused(self):
        rows = {"99-9-1": sealed(cc_row(excerpts=[ex("(A)"), ex("(a)", f"{FOX} again.")]))}
        with self.assertRaises(ValueError):
            lc.export_records(rows)

    def test_cli_writes_one_object_per_line_under_a_comment(self):
        root = self.ledger(list(self.rows().values()))
        out_file = self.tmp / "records.jsonl"
        code, out = run(*self.argv(root, "export", "--out", str(out_file)))
        self.assertEqual(code, 0, out)
        lines = out_file.read_text(encoding="utf-8").splitlines()
        self.assertTrue(lines[0].startswith("//"))
        self.assertIn("applies_by is per_act_clause where a person has not set it", lines[0])
        self.assertEqual(len([json.loads(line) for line in lines[1:]]), 4)

    def test_cli_standard_output_and_collision(self):
        root = self.ledger(list(self.rows().values()))
        code, out = run(*self.argv(root, "export"))
        self.assertEqual(code, 0)
        self.assertEqual(len(out.splitlines()), 5)
        clash = self.ledger([sealed(cc_row(excerpts=[ex("(A)"), ex("(a)", f"{FOX} again.")]))], name="clash")
        code, out = run(*self.argv(clash, "export"))
        self.assertEqual(code, 1)
        self.assertIn("export failed", out)


# --------------------------------------------------------------------------- command line

# --------------------------------------------------------------------------- seal gate

class TestSealGate(LedgerCase):
    """Commands that hand out quoted statute text refuse a ledger whose seals do not match."""

    QUOTE = "The officer shall wait ten days before filing the notice."

    def row(self, tamper: bool = False, seal: bool = True) -> dict:
        row = cc_row(excerpts=[ex("(a)", self.QUOTE)])
        if seal:
            row = sealed(row)
        if tamper:
            row["excerpts"][0]["quote"] = self.QUOTE.replace("ten", "twenty")
        return row

    def quoted_commands(self):
        return (("quote-check", "99-9-1", "--text", "The officer shall wait twenty days before"),
                ("render", "99-9-1"), ("render",), ("export",))

    def test_changed_quote_is_refused(self):
        root = self.ledger([self.row(tamper=True)])
        for argv in self.quoted_commands():
            with self.subTest(argv=argv):
                code, out = run(*self.argv(root, *argv))
                self.assertEqual(code, 2, out)
                self.assertIn("99-9-1 (a): quote_sha256 does not match the quote", out)
                self.assertIn("refusing to use quoted text", out)
                self.assertNotIn("twenty", out)  # the altered wording is never handed out

    def test_unsealed_quote_is_refused(self):
        root = self.ledger([self.row(seal=False)])
        for argv in self.quoted_commands():
            with self.subTest(argv=argv):
                code, out = run(*self.argv(root, *argv))
                self.assertEqual(code, 2, out)
                self.assertIn("quote is not sealed", out)

    def test_refused_export_writes_nothing(self):
        root = self.ledger([self.row(tamper=True)])
        out_file = self.tmp / "records.jsonl"
        self.assertEqual(run(*self.argv(root, "export", "--out", str(out_file)))[0], 2)
        self.assertFalse(out_file.exists())

    def test_intact_ledger_is_unaffected(self):
        root = self.ledger([self.row()])
        self.assertEqual(run(*self.argv(root, "quote-check", "99-9-1", "--text", "The officer shall wait ten days"))[0], 0)
        self.assertEqual(run(*self.argv(root, "render", "99-9-1"))[0], 0)
        self.assertEqual(run(*self.argv(root, "export"))[0], 0)

    def test_commands_that_do_not_quote_text_still_run(self):
        root = self.ledger([self.row(tamper=True)])
        self.assertEqual(run(*self.argv(root, "banner"))[0], 0)
        draft = self.tmp / "draft.txt"
        draft.write_text("O.C.G.A. § 99-9-1(a)", encoding="utf-8")
        self.assertEqual(run(*self.argv(root, "cite-check", str(draft)))[0], 0)
        # validate reports the change; seal refuses it without --reseal.
        self.assertEqual(run(*self.argv(root, "validate"))[0], 1)
        self.assertEqual(run(*self.argv(root, "seal"))[0], 1)

    def test_reseal_lifts_the_refusal(self):
        root = self.ledger([self.row(tamper=True)])
        self.assertEqual(run(*self.argv(root, "seal", "--reseal", "99-9-1"))[0], 0)
        self.assertEqual(run(*self.argv(root, "render", "99-9-1"))[0], 0)

    def test_malformed_excerpts_are_skipped_by_the_seal_check(self):
        self.assertEqual(lc.seal_errors({"x": {"excerpts": ["junk", None, {"pin": "(a)"}]}}), [])
        self.assertEqual(lc.seal_errors({"x": {"excerpts": "junk"}}), [])
        self.assertEqual(lc.seal_errors({"x": {}}), [])


class TestCli(LedgerCase):
    def test_validate(self):
        root = self.ledger([sealed(cc_row()), lead_row()])
        code, out = run(*self.argv(root, "validate"))
        self.assertEqual(code, 0, out)
        self.assertIn("OK (2 rows: 0 VERIFIED, 1 CONFIRMED-CHECK, 1 LEAD)", out)

    def test_validate_reports_errors_and_unsealed_option(self):
        root = self.ledger([cc_row()])
        code, out = run(*self.argv(root, "validate"))
        self.assertEqual(code, 1)
        self.assertIn("1 error(s)", out)
        self.assertIn("no quote_sha256", out)
        self.assertEqual(run(*self.argv(root, "validate", "--allow-unsealed"))[0], 0)

    def test_validate_prints_warnings(self):
        root = self.ledger([sealed(cc_row(retrieved_on="2026-01-01", revalidate_by="2026-06-01"))])
        code, out = run(*self.argv(root, "validate"))
        self.assertEqual(code, 0)
        self.assertIn("warning:", out)

    def test_seal_command(self):
        root = self.ledger([cc_row()])
        code, out = run(*self.argv(root, "seal"))
        self.assertEqual(code, 0)
        self.assertIn("1 excerpt(s) changed, 0 error(s)", out)
        self.assertEqual(run(*self.argv(root, "validate"))[0], 0)

    def test_seal_command_refuses_a_changed_quote(self):
        root = self.ledger([sealed(cc_row())])
        path = root / "sections" / "99-9-1.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["excerpts"][0]["quote"] += " Edited."
        path.write_text(lc.dump_row(data), encoding="utf-8")
        code, out = run(*self.argv(root, "seal"))
        self.assertEqual(code, 1)
        self.assertIn("seal --reseal 99-9-1", out)
        self.assertEqual(run(*self.argv(root, "seal", "--reseal", "99-9-1"))[0], 0)

    def test_banner(self):
        root = self.ledger([sealed(cc_row()), lead_row()])
        code, out = run(*self.argv(root, "banner"))
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("LAW AS OF 2026-11-25"))
        code, out = run(*self.argv(root, "banner", "99-9-9"))
        self.assertTrue(out.startswith("LAW AS OF: none"))
        code, out = run(*self.argv(root, "banner", "99-9-1", "99-9-8"))
        self.assertEqual(code, 1)
        self.assertIn("not in the ledger: 99-9-8", out)

    def test_render(self):
        root = self.ledger([sealed(cc_row()), lead_row()])
        code, out = run(*self.argv(root, "render"))
        self.assertEqual(code, 0)
        self.assertIn("99-9-1", out.split("\n\n", 1)[1])
        code, out = run(*self.argv(root, "render", "99-9-1", "99-9-9"))
        self.assertEqual(code, 0)
        self.assertIn("NOT CITABLE (LEAD)", out)
        self.assertIn(FOX, out)
        self.assertEqual(run(*self.argv(root, "render", "99-9-8"))[0], 1)

    def test_missing_ledger_is_an_input_error(self):
        nowhere = self.tmp / "nowhere"
        for command in ("banner", "render", "export"):
            with self.subTest(command=command):
                self.assertEqual(run(*self.argv(nowhere, command))[0], 2)
        self.assertEqual(run(*self.argv(nowhere, "validate"))[0], 1)

    def test_bad_today_is_a_usage_error_not_a_finding(self):
        # Exit 1 means "findings"; a bad argument must exit 2 like every other usage error.
        root = self.ledger([sealed(cc_row())])
        for bad in ("2026-13-45", "2026-99-99", "tomorrow", "2026-11-5", ""):
            with self.subTest(today=bad):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as raised:
                    lc.main(["--ledger", str(root), "--today", bad, "banner"])
                self.assertEqual(raised.exception.code, 2)
                self.assertIn("--today", stderr.getvalue())
                self.assertIn("YYYY-MM-DD", stderr.getvalue())

    def test_export_to_an_unwritable_path_is_an_input_error(self):
        root = self.ledger([sealed(cc_row())])
        code, out = run(*self.argv(root, "export", "--out", str(self.tmp)))  # a directory
        self.assertEqual(code, 2)
        self.assertIn("cannot write", out)

    def test_usage_errors_exit_2(self):
        for argv in ([], ["nonsense"]):
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    lc.main(argv)
                self.assertEqual(raised.exception.code, 2)


# --------------------------------------------------------------------------- the shipped ledger

class TestRealLedger(Base):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.load_errors = lc.load_rows(lc.DEFAULT_LEDGER)

    def test_ledger_loads_and_validates(self):
        self.assertEqual(self.load_errors, [])
        errs, _ = lc.validate_ledger(lc.DEFAULT_LEDGER, TODAY)
        self.assertEqual(errs, [])

    def test_first_slice_sections_are_present(self):
        self.assertEqual(sorted(set(EXPECTED_SECTIONS) - set(self.rows)), [])

    def test_every_lead_section_fails_cite_check(self):
        leads = [stem for stem, row in self.rows.items() if row["status"] == "LEAD"]
        self.assertTrue(leads)
        for stem in leads:
            with self.subTest(section=stem):
                results = lc.check_citations(f"O.C.G.A. § {stem}", self.rows, TODAY)
                self.assertEqual([r["level"] for r in results], ["FAIL"])

    def test_every_retrieved_excerpt_can_be_cited_and_quoted(self):
        for stem, row in self.rows.items():
            if row["status"] == "LEAD":
                continue
            for excerpt in row["excerpts"]:
                with self.subTest(section=stem, pin=excerpt["pin"]):
                    base = "".join(f"({g})" for g in lc.pin_groups(excerpt["pin"]))
                    cites = lc.check_citations(f"O.C.G.A. § {stem}{base}", self.rows, TODAY)
                    self.assertNotIn("FAIL", [c["level"] for c in cites])
                    if len(lc.normalize_quote(excerpt["quote"])) >= lc.MIN_QUOTE_CHARS:
                        self.assertTrue(lc.check_quote(row, excerpt["quote"], excerpt["pin"])[0])

    def test_render_shows_every_rows_notes(self):
        # The notes hold cautions a drafting agent must see (for example, a section with no standing language).
        for stem, row in self.rows.items():
            with self.subTest(section=stem):
                self.assertIn(row["notes"], lc.render_row(row))

    def test_export_has_one_record_per_excerpt_and_per_lead(self):
        records = lc.export_records(self.rows)
        expected = sum(1 if row["status"] == "LEAD" else len(row["excerpts"]) for row in self.rows.values())
        self.assertEqual(len(records), expected)
        for record in records:
            if record["ledger_status"] == "LEAD":
                self.assertEqual(record["tag"], "U")
                self.assertNotIn("quote", record)
            else:
                self.assertIn(record["tag"], ("A", "V"))
                self.assertEqual(record["quote_sha256"], lc.quote_hash(record["quote"]))

    def test_banner_names_a_date(self):
        text = lc.build_banner(list(self.rows.values()), TODAY)
        self.assertTrue(text.startswith("LAW AS OF "), text)
        self.assertNotIn("LAW AS OF: none", text)


if __name__ == "__main__":
    unittest.main()
