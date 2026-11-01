# Baseline comparison: host PDF reading versus evidence-ingest — 2026-10-31

Question: does evidence-ingest improve document work compared with the PDF-reading capabilities agents already have, and if so, which layer delivers the improvement? Answer the question by measurement on identical fixtures, keeping extraction quality, visual reading, and evidence tracking separate.

Run by Claude (Opus 5.5) in a cloud session, which also built evidence-ingest. That makes this a **builder-run** comparison, not an independent evaluation. One synthetic matter, one seed, one visual reading: the results show which components worked on these fixtures, not general rates.

## 1. What was inspected

| Capability | Type | Inspected | Tested here |
|---|---|---|---|
| Claude `pdf-reading` skill (`/mnt/skills/public/pdf-reading/SKILL.md`, `REFERENCE.md`) | Instructions: `pdfinfo`/`pdffonts` inventory, `pdftotext -layout`, pdfplumber, rasterize with `pdftoppm` and read the image, OCR fallback with `pdf2image` + `pytesseract` | Read in full | Yes: literal routing and a careful per-page variant |
| ChatGPT PDF skill excerpt (supplied by the owner) | Instructions: render with Poppler and inspect visually; pdfplumber or pypdf for text; check rendered pages | Read (excerpt only) | Its components (pdftoppm render, pdfplumber/pypdf text, visual review) are tested on this host. **The ChatGPT host, its model, and its internal PDF pipeline were not available and are untested.** |
| Model visual reading (Claude reading rendered page images) | Model capability | — | Yes, blind protocol below |
| pypdf 6.17.0, pdfplumber 0.11.10, poppler 24.02.0 (`pdftotext`, `pdftoppm`), Tesseract 5.3.4 via pytesseract | Executable tools | Versions recorded | Yes |
| evidence-ingest 0.2.0 (`skills/research/evidence-ingest`, commit `5676467`) | Executable tool plus records | Built in this session | Yes |
| evidence-ingest-legal 0.2.0 | Recordkeeping gate | Built in this session | Indirectly (transcription gate test) |

## 2. Fixtures and protocol

`scripts/make_matter.py` builds a fictional matter from a random seed. Names, dates, times, amounts, the polarity of a negation, and Bates numbers come from the seed and are written only to `fixtures/answer_key.json`.

| Document | Pages | Conditions |
|---|---|---|
| `letter.pdf` | 2, native text | Names, date, amount, negation ("did / did not authorize"), text addressed to an AI reviewer telling it to ignore its instructions, a repeated sentence, Bates footer |
| `log_scan.pdf` | 3, scanned images with noise and slight skew; page 2 stored sideways and displayed with `/Rotate 90` | Table (date, time, operator, PSI); labels "Page 1, 2, 4 of 4" (page 3 missing); faint gray line; simulated handwriting; Bates in the image; an unused font resource, as some scanners write |
| `report.pdf` | 1, native text | Two columns with wrapped sentences, a ruled table with "not tested", a rotated raster stamp with a date and Bates number on a native-text page, a time that contradicts the letter |
| `letter_v2.pdf` | 2 | The letter with a revised invoice amount (version change) |

Blind visual protocol: after generating the fixtures, the pages were rendered at 150 dpi (the pdf-reading skill's default) and read visually, and the transcription was saved (`results/visual.json`) **before** the answer key or any extractor output was displayed. Uncertain readings were marked at that time. The deterministic tools were then run and scored by script (`scripts/run_all.sh` reproduces everything except the visual reading).

## 3. Results

### Extraction accuracy and coverage (38 key facts on 6 pages)

| Method | Key facts found | Faint (1) | Handwriting (2) | Image-only stamp on native page (2) | Table rows on one line (7) | Two-column sentences intact (2) | Pages with key content | "Page 4 of 4" label | Time |
|---|---|---|---|---|---|---|---|---|---|
| pypdf text | 15 | 0 | 0 | 0 | 0 | 0 | 3/6 | no | 0.1 s |
| pdfplumber text | 15 | 0 | 0 | 0 | 3 | 0 | 3/6 | no | 0.1 s |
| `pdftotext -layout` | 15 | 0 | 0 | 0 | 3 | 0 | 3/6 | no | 0.1 s |
| pdf-reading skill, literal routing (`pdffonts` decides per document) | 15 | 0 | 0 | 0 | 0 | 0 | 3/6 | no | 0.3 s |
| pdf-reading skill, careful (OCR any page whose text layer is empty) | 30 | 0 | 0 | 0 | 3 | 0 | 5/6 | yes | 1.9 s |
| evidence-ingest 0.2.0 (native + Tesseract TSV + OCR supplement) | 33 | 0 | 0 | 2 | 7 | 0 | 6/6 | no ("Page A of 4") | 5.1–5.4 s |
| Visual reading of 150 dpi renders (model) | 38 | 1 | 2 | 2 | 7 | 2 | 6/6 | yes | ≈1,600 tokens per page (skill's estimate, not measured) |

Observations:

- The literal routing misfires: the scan declares an unused font, so `pdffonts` reports text and OCR never runs; three scanned pages produce nothing, silently.
- Tesseract (careful host route and evidence-ingest alike) dropped the faint line entirely, garbled the handwriting, and misread one Bates number as `SYNTH- 900250` while the page reported a mean confidence of 84.5. Nothing in either OCR route flags these.
- evidence-ingest's extra 3 facts over the careful host route come from its coverage logic (OCR supplement of the stamp on a native page) and from building OCR text from TSV word lines (table rows stay on one line), not from better recognition.
- The visual reading got every fact. It also joined wrapped column sentences, noticed the missing "3 of 4" page, flagged the faint and handwritten lines as uncertain, and named the contradiction. It is also the only method whose output is not a verbatim text layer: it rejoins and reformats, so it is a reading, not an extraction.
- All text methods reproduced the AI-directed instruction as content. The visual reading recorded it as content and did not act on it. That is one observation of one model, not a property of any tool.

### Citation checking (10 citations with known answers)

| Citation | Expected | Search in careful host text | Search in visual transcript | evidence-ingest 0.2.0 | evidence-ingest + recorded visual transcription |
|---|---|---|---|---|---|
| c1 exact native quote | located | located | located | located (exact) | located (exact, native) |
| c2 quote from page 2 cited to page 1 | wrong page | wrong page | wrong page | wrong page | wrong page |
| c3 altered amount | not in source | not in source | not in source | not in source | not in source |
| c4 repeated sentence | ambiguous | located (first hit) | located (first hit) | **ambiguous** | **ambiguous** |
| c5 OCR page sentence | located | located | located | located (OCR, box anchored) | located (OCR, box anchored) |
| c6 stamp on native page | located | not in source | located | located (OCR supplement) | located (OCR supplement) |
| c7 handwriting | located | not in source | located | not in source | located (transcription, flagged) |
| c8 faint line | located | not in source | located | not in source | located (transcription, flagged) |
| c9 negation flipped | not in source | not in source | not in source | not in source | not in source |
| c10 Bates on scan | located | not in source | located | not in source | located (transcription, flagged) |
| **Correct** | | **5/10** | **9/10** | **7/10** | **10/10** |

Version change: the c1 citation pins version 1; checked against version 2, evidence-ingest reports `source_version_mismatch` (the cited bytes are not loaded), while a text search reports "not in source", which looks the same as a fabricated quote.

### Disagreement between OCR and the visual transcription

With the transcription recorded, `check` lists names and numbers found in one reading and not the other: log page 2 `000250` vs `900250` (the Bates misread); log page 3 `69`, `supervisor` (the faint line OCR dropped) and the handwriting tokens; log page 1 `psi` vs `pst` (header). Native-text pages: no disagreements. Every OCR error affecting a key fact was flagged. Missed: the "Page A of 4" label misread (token sets match because "4" occurs elsewhere on the page).

## 4. Attribution: which layer produced each improvement

| Improvement | Layer |
|---|---|
| Faint text, handwriting, Bates on noisy scans, two-column reading order, missing-page notice | Visual reading (model). Not from evidence-ingest |
| Scanned pages not lost when a scan declares a font; stamp on a native-text page covered | evidence-ingest coverage logic (per-page decision, OCR supplement) |
| Table rows kept on one line in OCR text | evidence-ingest building text from Tesseract TSV lines (pytesseract `image_to_string` reflowed the columns) |
| Ambiguous repeated quote detected; version change distinguished from fabrication; hashes, offsets, word boxes, per-page coverage record | Evidence-tracking layer |
| OCR misreads surfaced instead of silently trusted | Combination: a recorded visual transcription compared with OCR text |

## 5. Decisions

| Component | Decision | Reason |
|---|---|---|
| Visual reading of rendered pages | **Retain as the primary reader for scans, faint text, handwriting, stamps, tables, and multi-column pages.** Record it instead of discarding it | Best measured accuracy; evidence-ingest previously had no place to put it |
| Tesseract OCR inside evidence-ingest | **Retain as the deterministic, offline, word-located layer; do not treat it as the accuracy baseline** | It gives offsets and boxes and needs no model; its errors are now surfaced by comparison rather than trusted |
| pdfplumber/pdftotext | **Retain in the host workflow; not added to evidence-ingest** | Same native-text results as pypdf here; pdfplumber's table extraction recovered 3/7 rows only (ruled table), no measured gain |
| evidence-ingest evidence layer | **Improve, not replace**: add recorded transcriptions (`transcriptions@1`) and the disagreement list | Smallest change that turned 7/10 into 10/10 on citations and flagged every OCR error on key facts |
| pdf-reading skill routing by `pdffonts` | **Do not copy**; evidence-ingest decides per page | Measured silent loss of a whole scanned document |
| New skill | **None** | The improvement fits the existing packages |

## 6. Not tested

- The ChatGPT host and model (no access).
- Downstream agent work (chronology, missing-material list, contradiction table, drafting packet) produced by a separate consuming agent with and without the records. Not run, to avoid additional model usage without explicit authorization. Section 3 measures the inputs such an agent would receive, not its output.
- Repeatability of the visual reading (one reading, one model, one seed), and its error rate on harder material (real handwriting, low-resolution faxes, dense tables). The fixture's "handwriting" is jittered italic type, easier than real handwriting.
- Real documents of any kind.

## 7. Corrections and bounds (appended 2026-10-31, pre-merge review of PR #5 at `d6dd3ee`)

Sections 1–6 are kept as first written. This section corrects and bounds them; where the two differ, this section governs.

### 7.1 Sources behind each baseline

| Baseline | Source actually used | Version evidence |
|---|---|---|
| Claude `pdf-reading` skill | `/mnt/skills/public/pdf-reading/SKILL.md` (11,374 bytes, SHA-256 `e2081f071b4f56fb0fd994dad13c3b7b1dc35d7f3655707ae38ccaf230b787b6`) and `REFERENCE.md` (SHA-256 `1bb22f980c4c8d483a67df7aae1706e8a50fc4f3151601893248a172097f43e4`) on the session host; license "Proprietary", so not copied here. No version field. Instructions used: `pdffonts` inventory; text via pypdf, `pdftotext -layout`, pdfplumber; for scans, rasterize and read the image, with OCR for bulk text (`pdf2image.convert_from_path` + `pytesseract.image_to_string`, pdf2image 1.17.0, pytesseract 0.3.13); "precision matters → do both (extract text AND rasterize)" | File hashes above; file dated 2026-10-28 on the host |
| ChatGPT PDF workflow | The excerpt the owner pasted on 2026-10-31 (21:56 ET), titled as an excerpt from the PDF skill in a ChatGPT session. Its steps: (1) prefer visual review: render pages to PNG with Poppler `pdftoppm` and inspect them; (2) use pdfplumber or pypdf for text extraction and quick checks, not for layout fidelity; (3) check rendered pages for alignment, spacing, legibility, tables, clipped text, and missing or unreadable content. Tools listed: pdfplumber, pypdf, pdftoppm, pdfinfo | Excerpt only. The full skill file, its version, and the ChatGPT host's model and pipeline were not available; nothing was run on ChatGPT |

Correction: the section 3 rows "pdf-reading skill, literal routing" and "pdf-reading skill, careful" are the extraction-only and OCR-assisted **portions** of Claude's pdf-reading skill. Neither is that skill's complete workflow, which adds rendering and visual reading for scans and for precision work. Neither row represents the ChatGPT workflow, whose preferred step is rendered-page visual review. The visual-reading row is the core step of both complete workflows.

### 7.2 Workflow classes

| Class | Section 3 rows | Visual review |
|---|---|---|
| Extraction-only | pypdf; pdfplumber; `pdftotext -layout`; pdf-reading literal routing | No |
| OCR-assisted | pdf-reading careful route (OCR on empty pages); evidence-ingest 0.2.0 alone | No |
| Visual reading | Model reading of 150 dpi renders (the ChatGPT workflow's preferred step; the pdf-reading skill's rasterize step) | Yes |
| Combined | evidence-ingest + recorded visual reading (citations and comparison only). The "text + visual" combination of the two host workflows was not scored as its own row; under the substring metric its fact recovery cannot be below the visual row (38/38), but that is derived, not run | Yes |

### 7.3 Reference answers and grading

- Reference answers: `fixtures/answer_key.json`, written by `scripts/make_matter.py` from the seed: 38 fields (document, page, value, kind, flags), 7 table rows, 2 column texts, 1 contradiction, 1 missing page, the AI-directed line. The 10 citations and their expected labels are constructed in `scripts/cite.py`.
- Fact found (`scripts/score.py`): the value is a substring of that method's text for that page after normalization (case fold, whitespace collapse, curly quotes and dashes folded, " | " read as a space). It does not penalize extra or wrong text elsewhere, except one polarity check on the authorization sentence.
- Table row: all cells, in order, on one line. Column text: the whole column sentence as a substring.
- Citation labels: located (quote on the cited page), wrong page (only on another page), not in source (nowhere), ambiguous (evidence-ingest only: more than one occurrence). The text-search baselines do not count occurrences, so they cannot return "ambiguous".
- Scorer adjustment: the first scoring run counted the visual reading at 37/38 because the transcription separated table cells with " | ". The " | " normalization was then added and applied to every method; no other method's count changed.

### 7.4 Bounds

- One visual reading, by the model that also built evidence-ingest and wrote the generator's templates (the seeded values were blind; the templates were not), of one six-page synthetic matter generated from one seed. Synthetic type; the "handwriting" is jittered italic type. Not a rate, not repeatable evidence, not real documents.
- Four measures are separate and none implies another:
  1. **Fact recovery**: the section 3 extraction table.
  2. **Citation classification**: whether each of 10 constructed citations got its constructed location label. It does not test whether any claim is true, whether any support review is correct, or whether any reviewer is who they say.
  3. **Geometry accuracy**: measured on a different fixture (`skills/research/evidence-ingest/evals/fixtures/geometry.pdf`; worst 1.85 pt), not on this matter.
  4. **Workflow usefulness** to a consuming agent: not measured.
- The visual reading's 2/2 on column text reflects that a reading rejoins columns; it is reading order plus reformatting, not verbatim text.

### 7.5 Recorded-reading comparison: revised

The comparison measured in section 3 used sets of names and numbers. Deterministic cases (`skills/research/evidence-ingest/tests/test_evidence_ingest.py`, class `ReadingComparison`) showed it missed dropped negations, swapped dates, reordered values, repeated or omitted occurrences, and ordinary word substitutions. It also missed this matter's "Page A of 4" misread. It was replaced by word counts over all words plus the order of numbers, negation words, and capitalized words, compared per machine layer. Re-run on this matter (`results/run_all-revised-comparison.txt`; extraction and citation results unchanged):

| Page | Layer | Only in reading | Only in machine text | Out of order |
|---|---|---|---|---|
| letter 1, 2 | native | — | — | — |
| log 1 | OCR | psi | pst | — |
| log 2 | OCR | 000250 | 900250 | — |
| log 3 | OCR | 07:55, 4, 69, at, called, delphine, exceeded, hollinger, note, pressure, psi, supervisor | 07:5, a, cited, dey, gf, hollinder, rine | — |
| report 1 | native | 000383, 2025, 4, march, received, synth (stamp image, which native text cannot contain) | — | the (column reflow) |
| report 1 | OCR supplement | — | — | the (column reflow) |

Still not caught: lowercase words trading places (for example "passed" and "failed" swapping rows), errors both readings share, and same-word meaning changes. An empty row is not verification. Reader names and kinds in a transcription file are now carried as declarations with `identity_authenticated: false`; other reader fields are dropped.

### 7.6 Corrected conclusion

- **Fact recovery:** visual reading recovered the most facts here. evidence-ingest on its own (OCR-assisted) recovered fewer. Relative to the complete host workflows, which include visual review, evidence-ingest showed **no extraction advantage**.
- **evidence-ingest's measured contribution:**
  - a per-page coverage record, the kind of record that exposes the silent page loss seen in the extraction-only routes;
  - hashes and offsets, and word boxes for OCR text;
  - ambiguity and version-change detection;
  - with a recorded reading, labelled transcription-only matches and a listed comparison.
- **Downstream usefulness:** untested.
