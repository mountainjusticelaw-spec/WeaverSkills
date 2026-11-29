"""Regression tests for scripts/transcript.py (transcript page:line layer).

All data here is synthetic: word boxes are generated, not read from a real
transcript. Run from this package folder:
    python3 -B -m unittest discover -s tests -v
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))
import transcript as tx  # noqa: E402

W, H = 2550, 3300
SRC = "a" * 64
TOP, STEP = 300, 112          # y of line 1 and line spacing in pixels
FOOTER_Y = TOP + 25 * STEP + 120


def line_y(n: int) -> int:
    return TOP + (n - 1) * STEP


def make_page(texts: dict[int, str], *, numbers: set[int] | None = None, footer: str | None = "38",
              footer_extra: str | None = None) -> list[dict]:
    """Word boxes for one synthetic transcript page.

    `texts` maps printed line -> text; `numbers` are the margin numbers the
    page-pass OCR "read" (default: all lines with text); `footer` is the
    standalone footer token.
    """
    words, wid = [], 0
    numbers = set(texts) if numbers is None else numbers
    for n in range(1, 26):
        y = line_y(n)
        if n in numbers:
            wid += 1
            words.append({"id": f"w{wid}", "text": str(n), "box_px": [320, y - 16, 370, y + 16], "line_key": f"m{n}"})
        x = 450
        for tok in texts.get(n, "").split():
            wid += 1
            words.append({"id": f"w{wid}", "text": tok, "box_px": [x, y - 18, x + 20 * len(tok), y + 18],
                          "line_key": f"b{n}"})
            x += 20 * len(tok) + 25
    if footer is not None:
        wid += 1
        words.append({"id": f"w{wid}", "text": footer, "box_px": [2420, FOOTER_Y - 16, 2470, FOOTER_Y + 16],
                      "line_key": "footer"})
    if footer_extra is not None:
        wid += 1
        words.append({"id": f"w{wid}", "text": footer_extra, "box_px": [2200, FOOTER_Y - 16, 2400, FOOTER_Y + 16],
                      "line_key": "footer"})
    return words


def margin_readings(nums) -> list[dict]:
    return [{"value": n, "y": line_y(n)} for n in nums]


TEXT38 = {n: f"Q. Question number {n} on page thirty-eight." for n in range(1, 26)}
TEXT38[17] = "A. I do not remember the blue folder."
TEXT38[18] = "MR. ALDEN: Thank you."
TEXT38[24] = "QO. Then --"
TEXT39 = {n: f"A. Answer number {n} on page thirty-nine." for n in range(1, 26)}
TEXT39[1] = "A. Yes. We carried the"
TEXT39[2] = "boxes back to the station."


def lines_file(pages: list[dict], source=SRC) -> dict:
    return {"schema": tx.SCHEMA_LINES, "source_sha256": source, "doc_id": "SYNTH", "proceeding": "Synthetic hearing",
            "volume": None, "pages": pages}


def full_page(page_no: int, texts: dict, printed: str, **kw) -> dict:
    words = make_page(texts, footer=printed, **kw.pop("page_kw", {}))
    return tx.layout_page(page_no, words, W, H, margin_pass=margin_readings(range(1, 26)),
                          footer_pass=[{"value": int(printed), "y": FOOTER_Y}], **kw)


def review(binding: str, pages=(38,), **over) -> dict:
    r = {"id": "R1", "reviewer": "Synthetic Reviewer", "date": "2026-11-18", "scope": "rows",
         "image_sha256": {str(p): "b" * 64 for p in pages},
         "inspected": {"text": "match", "speaker": "match", "printed_page": "match", "line_numbers": "match"},
         "observed_text": None, "bound_to": binding}
    r.update(over)
    return r


class LayoutTests(unittest.TestCase):
    def test_both_passes_agree(self):
        pg = full_page(38, TEXT38, "38")
        self.assertTrue(pg["grid"])
        self.assertEqual([ln["line"] for ln in pg["lines"]], list(range(1, 26)))
        self.assertTrue(all(ln["line_status"] == "ocr_both" for ln in pg["lines"]))
        self.assertEqual(pg["printed_page"], {"value": 38, "status": "agree",
                                              "readings": {"page_pass": [38], "footer_pass": [38]}})

    def test_single_pass_and_inferred_statuses(self):
        words = make_page(TEXT38, numbers=set(range(10, 26)))
        pg = tx.layout_page(38, words, W, H, margin_pass=margin_readings(range(1, 9)))
        status = {ln["line"]: ln["line_status"] for ln in pg["lines"]}
        self.assertEqual(status[1], "margin_pass_only")
        self.assertEqual(status[12], "page_pass_only")
        self.assertEqual(status[9], "inferred_spacing")  # neither pass read 9; position only

    def test_disagreement_settled_by_spacing_or_left_unresolved(self):
        words = make_page(TEXT38)
        mp = margin_readings(range(1, 26))
        mp[6] = {"value": 71, "y": line_y(7)}  # margin pass misreads 7 as 71
        pg = tx.layout_page(38, words, W, H, margin_pass=mp)
        ln7 = next(ln for ln in pg["lines"] if ln["row"] == 7)
        self.assertEqual((ln7["line"], ln7["line_status"]), (7, "disagreement_spacing_resolved"))
        self.assertEqual(ln7["readings"]["margin_pass"], [71])  # both readings kept

    def test_out_of_range_margin_reading_is_never_cited(self):
        # Full-page pass misses line 7 and the margin pass misreads it as 71 (max_line 25).
        words = make_page(TEXT38, numbers=set(range(1, 26)) - {7})
        mp = margin_readings(range(1, 26))
        mp[6] = {"value": 71, "y": line_y(7)}
        pg = tx.layout_page(38, words, W, H, margin_pass=mp)
        ln7 = next(ln for ln in pg["lines"] if ln["row"] == 7)
        self.assertEqual((ln7["line"], ln7["line_status"]), (7, "inferred_spacing"))
        self.assertNotIn(71, [ln["line"] for ln in pg["lines"]])
        self.assertEqual(ln7["readings"]["out_of_range"], [71])

    def test_duplicate_line_numbers_are_unresolved(self):
        words = make_page(TEXT38)
        for w in words:
            if w["text"] == "6":
                w["text"] = "5"
        pg = tx.layout_page(38, words, W, H)
        dup = [ln for ln in pg["lines"] if ln["readings"].get("conflict")]
        self.assertTrue(dup)
        self.assertTrue(all(ln["line"] is None and ln["line_status"] == "unresolved" for ln in dup))

    def test_footer_number_sharing_a_line_is_not_a_page_number(self):
        words = make_page(TEXT38, footer="2026", footer_extra="Anytown,")
        pg = tx.layout_page(1, words, W, H)
        self.assertEqual(pg["printed_page"]["status"], "none")

    def test_footer_disagreement_keeps_both(self):
        words = make_page(TEXT38, footer="7103")
        pg = tx.layout_page(38, words, W, H, footer_pass=[{"value": 703, "y": FOOTER_Y}])
        self.assertEqual(pg["printed_page"]["status"], "disagree")
        self.assertIsNone(pg["printed_page"]["value"])
        self.assertEqual(pg["printed_page"]["readings"], {"page_pass": [7103], "footer_pass": [703]})

    def test_sequence_flag_keeps_value(self):
        pages = [full_page(n, TEXT38, str(v)) for n, v in ((1, 702), (2, 7103), (3, 704))]
        tx.flag_sequence(pages)
        self.assertEqual(pages[1]["printed_page"]["value"], 7103)
        self.assertEqual(pages[1]["printed_page"]["sequence_flag"], {"expected": 703, "kept_value": 7103})

    def test_offset_flag_catches_a_run_of_misread_pages(self):
        # Pages 4-6 all read 71xx: each neighbour is wrong the same way, so the
        # neighbour test passes them; the file offset does not.
        vals = {1: 700, 2: 701, 3: 702, 4: 7103, 5: 7104, 6: 7105, 7: 706, 8: 707, 9: 708}
        pages = [full_page(n, TEXT38, str(v)) for n, v in vals.items()]
        tx.flag_sequence(pages)
        self.assertNotIn("sequence_flag", pages[4]["printed_page"])
        flagged = [p["pdf_page"] for p in pages if "offset_flag" in p["printed_page"]]
        self.assertEqual(flagged, [4, 5, 6])
        self.assertEqual(pages[4]["printed_page"]["offset_flag"]["expected"], 704)
        self.assertEqual(pages[4]["printed_page"]["value"], 7104)

    def test_offset_vote_ignores_pages_without_a_grid(self):
        # Seven exhibit pages read "Page N of 11" footers and outnumber the
        # five correctly numbered transcript pages.
        pages = [full_page(n, TEXT38, str(n)) for n in (1, 2, 3)]
        for n in range(4, 11):
            ex = full_page(n, TEXT38, str(n - 3))
            ex["grid"] = False
            pages.append(ex)
        pages += [full_page(n, TEXT38, str(n)) for n in (11, 12)]
        tx.flag_sequence(pages)
        flagged = [p["pdf_page"] for p in pages if "offset_flag" in p["printed_page"]]
        self.assertEqual(flagged, [4, 5, 6, 7, 8, 9, 10])

    def test_speaker_labels(self):
        self.assertEqual(tx.speaker_of("Q. Did you"), "Q.")
        self.assertEqual(tx.speaker_of("A. Yes."), "A.")
        self.assertEqual(tx.speaker_of("AGENT RIVERS: I do not remember"), "AGENT RIVERS")
        self.assertEqual(tx.speaker_of("D.A. MARSH: Objection."), "D.A. MARSH")
        self.assertEqual(tx.speaker_of("THE COURT: Sustained."), "THE COURT")
        self.assertEqual(tx.speaker_of("MR. ALDEN: Thank you."), "MR. ALDEN")
        self.assertIsNone(tx.speaker_of("QO. Then --"))
        self.assertIsNone(tx.speaker_of("carried in a canvas bag"))

    def test_no_grid_page(self):
        words = [{"id": "w1", "text": "SEARCH", "box_px": [900, 300, 1100, 340]},
                 {"id": "w2", "text": "WARRANT", "box_px": [1120, 300, 1400, 340]}]
        pg = tx.layout_page(270, words, W, H)
        self.assertFalse(pg["grid"])
        self.assertEqual(pg["lines"][0]["line_status"], "unresolved")


class FooterImageTests(unittest.TestCase):
    def test_pgm_box_rule(self):
        w, h = 40, 20
        px = bytearray([255] * (w * h))
        for x in range(w):
            px[12 * w + x] = 0          # the box's bottom rule
        px[17 * w + 35] = 0             # a footer digit pixel below it
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "s.pgm"
            p.write_bytes(b"P5\n# synthetic\n%d %d\n255\n" % (w, h) + bytes(px))
            ww, hh, data = tx._read_pgm(p)
        self.assertEqual((ww, hh), (w, h))
        self.assertEqual(tx._box_bottom(ww, hh, data), 12)

    def test_lowest_tokens_right_of_centre(self):
        toks = [{"value": 294, "y": 2900, "x": 2200}, {"value": 3, "y": 3050, "x": 2350},
                {"value": 25, "y": 2950, "x": 340}]
        self.assertEqual([t["value"] for t in tx.lowest_footer_tokens(toks, W, 33)], [3])


class VerifyTests(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.dir = Path(self.td.name)
        self.p38 = full_page(38, TEXT38, "38")
        self.p39 = full_page(39, TEXT39, "39")
        self.lines_path = self.dir / "lines.json"
        self.lines_path.write_text(json.dumps(lines_file([self.p38, self.p39])))

    def tearDown(self):
        self.td.cleanup()

    def run_verify(self, passages, corrections=None):
        pp = self.dir / f"p{len(list(self.dir.iterdir()))}.json"
        pp.write_text(json.dumps({"schema": tx.SCHEMA_PASSAGES, "passages": passages}))
        cps = []
        if corrections is not None:
            cp = self.dir / f"c{len(list(self.dir.iterdir()))}.json"
            cp.write_text(json.dumps({"schema": tx.SCHEMA_CORRECTIONS, "entries": corrections}))
            cps.append(cp)
        return tx.verify([self.lines_path], pp, cps)

    def bound(self, passage, corrections=None):
        """First run gives the binding, as a reviewer would copy it from verify.json."""
        rep = self.run_verify([passage], corrections)
        return rep["passages"][0]["passage_binding_sha256"]

    def passage(self, **over):
        p = {"id": "P1", "source_sha256": SRC, "quotation": "I do not remember the blue folder.", "speaker": "A.",
             "segments": [{"pdf_page": 38, "lines": [17, 17]}]}
        p.update(over)
        return p

    def test_unreviewed_is_not_verified(self):
        r = self.run_verify([self.passage()])["passages"][0]
        self.assertEqual(r["citation_status"], "unreviewed")
        self.assertNotIn("citation", r)

    def test_full_review_gives_page_line_citation(self):
        p = self.passage()
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="A. I do not remember the blue folder.")]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_page_line")
        self.assertEqual(r["citation"], "38:17")
        self.assertTrue(r["speaker_verified"])

    def test_flagged_printed_page_blocks_page_line_until_corrected(self):
        self.p38["printed_page"]["offset_flag"] = {"expected": 38, "kept_value": 38, "file_offset": 0,
                                                   "pages_with_offset": 9}
        self.lines_path.write_text(json.dumps(lines_file([self.p38, self.p39])))
        p = self.passage()
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="A. I do not remember the blue folder.")]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_text_pdf_page")
        self.assertTrue(any("conflicts with the page sequence" in x for x in r.get("notes", []) + r.get("blocking", []) + r.get("reasons", [])), r)
        fix = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 38, "field": "printed_page", "ocr_reading": "38",
                "confirmed_reading": "38", "kind": "ocr_error", "reviewer": "R", "date": "2026-11-18",
                "image_sha256": "a" * 64}]
        b2 = self.bound(p, fix)
        p["reviews"] = [review(b2, observed_text="A. I do not remember the blue folder.")]
        r2 = self.run_verify([p], fix)["passages"][0]
        self.assertEqual(r2["citation_status"], "verified_page_line", r2)

    def test_footer_only_review_never_verifies_text(self):
        p = self.passage()
        b = self.bound(p)
        p["reviews"] = [review(b, scope="footer_only", observed_text="A. I do not remember the blue folder.")]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "not_verified")
        self.assertIn("a footer-only check cannot verify testimony text", r["blocking"])

    def test_inferred_line_never_gives_page_line(self):
        words = make_page(TEXT38, numbers=set(range(10, 26)))
        p38 = tx.layout_page(38, words, W, H, margin_pass=margin_readings([1, 2, 3, 4, 5, 6, 7, 8]),
                             footer_pass=[{"value": 38, "y": FOOTER_Y}])
        self.lines_path.unlink()
        self.lines_path.write_text(json.dumps(lines_file([p38, self.p39])))
        p = self.passage(quotation="Question number 9 on page thirty-eight.", speaker=None,
                         segments=[{"pdf_page": 38, "lines": [9, 9]}])
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="Q. Question number 9 on page thirty-eight.")]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_text_pdf_page")
        self.assertEqual(r["citation"], "PDF p. 38")
        self.assertTrue(any("inferred_spacing" in n for n in r["notes"]))

    def test_visual_line_number_correction_allows_page_line(self):
        words = make_page(TEXT38, numbers=set(range(10, 26)))
        p38 = tx.layout_page(38, words, W, H, margin_pass=margin_readings([1, 2, 3, 4, 5, 6, 7, 8]),
                             footer_pass=[{"value": 38, "y": FOOTER_Y}])
        self.lines_path.unlink()
        self.lines_path.write_text(json.dumps(lines_file([p38, self.p39])))
        corr = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 38, "row": 9, "field": "printed_line",
                 "ocr_reading": None, "confirmed_reading": "9", "kind": "ocr_error",
                 "reviewer": "Synthetic Reviewer", "date": "2026-11-18", "image_sha256": "b" * 64}]
        p = self.passage(quotation="Question number 9 on page thirty-eight.", speaker=None,
                         segments=[{"pdf_page": 38, "lines": [9, 9]}])
        b = self.bound(p, corr)
        p["reviews"] = [review(b, observed_text="Q. Question number 9 on page thirty-eight.")]
        r = self.run_verify([p], corr)["passages"][0]
        self.assertEqual(r["citation_status"], "verified_page_line")
        self.assertEqual(r["citation"], "38:9")

    def test_cross_page_passage(self):
        p = self.passage(quotation="on page thirty-eight. A. Yes. We carried the boxes back to the station.",
                         speaker=None, segments=[{"pdf_page": 38, "lines": [25, 25]}, {"pdf_page": 39, "lines": [1, 2]}])
        b = self.bound(p)
        p["reviews"] = [review(b, pages=(38, 39), observed_text=p["quotation"])]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_page_line")
        self.assertEqual(r["citation"], "38:25-39:2")
        self.assertEqual(r["pdf_pages"], [38, 39])

    def test_exhibit_page_cited_by_pdf_page(self):
        ex = tx.layout_page(270, [{"id": "w1", "text": "SEARCH", "box_px": [900, 300, 1100, 340]},
                                  {"id": "w2", "text": "WARRANT", "box_px": [1120, 300, 1400, 340]}], W, H)
        self.lines_path.unlink()
        self.lines_path.write_text(json.dumps(lines_file([self.p38, self.p39, ex])))
        p = self.passage(quotation="SEARCH WARRANT", speaker=None, segments=[{"pdf_page": 270}])
        b = self.bound(p)
        p["reviews"] = [review(b, pages=(270,), observed_text="SEARCH WARRANT",
                               inspected={"text": "match", "speaker": "not_inspected",
                                          "printed_page": "not_inspected", "line_numbers": "not_inspected"})]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_text_pdf_page")
        self.assertEqual(r["citation"], "PDF p. 270")

    def test_correction_layer_does_not_overwrite_ocr(self):
        before = self.lines_path.read_bytes()
        corr = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 38, "line": 24, "field": "speaker",
                 "ocr_reading": "QO.", "confirmed_reading": "Q.", "kind": "ocr_error",
                 "reviewer": "Synthetic Reviewer", "date": "2026-11-18", "image_sha256": "b" * 64}]
        p = self.passage(quotation="Q. Then --", speaker="Q.", segments=[{"pdf_page": 38, "lines": [24, 24]}])
        b = self.bound(p, corr)
        p["reviews"] = [review(b, observed_text="Q. Then --")]
        r = self.run_verify([p], corr)["passages"][0]
        self.assertEqual(r["quotation_found"], "corrected_text_only")
        self.assertEqual(r["citation_status"], "verified_page_line")
        self.assertTrue(any("TC1" in n for n in r["notes"]))
        self.assertEqual(r["segments"][0]["ocr_text"], "QO. Then --")
        self.assertEqual(self.lines_path.read_bytes(), before)

    def test_review_goes_stale_when_a_correction_changes(self):
        corr = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 38, "line": 24, "field": "speaker",
                 "ocr_reading": "QO.", "confirmed_reading": "Q.", "kind": "ocr_error",
                 "reviewer": "Synthetic Reviewer", "date": "2026-11-18", "image_sha256": "b" * 64}]
        p = self.passage(quotation="Q. Then --", speaker="Q.", segments=[{"pdf_page": 38, "lines": [24, 24]}])
        b = self.bound(p, corr)
        p["reviews"] = [review(b, observed_text="Q. Then --")]
        retract = corr + [{"id": "TC2", "retracts": "TC1", "reviewer": "Synthetic Reviewer", "date": "2026-11-19"}]
        r = self.run_verify([p], retract)["passages"][0]
        self.assertEqual(r["citation_status"], "not_verified")
        self.assertTrue(any("stale" in x for x in r["blocking"]))

    def test_printed_in_original_is_kept_as_printed(self):
        texts = dict(TEXT38)
        texts[15] = "Q. Was it compleetly dark?"
        self.lines_path.unlink()
        self.lines_path.write_text(json.dumps(lines_file([full_page(38, texts, "38"), self.p39])))
        corr = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 38, "line": 15, "field": "text",
                 "ocr_reading": "compleetly", "confirmed_reading": "compleetly", "kind": "printed_in_original",
                 "reviewer": "Synthetic Reviewer", "date": "2026-11-18", "image_sha256": "b" * 64}]
        p = self.passage(quotation="Was it compleetly dark?", speaker="Q.", segments=[{"pdf_page": 38, "lines": [15, 15]}])
        b = self.bound(p, corr)
        p["reviews"] = [review(b, observed_text="Q. Was it compleetly dark?")]
        r = self.run_verify([p], corr)["passages"][0]
        self.assertEqual(r["citation_status"], "verified_page_line")
        self.assertTrue(any("printed that way" in n for n in r["notes"]))
        bad = [dict(corr[0], confirmed_reading="completely")]
        with self.assertRaises(tx.TranscriptError):
            self.run_verify([p], bad)
        # Retracting the printed-in-original entry makes the review stale.
        gone = corr + [{"id": "TC2", "retracts": "TC1", "reviewer": "Synthetic Reviewer", "date": "2026-11-19"}]
        r2 = self.run_verify([p], gone)["passages"][0]
        self.assertNotEqual(r2["passage_binding_sha256"], b)
        self.assertNotIn(r2["citation_status"], ("verified_page_line", "verified_text_pdf_page"))

    def test_printed_in_original_on_an_exhibit_page_binds_the_review(self):
        ex = tx.layout_page(39, [{"id": "w1", "text": "EXHIBTI", "box_px": [900, 300, 1100, 340]}], W, H)
        self.lines_path.write_text(json.dumps(lines_file([self.p38, ex])))
        row = ex["lines"][0]["row"]
        p = self.passage(quotation="EXHIBTI", speaker=None, segments=[{"pdf_page": 39}])
        before = self.bound(p)
        corr = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 39, "row": row, "field": "text",
                 "ocr_reading": "EXHIBTI", "confirmed_reading": "EXHIBTI", "kind": "printed_in_original",
                 "reviewer": "Synthetic Reviewer", "date": "2026-11-19", "image_sha256": "b" * 64}]
        self.assertNotEqual(self.bound(p, corr), before)

    def test_retracted_review_leaves_passage_unreviewed(self):
        p = self.passage()
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="A. I do not remember the blue folder."),
                        {"id": "R2", "retracts": "R1", "reviewer": "Synthetic Reviewer", "date": "2026-11-19"}]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "unreviewed")
        self.assertEqual(r["reviews_retracted"], ["R1"])

    def test_observed_text_must_contain_quotation(self):
        p = self.passage()
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="A. I do remember the blue folder.")]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "not_verified")

    def test_speaker_not_inspected_is_reported(self):
        p = self.passage()
        b = self.bound(p)
        ins = {"text": "match", "speaker": "not_inspected", "printed_page": "match", "line_numbers": "match"}
        p["reviews"] = [review(b, observed_text="A. I do not remember the blue folder.", inspected=ins)]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_page_line")
        self.assertFalse(r["speaker_verified"])
        self.assertIn("speaker attribution not verified", r["notes"])

    def test_speaker_label_mismatch_is_reported(self):
        p = self.passage(quotation="Thank you.", speaker="THE COURT", segments=[{"pdf_page": 38, "lines": [18, 18]}])
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="MR. ALDEN: Thank you.")]
        r = self.run_verify([p])["passages"][0]
        self.assertFalse(r["speaker_verified"])
        self.assertTrue(any("reads 'MR. ALDEN'" in n for n in r["notes"]))

    def test_multi_line_citation_format(self):
        p = self.passage(quotation="I do not remember the blue folder. MR. ALDEN: Thank you.", speaker="A.",
                         segments=[{"pdf_page": 38, "lines": [17, 18]}])
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text=p["quotation"])]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation"], "38:17-18")

    def test_review_without_image_hash_is_blocked(self):
        p = self.passage()
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="A. I do not remember the blue folder.", image_sha256={})]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "not_verified")

    def test_wrong_line_range_reports_missing_lines(self):
        p = self.passage(segments=[{"pdf_page": 38, "lines": [26, 27]}])
        r = self.run_verify([p])["passages"][0]
        self.assertTrue(any("not all mapped" in x for x in r["problems"]))

    def test_reviewed_passage_with_unmapped_lines_is_not_verified(self):
        # Line 26 does not exist on the page; a review must not produce 38:24-26.
        p = self.passage(quotation="Then --", speaker=None, segments=[{"pdf_page": 38, "lines": [24, 26]}])
        b = self.bound(p)
        p["reviews"] = [review(b, observed_text="Q. Then --")]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "not_verified")
        self.assertNotIn("citation", r)
        missing = self.passage(segments=[{"pdf_page": 38, "lines": [17, 17]}, {"pdf_page": 40, "lines": [1, 1]}])
        b2 = self.bound(missing)
        missing["reviews"] = [review(b2, pages=(38, 40), observed_text="A. I do not remember the blue folder.")]
        self.assertEqual(self.run_verify([missing])["passages"][0]["citation_status"], "not_verified")

    def test_segments_with_the_same_printed_page_do_not_flatten(self):
        p39 = full_page(39, TEXT39, "38")  # footer misread: two PDF pages both print 38
        self.lines_path.write_text(json.dumps(lines_file([self.p38, p39])))
        p = self.passage(quotation="on page thirty-eight. A. Yes. We carried the boxes back to the station.",
                         speaker=None, segments=[{"pdf_page": 38, "lines": [25, 25]}, {"pdf_page": 39, "lines": [1, 2]}])
        b = self.bound(p)
        p["reviews"] = [review(b, pages=(38, 39), observed_text=p["quotation"])]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_text_pdf_page")
        self.assertTrue(any("not consecutive" in n for n in r["notes"]))

    def test_inserted_pdf_page_between_transcript_pages_still_cites(self):
        ex = tx.layout_page(39, [{"id": "w1", "text": "EXHIBIT", "box_px": [900, 300, 1100, 340]}], W, H)
        p40 = full_page(40, TEXT39, "39")
        self.lines_path.write_text(json.dumps(lines_file([self.p38, ex, p40])))
        p = self.passage(quotation="on page thirty-eight. A. Yes. We carried the boxes back to the station.",
                         speaker=None, segments=[{"pdf_page": 38, "lines": [25, 25]}, {"pdf_page": 40, "lines": [1, 2]}])
        b = self.bound(p)
        p["reviews"] = [review(b, pages=(38, 40), observed_text=p["quotation"])]
        r = self.run_verify([p])["passages"][0]
        self.assertEqual(r["citation_status"], "verified_page_line", r)
        self.assertEqual(r["citation"], "38:25-39:2")
        self.assertTrue(any("inserted pages" in n for n in r["notes"]))

    def test_render_uses_crop_box_like_the_core_ocr(self):
        calls = []
        real = tx.subprocess.run
        tx.subprocess.run = lambda args, **kw: calls.append(args)
        try:
            tx._render(Path("x.pdf"), 1, 300, 0, 0, 10, 10, Path("stem"), "png")
        finally:
            tx.subprocess.run = real
        self.assertIn("-cropbox", calls[0])

    # --- Codex review findings on PR #25 (2026-11-25) ---
    def _reviewed(self, p, corrections=None, **over):
        b = self.bound(p, corrections)
        p["reviews"] = [review(b, pages=tuple(s["pdf_page"] for s in p["segments"]),
                               observed_text=over.pop("observed_text", p["quotation"]), **over)]
        return self.run_verify([p], corrections)["passages"][0]

    def test_line_cite_needs_a_line_grid(self):
        self.p38["grid"] = None
        self.lines_path.write_text(json.dumps(lines_file([self.p38, self.p39])))
        r = self._reviewed(self.passage(), observed_text="A. I do not remember the blue folder.")
        self.assertEqual(r["citation_status"], "verified_text_pdf_page", r)
        self.assertTrue(any("has no line grid" in n for n in r["notes"]), r["notes"])

    def test_cross_page_span_must_be_continuous(self):
        p = self.passage(quotation="Thank you. A. Yes. We carried the boxes back to the station.",
                         speaker=None, segments=[{"pdf_page": 38, "lines": [18, 18]}, {"pdf_page": 39, "lines": [1, 2]}])
        r = self._reviewed(p)
        self.assertEqual(r["citation_status"], "verified_text_pdf_page", r)
        self.assertNotIn("38:18-39:2", str(r.get("citation")))
        self.assertTrue(any("not continuous" in n for n in r["notes"]), r["notes"])
        p2 = self.passage(quotation="on page thirty-eight. boxes back to the station.", speaker=None,
                          segments=[{"pdf_page": 38, "lines": [25, 25]}, {"pdf_page": 39, "lines": [2, 2]}])
        self.assertEqual(self._reviewed(p2)["citation_status"], "verified_text_pdf_page")

    def test_quotation_must_match_whole_words(self):
        p = self.passage(quotation="I do not remember the blue fold")
        r = self._reviewed(p, observed_text="A. I do not remember the blue folder.")
        self.assertEqual(r["quotation_found"], "not_found")
        self.assertEqual(r["citation_status"], "not_verified")
        self.assertTrue(tx.contains_phrase("the blue folder", "I do not remember the blue folder."))
        self.assertFalse(tx.contains_phrase("No", "Nothing"))

    def test_image_hash_must_be_sha256(self):
        r = self._reviewed(self.passage(), observed_text="A. I do not remember the blue folder.",
                           image_sha256={"38": "x"})
        self.assertEqual(r["citation_status"], "not_verified")
        self.assertTrue(any("not a SHA-256" in x for x in r["blocking"]), r["blocking"])

    def test_boolean_line_endpoints_are_rejected(self):
        for bad in ([True, True], [0, 1], [3, 2], ["17", "17"]):
            p = self.passage(segments=[{"pdf_page": 38, "lines": bad}])
            r = self._reviewed(p, observed_text="A. I do not remember the blue folder.")
            self.assertEqual(r["citation_status"], "not_verified", bad)
            self.assertTrue(any("positive whole numbers" in x for x in r["problems"]), (bad, r["problems"]))

    def test_review_needs_an_id(self):
        r = self._reviewed(self.passage(), observed_text="A. I do not remember the blue folder.", id=None)
        self.assertEqual(r["citation_status"], "not_verified")
        self.assertIn("review None missing id", r["blocking"])

    def test_replacing_printed_page_correction_makes_review_stale(self):
        fix = [{"id": "TC1", "source_sha256": SRC, "pdf_page": 38, "field": "printed_page", "ocr_reading": "38",
                "confirmed_reading": "38", "kind": "ocr_error", "reviewer": "R", "date": "2026-11-18",
                "image_sha256": "a" * 64}]
        p = self.passage()
        r = self._reviewed(p, fix, observed_text="A. I do not remember the blue folder.")
        self.assertEqual(r["citation_status"], "verified_page_line", r)
        self.assertIn("TC1", r["segments"][0]["corrections"])
        swap = fix + [{"id": "TC2", "retracts": "TC1", "reviewer": "R", "date": "2026-11-19"},
                      dict(fix[0], id="TC3", date="2026-11-19")]
        r2 = self.run_verify([p], swap)["passages"][0]
        self.assertEqual(r2["citation_status"], "not_verified", r2)
        self.assertTrue(any("stale" in x for x in r2["blocking"]), r2["blocking"])


class SearchAndCountTests(unittest.TestCase):
    def test_variant_search_flags_without_rewriting(self):
        texts = dict(TEXT38)
        texts[5] = "MR. OKONKWQ: Your Honor, may I approach?"
        pg = full_page(38, texts, "38")
        index = tx.build_index([lines_file([pg])], {"active": {}, "problems": []})
        variants = [{"canonical": "Okonkwo", "variants": ["OKONKWQ"],
                     "confirmed_from": [{"source_sha256": SRC, "pdf_page": 1, "note": "cover"}]}]
        hits = tx.search(index, "Okonkwo", variants)
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["ocr_text"], "MR. OKONKWQ: Your Honor, may I approach?")
        self.assertEqual(hits[0]["matched_by_variant"], ["Okonkwo"])
        self.assertIn("not verified", hits[0]["citation"])
        self.assertEqual(tx.search(index, "Okonkwo", []), [])

    def test_search_across_line_and_page_break(self):
        pages = [full_page(38, TEXT38, "38"), full_page(39, TEXT39, "39")]
        index = tx.build_index([lines_file(pages)], {"active": {}, "problems": []})
        hits = tx.search(index, "on page thirty-eight. A. Yes. We carried", [])
        self.assertEqual(len(hits), 1)
        self.assertEqual([l["pdf_page"] for l in hits[0]["spans_lines"]], [38, 39])
        self.assertTrue(hits[0]["citation"].startswith("not verified"))
        # A phrase on one line is reported once, from that line alone.
        one = tx.search(index, "carried the", [])
        self.assertEqual(len(one), 1)
        self.assertNotIn("spans_lines", one[0])

    def test_search_skips_an_inserted_exhibit_page_and_headers(self):
        ex = tx.layout_page(39, [{"id": "w1", "text": "EXHIBIT", "box_px": [900, 300, 1100, 340]}], W, H)
        pages = [full_page(38, TEXT38, "38"), ex, full_page(40, TEXT39, "39")]
        index = tx.build_index([lines_file(pages)], {"active": {}, "problems": []})
        hits = tx.search(index, "on page thirty-eight. A. Yes. We carried", [])
        self.assertEqual(len(hits), 1, hits)
        self.assertEqual([l["pdf_page"] for l in hits[0]["spans_lines"]], [38, 40])

    def test_counts_are_reproducible(self):
        pages = [full_page(38, TEXT38, "38"),
                 tx.layout_page(39, make_page(TEXT39, numbers=set(range(10, 26))), W, H)]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "l.json"
            p.write_text(json.dumps(lines_file(pages)))
            c = tx.counts([p])
        self.assertEqual(c["lines"], 50)
        self.assertEqual(c["line_status"]["ocr_both"], 25)
        self.assertEqual(c["line_status"]["page_pass_only"], 16)
        self.assertEqual(c["line_status"]["inferred_spacing"], 9)
        self.assertEqual(c["printed_page_status"]["agree"], 1)


class CliTests(unittest.TestCase):
    def test_verify_refuses_non_empty_output_and_exit_codes(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "lines.json").write_text(json.dumps(lines_file([full_page(38, TEXT38, "38")])))
            (d / "p.json").write_text(json.dumps({"schema": tx.SCHEMA_PASSAGES, "passages": [
                {"id": "P1", "source_sha256": SRC, "quotation": "Thank you.", "segments": [{"pdf_page": 38, "lines": [18, 18]}]}]}))
            out = d / "out"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(tx.main(["verify", "--lines", str(d / "lines.json"), "--passages", str(d / "p.json"),
                                          "--out", str(out)]), 4)
            with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(tx.main(["verify", "--lines", str(d / "lines.json"), "--passages", str(d / "p.json"),
                                          "--out", str(out)]), 2)
            self.assertTrue((out / "verify.json").is_file())
            with self.assertRaises(FileExistsError):
                tx.write_new(out / "verify.json", "x")

    def test_wrong_schema_is_refused(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "x.json"
            p.write_text(json.dumps({"schema": "something/else@1"}))
            with self.assertRaises(tx.TranscriptError):
                tx.load_json(p, tx.SCHEMA_LINES)


if __name__ == "__main__":
    unittest.main()
