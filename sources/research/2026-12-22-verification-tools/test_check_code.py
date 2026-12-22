"""Tests for check_code.py. CI does not run this file; run it by hand:

  python3 -m unittest sources/research/2026-12-22-verification-tools/test_check_code.py
"""
import importlib.util, pathlib, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_code", HERE / "check_code.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

TEXT = "The court shall not revoke the probation of any person who asks for a hearing."


def run(quotation):
    with tempfile.TemporaryDirectory() as d:
        pathlib.Path(d, "a.md").write_text(f'O.C.G.A. § 1-1-1 says "{quotation}" here.', encoding="utf-8")
        return cc.quotes(d, {"1-1-1": [{"text": TEXT}]})


class Quotes(unittest.TestCase):
    def test_unbroken_quotation_is_exact(self):
        self.assertEqual(run("shall not revoke the probation of any person who asks"), (1, [], 0))

    def test_omitted_word_is_reported_as_different(self):
        # Detects counting a quotation as exact when it drops "not" from the section.
        exact, near, unplaced = run("the court shall revoke the probation of any person who asks")
        self.assertEqual((exact, len(near), unplaced), (0, 1, 0))

    def test_unrelated_quotation_is_not_placed(self):
        self.assertEqual(run("nothing in this sentence appears anywhere inside that section"), (0, [], 1))


class Cites(unittest.TestCase):
    CODE = {"16-5-2": [{"status": "active"}]}

    def found(self, line):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d, "a.md").write_text(line, encoding="utf-8")
            return {k: sorted(v) for k, v in cc.cites(d, self.CODE, []).items()}

    def test_section_in_a_table_without_a_marker_is_counted(self):
        # Detects skipping a real section because its line has no "§" or "O.C.G.A.".
        self.assertEqual(self.found("| Aggravated assault | 16-5-2 |"), {"active": ["16-5-2"]})

    def test_dates_are_not_counted(self):
        self.assertEqual(self.found("O.C.G.A. ledger example: checked 03-03-26"), {})
        self.assertEqual(self.found("Checked 12-3-26 by phone"), {})

    def test_unknown_section_with_a_marker_is_reported(self):
        self.assertEqual(self.found("See § 16-5-999."), {"absent": ["16-5-999"]})


if __name__ == "__main__":
    unittest.main()
