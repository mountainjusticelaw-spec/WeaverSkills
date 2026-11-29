# 0010 — Georgia statute authority ledger: slice, status tiers, and mirror-only start

- **Status:** implemented convention (design and first slice). Not accepted by the owner as policy; merging the PR would incorporate it without accepting it (decision 0003). The network question under Consequences is open.
- **Date:** 2026-11-25
- **Decided by:** the agent, for an implemented convention within Tier 1, acting on the owner's instructions relayed in the project thread: "Let's focus on my practice areas instead" and, after the plan was put to the owner, "Go".
- **Engagement:** firm-wide (Georgia criminal defense first; the owner's other practice areas follow)
- **Number note:** decision 0009 is already used on two open branches (`claude/project-thread-83mc2e` and `engagement/law-office-agents`), so this record takes 0010.

## Context

The owner asked for a Georgia statutory authority layer so agents stop citing the Code from memory. The scope the owner set is the owner's four practice areas (criminal defense, domestic, civil litigation, appeals), not the whole Code, with evaluations before breadth. The first slice is criminal DUI and implied consent plus the arrest-to-trial chain.

Two imported repositories already held patterns: the authority-record schema and source registry in `imported/repos/georgia-criminal-defense-elite`, and the authority-ledger pattern in `imported/repos/elite-georgia-civil-litigation-strategist`.

The session that built the first slice could not read the State's own files: the sandbox network policy returned 403 for `legis.ga.gov` and `georgiacommons.org`. Statute text came through connector page scrapes of the Georgia Commons mirror, and the 2026 Legislative Counsel summary was seen only in search excerpts.

## Decision

1. **One row per Code section**, as one JSON file under `skills/legal/ga-statute-authority-ledger/ledger/sections/`, with a source registry (`sources.json`) that says which URL prefixes may support which status. A standard-library checker (`scripts/ledger_check.py`) validates the ledger, seals each quoted passage with a hash, stamps outputs with a single LAW AS OF line, and judges every citation and quotation in a draft against the ledger.
2. **Three statuses, no more.** `VERIFIED` (the State's own file was read, with a file hash, and the later-act check is complete), `CONFIRMED-CHECK` (mirror text; the mirror's own currency claims are unchecked), and `LEAD` (a pointer that a section matters; no text, never citable). A row cannot carry a stronger status than its source supports, and the checker rejects a mismatch.
3. **Pinned excerpts, not whole sections**, except where a section is short enough to quote in full. Each excerpt carries the proposition it supports. No ellipses. A quotation cannot change without a deliberate reseal.
4. **Start mirror-only and say so.** All 11 retrieved rows are CONFIRMED-CHECK. No row claims an in-force date, because a mirror row can never claim one. The 10 sections that 2026 Acts are reported to have touched are LEAD stubs, because the later-act check is partial and an unresolved later act forces a row to LEAD.
5. **Agents may cite only what the ledger holds**, with a pin, and may not describe a section as "in force". Applicability by offense date or procedural date stays with the attorney.
6. **Export compatible with the imported authority tooling**: one record per excerpt and one per LEAD, in the schema `authority_db.py` reads. Checked once by validating the 105 exported records with that tool. LEAD rows export as untrusted records. The export is a snapshot to load by hand, not a synchronized copy.
7. **Status of the skill:** structurally checked only. Evaluation cases are written; no run is recorded, and a run judged by the builder would not count.

## Alternatives considered

- **Whole sections of the Code in the repository.** Rejected: large, quickly stale, and it would suggest a currency the mirror cannot support.
- **Retrieve live at draft time.** Rejected as the only mechanism: no record of what was read, no hash, and the network policy blocks the State's host.
- **Treat the mirror as VERIFIED.** Rejected: the mirror's footer (edition, hash, "current through") is its own claim, and editions differ by title.
- **Skip the LEAD stubs for the 2026 Acts.** Rejected: silence would read as "unchanged". A LEAD says "a source reports this section was touched; read it".
- **An independent evaluator agent now.** Rejected for this thread: the project instructions say not to spawn subagents unless asked, and a builder-judged run is not independent evidence. The independent run is B-093.

## Consequences

- **The ledger is a slice.** It holds 21 sections. Case law and court rules are outside it, and the skill says so in its limitations.
- **Nothing is VERIFIED until the State's file is read.** B-091. That needs either `legis.ga.gov` allowed in the environment network policy (an access change, so it needs the owner's approval under AUTHORIZATION.md) or a tool that returns the file bytes. The decision card on this question is unanswered; the work does not depend on the answer.
- **LEAD rows expire 2026-12-31** (`revalidate_by`) and then fail the citation check as stale until read (B-092).
- **Two checker defects were found and fixed during the build**, each with tests: a citation written as "Section 17-4-40", "OCGA 17-4-41" or the far end of a range passed unseen (now reported as UNREAD and failed), and `render` hid the row notes that carry section-specific cautions (now printed).
- **Six more checker gaps were found by outside code review of PR #34 and fixed with tests:** a subsection range or list after a citation (`§ 17-5-30(a)-(c)`, `(a), (b)`, or a hyphen-joined second section) was judged only at its first element and passed (now UNREAD); `render`, `quote-check` and `export` used quoted text from a row whose seal did not match or was missing (now refused, exit 2); a future `retrieved_on`, `read_on` or `in_force_as_of` was accepted (now an error; `in_force_as_of` is the date the later-act check covers, so it is bounded by the day of the check, not by the read date); a malformed `--today` exited 1, as a finding, instead of 2; a non-UTF-8 ledger or draft file crashed instead of reporting an input error; and a pin separated from its section number by a space or line break (`§ 17-5-30 (a)`) was dropped, so a wrong pin on a full row passed as OK and on an excerpts-only row only warned (now read as the pin). Each is reproduced on a scratch copy before the fix.
- **Three more gaps in the same reader were fixed with tests, two from a second round of outside review and one found while checking that fix:** a range written with a Unicode hyphen, minus sign or dash, or a slash (`§ 17-5-30(a)‑(c)`, `(a)/(b)`), was not recognized as a range and passed with only the first subsection judged; pins written with a space between groups (`§ 17-5-30 (a) (b)`) were read as the one nested pin `(a)(b)`, so a sibling subsection never reached the range check, and a pin could be pulled from the start of the next line or paragraph; and a space before a hyphen between two sections (`§ 17-4-20 -17-4-25`) passed with only the first section judged. Now only the first group of a pin may be spaced, a group after a space or one line break that follows the pin is UNREAD, a blank line ends a citation, and a hyphen between sections is caught with or without spaces. The cost is fail-closed: a citation that ends a line with no punctuation, followed by a line that opens with `(1)`, is reported UNREAD, and the attorney adds punctuation. Reproduced on the previous head before the fix.
- **Two more gaps were fixed with tests, both from a third round of outside review (Cursor Bugbot on head `1afaf57f`), each reproduced on a scratch copy first:** a hyphen-joined chain of sections passed unseen unless it was a clean two-section range written with a `§` symbol: `§ 17-4-20-17-4-25-17-4-30` was judged only at its first section, and `Section 17-4-20-17-4-25` or a bare `17-4-20-17-4-25` found no citation at all and exited 0, because the reader refused any section-shaped number that touched a hyphen. A chain is now one UNREAD finding however many sections it joins. A number after a dash counts as a further section only if no digit or letter follows it, so a date (`03-03-2026`), a phone number or a Bates number is still left alone. Second, `quote-check` treated what follows a pin's groups as a qualifier only when a lowercase `sentence` appeared in it, so `(a) Sentence 2` or `(a) sent. 2` fell back to the base pin `(a)` and accepted a quotation from sentence 1, and a pin such as `(f)(1) proviso` accepted a sentence of the same paragraph. Now a bare `(a)` still covers all of (a), but anything written after the groups must match the excerpt's own wording, ignoring case and spacing; the groups themselves stay case-sensitive, since `(a)` and `(A)` are different levels. A pin with no groups, such as `full text`, must match exactly, as before.
- **No behavioural evaluation yet.** The catalog status stays `structurally-checked` until B-093 records an independent run.
- **Thin practice-area workflow skills are deferred** (B-094) until the evaluation passes.
- **Statute text stays in this private repository** for the firm's own use; it should not be copied into a public location.

## Evidence

- `skills/legal/ga-statute-authority-ledger/` (checker, 161 unit tests, 21 rows, `references/ledger-format.md`, `evals/cases.md`).
- `python3 -B scripts/ledger_check.py validate` reports 21 rows: 0 VERIFIED, 11 CONFIRMED-CHECK, 10 LEAD.
- `verify-capture` matched all 95 excerpts verbatim against the page text each connector scrape returned. That shows the quotations match what the connector returned, not that the mirror matches the State's text.
- The imported `authority_db.py validate` accepted the 105 exported records.
- Mutation checks on scratch copies of the checker: 12 of 12 earlier mutations and 6 of 6 for the UNREAD logic were caught by the tests. For the first five review fixes, the new test file was run against the checker as it stood before them: 15 distinct tests fail (36 failures and 6 errors counting subtests); for the sixth, 5 of the 7 added tests fail against the previous commit, and the two guard tests (a year or prose in parentheses is not a pin) pass on both, as intended; for the seventh to ninth gaps, 6 of the 7 added tests fail against the previous commit, and the seventh, which checks that a date after a dash is not read as a second section, passes on both as a guard; for the tenth and eleventh gaps, 4 of the 5 added tests fail against the previous commit, and the fifth, which checks that phone numbers, dates and a Bates number are not read as section chains, passes on both as a guard.
- Retrieval notes recorded in `ledger/sources.json` (the 403, the connector route, and the sentence-pin counts).
