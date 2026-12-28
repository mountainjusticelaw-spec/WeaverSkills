"""Tests for act_markup.py. CI does not run this file; run it by hand:

  python3 -m unittest sources/research/2026-12-22-verification-tools/test_act_markup.py

The tests build character and rectangle dicts by hand, so they need no PDF and no pdfplumber.
"""
import importlib.util, pathlib, unittest

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("act_markup", HERE / "act_markup.py")
am = importlib.util.module_from_spec(spec)
spec.loader.exec_module(am)


def chars(text, x=0.0, top=100.0, bottom=110.0, w=5.0):
    return [{"text": c, "x0": x + i * w, "x1": x + (i + 1) * w, "top": top, "bottom": bottom}
            for i, c in enumerate(text)]


def rect(x0, x1, y):
    return {"x0": x0, "x1": x1, "top": y - 0.36, "bottom": y + 0.36}


class Classify(unittest.TestCase):
    def test_line_through_the_middle_is_a_strike(self):
        self.assertEqual(am.classify(chars("a")[0], [rect(0, 5, 106)]), am.STRIKE)

    def test_line_at_the_baseline_is_an_underline(self):
        self.assertEqual(am.classify(chars("a")[0], [rect(0, 5, 110)]), am.UNDER)

    def test_line_elsewhere_on_the_page_marks_nothing(self):
        # Detects marking a character from a rectangle that does not cross it.
        self.assertEqual(am.classify(chars("a")[0], [rect(50, 60, 106)]), "")


class RenderLine(unittest.TestCase):
    def test_struck_and_inserted_words(self):
        # "60 90": "60" struck, "90" underlined, as in HB 1185's change to § 15-5A-4(a)(3)(A).
        cs = chars("60") + chars("90", x=15)
        out = am.render_line(cs, [rect(0, 10, 106), rect(15, 25, 110)])
        self.assertEqual(out, "[-60-] {+90+}")

    def test_unmarked_text_is_unchanged(self):
        self.assertEqual(am.render_line(chars("days"), []), "days")


if __name__ == "__main__":
    unittest.main()
