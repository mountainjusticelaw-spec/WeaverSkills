# Evidence-ingest candidate inspection — 2026-10-31

Owner brief (2026-10-31): improve document ingestion and source-linked extraction; inspect four named repositories as candidates, not adopted dependencies. Inspector: Claude (Opus 5.5), cloud session. Labels follow foundation/OPERATING.md section 9.

## Method

Shallow clones (`git clone --depth 1`) into session scratch, one empty directory per repository; no candidate code executed, imported, or installed. Read: README, license and notice files, dependency manifests, and the modules named below. Everything here is **Verified** by reading at the stated revision unless labelled otherwise.

## Summary

| Repository | HEAD SHA / last commit (UTC offset as recorded) | License (file SHA-256) | Kind | Disposition |
|---|---|---|---|---|
| [shcherbak-ai/contextgem](https://github.com/shcherbak-ai/contextgem) | `c4810412cdb6648c38d114d152711a18a989c7ea` / 2026-10-28T21:06:33+01:00 | Apache-2.0 (`2c8a3544…`), with NOTICE | Python library (v1.5.0), LLM-driven extraction | **Pattern adopted, library not used** |
| [Exculpata/exculpata](https://github.com/Exculpata/exculpata) | `bd9fb6156fce7dfd571699cc1d848501a35476df` / 2026-10-31T20:56:21+00:00 | Apache-2.0 (`cfc7749b…`), NOTICE, THIRD_PARTY_NOTICES, CLA | Self-hosted discovery-review application (v0.1.0b1) | **Patterns adopted, code not reused** |
| [janderswag/docuchat.app](https://github.com/janderswag/docuchat.app) | `f37a93ec344d93c5d456c84ad954942687779be2` / 2026-07-12T20:56:45-04:00 | MIT (`6411908b…`) | Self-hosted document-chat application | **One function adapted** (`_norm_map`, MIT notice carried) |
| [vanGodLEE/CiteOrDie](https://github.com/vanGodLEE/CiteOrDie) | `09be59a56666ea52bb7a6570617df36f3cbaf45c` / 2026-02-15T14:54:58+08:00 | MIT (`826dcbc0…`) | Clause-extraction application (LangGraph, MinerU/PageIndex, LLM) | **Rejected as a pattern** (fuzzy evidence binding) |

Exculpata's last commit is the same day as this inspection; it is moving quickly. Any later reuse must re-pin and re-read.

## contextgem

- Dependencies (pyproject): litellm 1.105.2 (pinned), openai 2.54.0, genai-prices, wtpsplit-lite, onnxruntime (3.14), pydantic, jinja2, and others. Needs an LLM provider for extraction: network and, for hosted models, paid calls.
- Read: `contextgem/internal/base/models.py` (reference assignment, around lines 2770–2860), `contextgem/public/paragraphs.py` (paragraph `page_numbers`).
- Finding: prompts enumerate paragraphs and sentences with IDs (`P<n>`, `S<n>`); the model returns IDs; each extracted item's value is the referenced unit's `raw_text`, and invalid IDs are rejected. The cited passage therefore always exists in the source. Page numbers on paragraphs come from Docling conversion.
- Not addressed: whether the unit supports the extracted claim (the model's justification is free text), OCR coverage, source versioning.
- Use: the pattern "cite addressable source units; take passage text from the record" informs `evidence-ingest` segments. No code copied.

## exculpata

- Dependencies (pyproject core): fastapi, starlette, uvicorn, pypdf 6, pydantic, jinja2, jsonschema, authlib, argon2-cffi, httpx, webrtcvad-wheels (pinned 2.0.14); optional postgres and sentence-transformers.
- Read: `src/case_intelligence/pdf_extract_helper.py` (sandboxed per-page pypdf extraction with CPU, memory, file-size limits; `%PDF-` signature check; encrypted and page-limit errors; per-page `image_coverage`), `citation_highlight.py` (low-content OCR runs shown but not marked as support), `assertion_service.py` (assertion statuses `needs_review|confirmed|disputed|dismissed`; supporting vs competing accounts; support ids invalidated when "the original passage changed"), `claim_evaluation.py` (`verify_output`, exact-span vs ordinary verification paths), `matter_analysis.py` (references carry `source_version_id` and `excerpt_digest`), `exact_search.py` (NFC + casefold tokenization; phrases never cross extracted units), and `grep` of `needs_ocr` and tesseract use in `pilot_uploads.py` and `extended_extract.py`.
- Use: per-page records with image evidence; a page state for "needs OCR"; review status separate from support; version and digest on references; no cross-unit matching. Code is coupled to the workbench store and web app, so nothing was copied. The resource-limited subprocess for untrusted PDFs is noted as a later hardening step (not in this slice).

## docuchat.app

- Dependencies (`pipeline/requirements.txt`): pymupdf 1.27.2.3, docling 2.104.0, lancedb, fastapi, uvicorn, httpx, pytesseract 0.3.13, python-docx, cryptography, and others; Ollama for models.
- Read: README, `pipeline/verifier.py` (125 lines, file SHA-256 `c8e9b843…`).
- Finding: a mechanical, model-free check that a cited span is a substring of a retrieved chunk after symmetric normalization, with a map from normalized characters back to raw offsets. It labels a successful substring match "verified".
- Use: `_norm_map` adapted under MIT with attribution (`skills/research/evidence-ingest/THIRD_PARTY_NOTICES.md`): added NFKC, casefold, dash folding, and an optional line-wrap dehyphenation pass. Its "verified" label is not used; a match is reported as a passage match only.

## CiteOrDie

- Dependencies (`backend/requirements.txt`): langgraph, langchain, langchain-openai, fastapi, openai, tiktoken, PyPDF2, pymupdf, pdfplumber, sqlalchemy, and others; MinerU or PageIndex parsing.
- Read: README, `backend/app/tools/clause_text_matcher.py` (409 lines).
- Finding: evidence location falls through exact → `SequenceMatcher` ratio ≥ 0.85 → substring → keyword overlap ≥ 0.70, and its headline metric counts any of these as "evidence bound" (README reports 84.5 % binding, source-reported). A paraphrase or a different sentence sharing keywords can be bound as evidence.
- Use: none. Recorded as a counter-example; `evidence-ingest` has a regression test that a one-word change does not match.

## Decision

Build a focused local implementation (`skills/research/evidence-ingest`, `skills/research/evidence-ingest-legal`) on pypdf plus optional system OCR, reusing one MIT function and the patterns above. Reasons: none of the four is a small, LLM-free, page-accounting library; the two Apache-2.0 projects are applications or LLM frameworks whose adoption would add network, paid calls, or a large stack without closing the demonstrated gap (see `skills/research/evidence-ingest/references/gap-and-design.md`).

Scratch clones were not committed and were discarded with the session.
