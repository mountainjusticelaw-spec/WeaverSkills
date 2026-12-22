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


if __name__ == "__main__":
    unittest.main()
