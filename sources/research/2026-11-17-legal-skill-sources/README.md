# Legal skill sources reviewed 2026-11-17

Owner request (2026-11-17): assess `ThomasMoreAI/legal-skills-open`, then import the Georgia civil skills it mirrors and run their tests. Mid-task the owner also sent CaseMark's `skills/legal` folder and two CaseMark skills for assessment. Researcher: Claude (claude-opus-5-5), cloud session. Evidence labels follow OPERATING.md section 9.

## 1. ThomasMoreAI/legal-skills-open — reject as a source, use as an index

Inspected at `2896ce4c0ca1632b43efb29647c2811eadc89247` (2026-10-13).

- **Verified (counted in a clone):** 20,293 SKILL.md files, of which 14,903 (73%) have one author (Klotzkette, mostly German) and 1,676 are US skills (21 criminal). It has no Georgia criminal skills; the 23 Georgia skills are codearranger's civil set.
- **Verified:** it is a lossy mirror. It drops plugin-level scripts and evals. Example: `ga-deadlines-codearranger` names `scripts/case-calendar.py`, which the mirror lacks and upstream has. A heuristic scan found 4,525 of 13,791 local file references in mirrored SKILL.md bodies pointing at missing files.
- **Verified:** only 3,569 of 20,293 skill folders carry their own LICENSE file; frontmatter licenses are all permissive. Upstream licenses checked directly: CaseMark/skills Apache-2.0, codearranger/claude-legal MIT.
- **Verified (read):** `.claude/agents/skills-extractor.md` is a scraper for the lawve.ai marketplace; some bundled scripts call api.openai.com. Nothing was executed.
- **Judgment:** never install from this mirror; retrieve from the original author's repository.

## 2. codearranger/claude-legal `plugins/ga-court-docs` — imported

Pinned at `ff9c340dc41afaee282de804db6ef0a481776b4d` (2026-10-09). All 26 skills retrieved to `skills/legal/` with `scripts/upstream.py`, read in full, adapted, and structurally checked. Per-package records: each `INSPECTION.md` and `CHANGES.md`.

**Verified, by running code** (`scripts/test_ga_court_docs.py`, 26 tests, expected dates computed by hand):

- `case-calendar.py` counted year-based periods as fixed day counts. Six years from 2019-03-15 returned Fri 2025-03-14, one day before the anniversary; one year from 2027-03-01 returned 2028-02-29. Repaired on this branch; the tests now pass.
- Holiday table, roll-forward, sub-7-day exclusion, mail days, and CLI errors behave as the skill describes.
- `format-check.py` enforces paper, margins, spacing, font, color, and footer pagination as described. It does **not** check line numbering, although `ga-quality-check` says it does.
- Upstream has a pytest suite for ten other states' calendars and none for Georgia.

**Verified against the package's own bundled law text:**

- USCR 6.4 governs motions to compel discovery, but four skills cite it as the authority for setting hearings by Rule Nisi. A correction note was added.
- `ga-first-30-days` omitted the § 9-11-55(b) readiness condition. Repaired.

**Verified against official court and clerk websites (2026-11-17):**

- Fulton Superior assigns civil e-filing to Tyler's eFileGA (standing order filed Sept. 2, 2025); the AOC chart also lists PeachCourt as available.
- Cobb Superior has used PeachCourt since Oct. 1, 2018, and added Tyler as a second option on July 13, 2026.
- Gwinnett State and Superior civil e-filing is mandatory through Odyssey eFileGA.
- The skills contradicted each other on these points; a correction note was added to five of them.

Sources: [Fulton Superior e-file order](https://www.fultonsuperiorcourtga.gov/sites/default/files/judges/25EX001498%20-%20Standing%20Order%20Regarding%20Electronic%20Filing%20For%20Civil%20Cases.pdf), [AOC e-file chart](https://georgiacourts.gov/efile-court-records/), [Cobb Superior clerk](https://superiorcourtclerk.cobbcounty.gov/), [Gwinnett courts eFileGA](https://gwinnettcourts.com/).

**Verified (Descrybe legal research index):** eight Georgia cases cited across the skills resolve to the cited Ga./Ga. App. and S.E.2d volumes and pages:

- *Lau's Corp. v. Haskins*
- *Stokes v. Stokes*
- *Hill v. American Express*
- *Nyankojo v. North Star Capital*
- *Wirth v. CACH*
- *Rutledge v. Gemini Capital*
- *Bowen v. Savoy*
- *Harwell v. Harwell*

Holdings and later treatment were not checked.

**Verified (read):** upstream lists 102 `references/` files across 24 skills that it never shipped. A note was added to each affected skill.

**Source-reported, not verified:**

- The statute snapshot is labeled "Current as of March 28, 2024".
- Court rules came from courtrules.net, a mirror that upstream warns can interleave LLM-generated summaries; none were found in the captured rules.
- Day counts for dispossessory and garnishment windows, county addresses, judge counts, and standing-order terms were not checked.

**Open questions for the owner:**

- Whether the office wants line-numbered pleading paper by default (B-077).
- Whether to report the repaired defects upstream (B-080); that is an outward communication and needs approval.

**Status:** structurally checked; not evaluated (B-078); not installed.

## 3. CaseMark/skills — candidates only

Inspected at `f6446270e398d005cf996c6953d02667d534b48a` (2026-11-05). Apache-2.0 for the whole repository.

- **`skills/legal` (verified, counted):** 885 skills, median 5.8 KB. 535 mark unverified citations `[VERIFY]` and 5 mention case.dev. None is Georgia-specific. Duplication is heavy: 160 summary skills, 23 deposition variants, and two criminal-case summaries.
- **Judgment:** do not import the folder. The shortlist for owner choice (B-079):
  - `body-camera-incident-summary`
  - `deposition-summary-page-line`
  - `deposition-impeachment-builder`
  - `cross-exam-summary`
  - `bail-hearing-summary`
  - `criminal-case-summary` as a base, adapted with a Georgia section and with the charge-to-evidence crosswalk from `criminal-summary`
- The federal drafting skills (`suppress-evidence`, `motion-in-limine`, `sentencing-memorandum`) are pattern sources only, because they would compete with the office's Georgia criminal-defense skills.
- **`skills/casedev/transcription` (read in full):** a command reference for CaseMark's paid case.dev cloud service. Using it needs a CLI install, an API key, and uploading recordings to a third party. That means spending, credentials, and client material leaving the office, each of which needs the owner's approval. Not imported; logged as a candidate.

## 4. lexifina/global-law — United States, Georgia, and Georgia appellate (reference corpus, not skills)

The owner sent the `united-states`, `georgia`, and `georgia-appellate` folders. These folders are an index (CC0). Each points to separate corpus repositories, read here as shallow, blob-less clones; no tool was run.

| Repository | Revision | What it holds (verified unless noted) |
|---|---|---|
| lexifina/global-law | `01bd576` (2026-11-17) | Index for 208 US repositories, plus `tools/mcp_server.py` (stdlib, read-only; README read, code not) and a hosted MCP endpoint (source-reported: no key, logs tool and duration but not arguments) |
| lexifina/united-states-georgia-law | `eb16a39` (2026-11-13) | The whole O.C.G.A. (statute text, annotations excluded) and the 1983 Constitution as published in the **2025 supplement**, one file per section; 28,711 files, about 54 MB. Source: Georgia Commons CC0 corpus, retrieved 2026-10-30; Lexifina states the wording was not changed. Current text only, no history |
| lexifina/united-states-georgia-caselaw | `1e5d582` (2026-11-09) | 70,353 Supreme Court of Georgia (and older Georgia court) decisions from the Caselaw Access Project, OCR text, headnotes excluded; **ends in 2019** (760 decisions that year, none after) |
| lexifina/united-states-georgia-appellate-caselaw | `4ed76ab` (2026-11-10) | 101,981 Court of Appeals of Georgia decisions, same source; **ends in 2019** |

The index also lists Eleventh Circuit (56,171 decisions) and district-court (28,817) case law, both CAP-based and pre-2019, and the current US Code and CFR. Lexifina's own coverage table (verified, `united-states/README.md`, 2026-11-13) shows these gaps:

- no published decisions after 2018;
- no federal or Georgia court rules;
- no US Constitution text.

**Spot checks:**

- **Verified:** O.C.G.A. § 9-11-55 is word-for-word identical (367 words) to the FindLaw snapshot in `ga-law-references`.
- **Verified:** § 44-7-51(b) confirms the 7-day dispossessory answer with weekend and holiday roll-forward.
- **Verified:** § 15-10-2(a)(5) confirms the $15,000 Magistrate cap.
- **Verified:** § 9-11-12 contains the subsection (j) stay of discovery.
- **Verified:** the cases cited by the ga-court-docs skills are present: *Lau's Corp.*, *Stokes*, *Hill*, *Nyankojo*, *Wirth*, and *Rutledge*. *Bowen v. Savoy* (2020) is absent because coverage ends in 2019.
- **Open question:** whether the 2025-supplement § 19-6-15 reflects the revision that ga-family-law says took effect 2026-01-01. The text carries no date marker; check it against legis.ga.gov.

**Judgment:**

- The Georgia statute corpus is the best open, current O.C.G.A. text found so far. It is newer (2025 supplement) and complete, where `ga-law-references` carries a partial FindLaw snapshot labelled March 2024. It is a strong candidate to replace that snapshot and to give the office's Georgia criminal skills Title 16 and Title 17 text (B-064).
- The case-law corpora are useful for pre-2019 research and citation checks. They cannot show current law and must not be the only check of good law.
- The hosted MCP server is the easy route, but every query leaves the office. A self-hosted copy of the stdio server keeps queries local. Either connection is an owner decision (B-065).

**`resolve_citations` (owner link to FEATURES.md):** it reads every citation in a text, up to 50,000 characters and 100 provisions.

- **Verified (read `tools/mcp_server.py` at `01bd576`; not run):**
  - **US Code:** resolves each section with its in-force state on a date.
  - **US reporter citations:** looked up in the case law served, so Ga., Ga. App., and S.E.2d citations resolve only for decisions through 2019.
  - **O.C.G.A.:** citations are detected (an `O.C.G.A. §` pattern exists) but answered as **not held**. The code comment says "global-law holds no state's statutes", which predates the Georgia statute repository.
- **Judgment:** for a Georgia brief it can check federal statute cites and pre-2019 Georgia case cites, but not Georgia statute cites or anything decided since 2019. It does not replace a current citator check.
