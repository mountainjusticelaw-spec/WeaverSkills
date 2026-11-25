# D9 — Technology and Integration Blueprint

Maturity labels: **PROVEN** (widely used in production legal/enterprise settings), **BUILT-TESTED** (in this package), **EXPERIMENTAL** (works in pilots; reliability not established for court use), **PROPOSED**.

## 1. Component map
| Layer | Component | Maturity | Notes / risks |
|---|---|---|---|
| Reasoning | Frontier LLM with long context, run under this skill | PROVEN (general) | Must be paired with verification; never sole source of law |
| Deterministic | `ga_deadlines.py`, `authority_db.py`, benchmark scorer | BUILT-TESTED | Rule data accuracy is the risk — ledger-driven |
| Authority store | PostgreSQL + JSONB per D4; citation-edge table | PROPOSED | Seed JSONL exists |
| Retrieval | Hybrid BM25 + embeddings + cite lookup; rerank by binding/tag/treatment | PROVEN pattern / PROPOSED here | Must report "not found" instead of nearest neighbor |
| Citator | LexisNexis Shepard's via attorney (Protégé) | PROVEN, manual | No API in this environment; batch via Brief Analysis if licensed |
| Primary-law sources | Justia annotated Code, legis.ga.gov, SCOGA/COA sites, CourtListener API | PROVEN | Justia lags official Code; confirm against legis.ga.gov for new Acts |
| Document ingestion | OCR (Tesseract/cloud OCR), PDF text extraction, page-anchored chunking | PROVEN | OCR errors on handwritten/low-quality scans — keep page images linked |
| Transcript alignment | ASR on body-cam/jail-call audio with timestamps; speaker diarization | EXPERIMENTAL for evidentiary use | Never quote ASR as testimony; verify against audio |
| Video analysis | Frame extraction, timestamp/OSD reading, metadata (ffprobe/exiftool) | PROVEN tools / EXPERIMENTAL inference | Clock drift and time zones must be measured, not assumed |
| Digital forensics interface | Import Cellebrite/AXIOM report exports (read-only); hash verification | PROVEN (exports) | Analysis of raw images requires a qualified examiner |
| Synthetic media detection | Deepfake/AI-generated media classifiers | EXPERIMENTAL | Not reliable enough for admissibility opinions; expert required |
| Matter management | Clio (matters, calendars), Dropbox/Box (files) via official APIs/MCP connectors | PROVEN APIs / PROPOSED integration | Least-privilege scopes; read-only by default |
| Docket monitoring | Clerk portals / PeachCourt / eFileGA; scheduled checks | PROPOSED | Coverage varies by county; no universal API |
| Calendar | Google/Outlook calendar write of VERIFIED deadlines + TARGET reminders | PROVEN | Only VERIFIED or attorney-approved dates written as deadlines |
| Secure memory | Per-matter encrypted store; firm-level knowledge base for public law only | PROPOSED | Never mix matter data into shared/public stores |
| Evaluation | Benchmark JSONL + scorer + regression suite in CI | BUILT-TESTED (scorer, Vol 2) | Expand dataset with attorney-graded cases |

## 2. Data separation and security
1. **Public law store** (authorities, statutes, rules) — may sync to cloud; no client data.
2. **Matter store** — encrypted at rest (AES-256) and in transit (TLS 1.2+); access per matter; audit log; retention per firm policy and Ga. RPC 1.6.
3. **Query sanitization** — external search strings stripped of names, case numbers, addresses, DOBs; legal question only.
4. **Model/vendor terms** — use enterprise terms with no-training and zero/limited retention where available; document in a vendor register.
5. **Secrets** — API keys in a secrets manager; never in skill files or repos.
6. **Repository hygiene** — skill/package repos contain public law and code only; pre-commit scanner blocks case numbers/client names patterns.
7. **Human approval gates** — filing, client communication, calendar writes of deadlines, authority promotion to `trusted`.

## 3. Integration sequence (proposed)
1. Clio read-only: matter list, parties, key dates → intake snapshot.
2. Dropbox/Box read-only: discovery folders → Phase 1 inventory with hashes.
3. Calendar write (approved) for VERIFIED deadlines + TARGET reminders.
4. Authority DB service + retrieval.
5. Docket monitoring for Appalachian and Blue Ridge circuits first, then statewide by demand.

## 4. Cost and reliability notes
- Deterministic tools: negligible cost; highest reliability.
- Long-context review of large discovery: costly; use inventory + targeted reads; never claim full review without having read.
- Multi-agent fan-out: use only for independent inputs (D5).
