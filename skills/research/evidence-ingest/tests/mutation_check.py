"""Targeted mutation checks for evidence-ingest 0.3.0.

Each mutant reintroduces one defect the tests are meant to catch. For each, the
unmutated copy must PASS the target test and the mutant must FAIL it with an
AssertionError (not an import or setup error). Works on a scratch copy; never edits
the package. Some mutants need OCR (tesseract + pdftoppm).

    python3 -B tests/mutation_check.py            # from the package folder
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
MUTANTS = [
    ("r90 rotation mapping", "        u, v = y, h - x\n", "        u, v = x, y\n",
     ["CoordinateContract.test_display_corners_map_to_the_right_user_space_corners",
      "VisualAnchors.test_rotated_page_anchor_in_user_space"]),
    ("pixel scale from nominal dpi", 'sx = geometry["display_size_pt"][0] / words_meta["image_width_px"]',
     'sx = 72 / words_meta.get("dpi", 300)', ["CoordinateContract.test_pixels_convert_with_actual_image_size_not_nominal_dpi"]),
    ("no column-gap split", "COLUMN_GAP_LINE_HEIGHTS = 3.0", "COLUMN_GAP_LINE_HEIGHTS = 1e9",
     ["VisualAnchors.test_one_ocr_line_spanning_two_columns_is_split_at_the_gap"]),
    ("first occurrence wins", '        if len(spans) > 1:\n            return None, "ambiguous"\n', "",
     ["CitationStates.test_repeated_quote_is_ambiguous_until_an_occurrence_is_named",
      "VisualAnchors.test_repeated_line_is_ambiguous_and_occurrence_selects_the_right_column"]),
    ("review not bound to claim", '        binding = {"statement_sha256": sha256_text(assertion.get("statement") or ""),\n',
     '        binding = {\n', ["CitationStates.test_edited_claim_or_quote_makes_the_review_stale"]),
    ("review not bound to location (0.2.0 R1)",
     '            for key, value in binding.items():\n',
     '            for key, value in binding.items():\n                if key == "location_sha256":\n                    continue\n',
     ["ReviewLocation.test_review_does_not_follow_identical_words_to_another_occurrence",
      "ReviewLocation.test_review_from_another_extraction_of_the_same_pdf_is_stale"]),
    ("doc_id mismatch only noted (0.2.0 R3)", '    elif extraction is not None and extraction["source"]["doc_id"] != doc_id:\n',
     '    elif False:\n', ["CitationStates.test_doc_id_that_does_not_match_the_source_hash_is_blocked"]),
    ("boolean page accepted (0.2.0 R3)", "and type(page) is int and", "and isinstance(page, int) and",
     ["CitationStates.test_missing_blank_or_unhashable_doc_id_and_boolean_page_are_incomplete"]),
    ("images ignored in completeness", "and not uncovered and not unassessed", "and not unassessed",
     ["Coverage.test_native_text_page_with_images_is_not_silently_complete"]),
    ("unknown image count ignored", "and not unassessed,", ",",
     ["Coverage.test_unknown_image_count_is_not_complete"]),
    ("batch reports mixed inputs complete", '"complete": complete,', '"complete": True,',
     ["BatchAccounting.test_mixed_txt_bin_and_corrupt_docx_are_not_complete"]),
    ("NFKC restored", "    pairs: list[tuple[str, int]] = []\n    for i, c in enumerate(text):\n",
     "    import unicodedata\n    pairs: list[tuple[str, int]] = []\n    for i, c in enumerate(unicodedata.normalize('NFKC', text)):\n",
     ["Normalization.test_meaningful_characters_are_not_equated"]),
    ("render MediaBox not CropBox", '"-cropbox", "-png"', '"-png"',
     ["VisualAnchors.test_every_ocr_word_box_matches_the_drawn_box_on_rotated_cropped_and_offset_pages"]),
    ("no output preflight", '    if os.path.islink(out_dir):\n        raise IngestError(f"{out_dir} is a symlink', '    return\n    if os.path.islink(out_dir):\n        raise IngestError(f"{out_dir} is a symlink',
     ["CitationStates.test_check_never_overwrites_outputs"]),
    ("coverage outside identity", '        ident["coverage"] = record["coverage"]\n', "",
     ["CitationStates.test_tampered_page_text_record_or_stored_copy_is_detected"]),
    ("page timeout ignored", 'reply = self._read(self.limits["page_timeout_s"])', 'reply = self._read(self.limits["page_timeout_s"] * 10)',
     ["BoundedProcessing.test_hanging_page_times_out_is_killed_and_later_pages_are_kept"]),
    ('comparison by word sets, not counts', '    only_t, only_m = listing(tc - mc), listing(mc - tc)\n',
     '    only_t, only_m = listing(Counter(set(tc) - set(mc))), listing(Counter(set(mc) - set(tc)))\n', ['ReadingComparison.test_repeated_and_omitted_tokens_are_counted']),
    ('no order check', '        order = {"checked": True, "out_of_order": out_of_order}\n',
     '        order = {"checked": True, "out_of_order": []}\n', ['ReadingComparison.test_swapped_dates_with_the_same_words_are_out_of_order']),
    ('reader fields passed through', '        reader = {"name": declared["name"], "kind": declared["kind"], "date": declared.get("date"),\n                  "identity_authenticated": False}\n',
     '        reader = dict(declared)\n', ['Transcriptions.test_reader_fields_cannot_claim_authentication']),
    ('tool limits not applied', '    if os.name != "posix" or not plan:\n        return cmd\n', '    return cmd\n',
     ['BoundedProcessing.test_tool_limits_are_applied_without_preexec_fn']),
    ('transcription outranks extracted text', '    hit = None\n    if page in extraction["_texts"]:\n',
     '    hit = None\n    for item in extraction.get("_transcriptions", {}).get(page, []):\n        hit = hit or _match_transcription(extraction, page, quote, item, occurrence)\n    if hit is None and page in extraction["_texts"]:\n', ['Transcriptions.test_extracted_text_is_preferred_over_a_transcription']),
    ("no group kill after leader exit (0.2.0 R5)", '    if os.name != "posix" and proc.poll() is not None:\n',
     '    if proc.poll() is not None:\n', ["BoundedProcessing.test_child_holding_pipes_after_its_leader_exited_is_killed"]),
    ("tool kill only the direct child", '            os.killpg(proc.pid, signal.SIGKILL)', '            proc.kill()',
     ["BoundedProcessing.test_bounded_tool_is_killed_on_timeout_with_its_children"]),
]
def run(pkg, test):
    r = subprocess.run([sys.executable, "-B", "-m", "unittest", f"test_evidence_ingest.{test}"],
                       cwd=pkg / "tests", capture_output=True, text=True, timeout=300)
    return r.returncode, r.stderr
bad = 0
for name, old, new, tests in MUTANTS:
    work = Path(tempfile.mkdtemp(prefix="mut-")) / "pkg"
    shutil.copytree(SRC, work, ignore=shutil.ignore_patterns("__pycache__"))
    script = work / "scripts" / "evidence_ingest.py"
    text = script.read_text()
    if text.count(old) != 1:
        print(f"SETUP-ERROR {name}: pattern found {text.count(old)} times"); bad += 1; continue
    for test in tests:
        code, err = run(work, test)
        if code != 0:
            print(f"SETUP-ERROR {name}: unmutated {test} fails\n{err[-500:]}"); bad += 1; continue
    script.write_text(text.replace(old, new))
    for test in tests:
        code, err = run(work, test)
        kind = "AssertionError" if "AssertionError" in err else ("error" if "Error" in err else "pass")
        ok = code != 0 and kind == "AssertionError"
        bad += not ok
        last = [l for l in err.splitlines() if "Error" in l][-1:] or ["(no failure)"]
        print(f"{'KILLED ' if ok else 'SURVIVED'} {name} :: {test} :: {last[0][:150]}")
    shutil.rmtree(work.parent)
print("survivors/setup errors:", bad)
sys.exit(1 if bad else 0)
