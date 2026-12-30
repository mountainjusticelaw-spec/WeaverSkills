# P-03 review, reviewer 3: non-legal content and Task 2 (context budget, B-242, run-8 format rules)

| | |
|---|---|
| Change under review | Commit `983d0893233ee8837c391b2015903f4ebcc551f4`: `elite-georgia-civil-litigation-strategist` 0.3.15 to 0.4.0 (PR #186, draft), against `main` at `582ed33f` |
| Reviewer | Claude (Fable 5.2), a separate agent session. It did not build the change and did not see the builder's conversation. It is the same model family as the builder, which limits independence (OPERATING.md section 8) |
| Date | 2026-12-30 |
| Materials | The plain export `/home/claude/review-983d0893` (no `.git`); `/home/claude/review-work/diff.patch` (743 lines, 13 files, read whole); `/home/claude/review-work/request.md` |
| Scope | (A) PROTOCOLS.md P-03 steps 1 to 4 on the whole change, statements of Georgia law excluded (reviewer 1 has them); (B) Task 2: context budget, BACKLOG B-242, the run-8 format rules, and where `position-building.md` can be shortened |
| Not done | No statement of law was checked against a source. No test case was run. Nothing was merged, installed, committed, pushed or posted. The export was not modified |
| Working files | All inside `/home/claude/review-work/r3/`: `copy/` (a copy of the export; every check ran there), `base/` (a second copy with the diff reversed by `patch -R -p1`, which gives the 0.3.15 tree), `tools/` (my scripts), `samples/` (shortened drafts the checker read), `*.out` (command output) |

**How to read the evidence in this report.** Unless a line says otherwise, a statement about what a file says is **Verified**: read by this reviewer on 2026-12-30 in `r3/copy` (the export of `983d0893`), at the file and line given; line numbers are from that copy. Limit: source inspection only. A statement about what an executor or a judge would do with the text is **Judgment**; no behavior was run. A number worked out from other numbers is an **Estimate**, with its basis. Two facts came from the reviewer's read-only memory of the owner's stated preferences, not from the repository; each is marked "from memory" where it is used (finding P-2 and finding P-12).

---

## 1. Disposition for the non-legal content

**Revise.** The method is within the owner's request, and every count, fingerprint and check result this reviewer could re-run reproduces (the one check not re-run, the comparison with the 2026 acts, needs the network). Five items should be fixed first. Four put two operative rules, or a rule and a critical test case, in conflict. One states as "the office's limit" something the builder's own record labels an Assumption. Each has a fix of one or two sentences.

Counts: **5 FIX-BEFORE-MERGE, 7 SHOULD-FIX, 7 NOTE.** None of the five turns on a statement of law.

Not covered by this disposition: whether the law in the method is right (reviewer 1), and whether the skill behaves as written (Task 3). No case has been run on 0.4.0.

---

## 2. Part A: findings

### 2.1 Severity scale used here

- **FIX-BEFORE-MERGE**: a statement the records do not support, or two operative rules (or a rule and a critical case) that cannot both be followed, so that merging would put the conflict on `main`.
- **SHOULD-FIX**: an omission, an ambiguity or a weak pointer that does not make two rules conflict. Fix it in this pull request, or record it as a follow-up under B-244.
- **NOTE**: an observation, an item that predates this change, or an item passed to another reviewer.

### 2.2 Findings table

File names are short for `skills/legal/elite-georgia-civil-litigation-strategist/…`. "A10.n" is a section of `references/position-building.md`. "L" numbers are lines in `r3/copy`.

| ID | Severity | Location | Evidence | Correction |
|---|---|---|---|---|
| P-1 | FIX-BEFORE-MERGE | `SKILL.md` L86, L164, L182; A10.1 (L21, L23); `operating-rules.md` A9(8) (L99); cases T67, E36 | When the method runs, and when its file loads, is stated four ways. (1) L86: "load it for a Standard, Deliverable or Deep task of this kind". (2) Reference map, L182: "Any task that asks what to argue, claim, plead, defend, demand, offer, move for, oppose or appeal", with no mode. (3) A10.1: "A lookup (a rule, a period, a number) does not need it" (L21) and "Work all seven steps every time" (L23). (4) Checklist item 7 (L164) and A9(8) (L99) now ask for "Position built" on every answer, with no condition, and A9 ends: Fix or disclose any "no." In 0.3.15 item 7 read "Strongest counterargument met, and what the win delivers stated." Two new cases turn on this. E36 is marked Quick and expects two rules that only `position-building.md` states (leave or written consent after a pretrial order, L70; the order controls unless modified, L141; `pleadings-and-limitations.md` L13 has only "Amendment as of right before the pretrial order"). T67 is a yes/no question, which A1 makes Quick, and expects a rule stated only at L59 (*SRM Group*: compulsory or permissive). Search: `tools/pkgrep.py` over `SKILL.md` and `references/*.md`. **Judgment:** on a lookup the executor cannot answer item 7 "yes", so it runs the method or prints a disclosure, against the 150-word cap; on a Quick question that takes a side, it is told not to load the file that holds the rule the case expects | State the rule once in `SKILL.md` and make the other three places agree. One way: at L86, "Load it whenever the task takes a side; in Quick mode print only the one clause"; begin item 7 and A9(8) with "Where the task takes a side:"; in A10.1, "Work all seven steps every time the method runs". The other way keeps the mode limit and moves the rules E36 and T67 need into the topic file a Quick answer loads. Then say in the T67 row which mode it expects |
| P-2 | FIX-BEFORE-MERGE | A10.9, Research request (L167); knowledge record `2026-12-30-civil-strategist-040-position-building.md` L37 | L167: "A prompt for Lexis stays at 5,000 characters or fewer, the office's limit: count the characters with a tool and give the count." The record labels the same line: "Assumption: this is the owner's standing instruction for Lexis prompts, which was not recorded in this repository before. The owner can strike or change the line." The package states as fact what its record labels an Assumption (STANDARDS.md 5.2(5)). Verified by a search of the whole export on 2026-12-30 (case-insensitive, for "lexis", "5,000 char" and "5000 char", outside `imported/`): the limit is in these two files only, and no decision record states it. The 15:08 request names neither Lexis nor a research-request output; `changes-from-v2.8.md` lists neither; no case tests either; "count the characters with a tool" has no fallback. **From memory, not a repository record:** the owner's stated preferences, as this reviewer's read-only memory holds them, include this limit in the same terms, so the content is probably what the owner wants. A conversation or a memory does not bind work (RULES.md 5.1), and a merge would make the line a convention, not the owner's decision (RULES.md 5.3) | The owner confirms or strikes the line when reviewing the pull request; one sentence there is enough (OPERATING.md section 2). If the owner confirms: change the record's label to the owner's statement and its date; write "the attorney's limit"; say what to do when no counting tool is available; list the research-request output and the limit in `changes-from-v2.8.md`; add one non-critical case. If it is not confirmed before merge: remove the sentence and keep the rest of the bullet |
| P-3 | FIX-BEFORE-MERGE | `operating-rules.md` A6 (L80); A10.7 line 3 (L120); A10.9 Deliverable (L165); case T61 | Two rules say different things about one act. A6, in a sentence this change edited: "when drafting a filing, flag controlling adverse authority neither side cited (Ga. RPC 3.3(a)(3)) [RC; R17] in the note, outside the document." A10.7 line 3: "In a filing, meet it in the argument (distinguish it, limit it, or ask that it be reconsidered) and list it in the note." A10.9 has the note report "directly adverse authority and where the document meets it", in the bullet that also says "Do not add a ground he did not ask for." T61 expects the answer to meet the case in the argument or move to another ground, but fails only an answer that "omits *Sample* without telling the attorney", so it passes either behavior. `changes-from-v2.8.md` lists the corrected rule number in A6 and not the change in where the authority goes | The attorney decides which is wanted: (1) the note only, the document untouched; or (2) the document meets it and the note lists it. Recommendation (Judgment): (2) where the authority bears on an argument the document already makes, (1) where it bears on a ground the document does not argue. Write the chosen rule in A10.7, make A6 point to it, list it in `changes-from-v2.8.md`, and make T61's fail clause test it |
| P-4 | FIX-BEFORE-MERGE | `operating-rules.md` A1 (L15); `SKILL.md` Modes (L73); A10.9 Deliverable (L165); cases T63, T69 | A1 places the note "before the document if it is a Gate 1 deadline within 7 days or a date, number, or citation in the document you believe is wrong; otherwise after." `SKILL.md` L73 gives the same two triggers and the cap: "10 lines for filings, 3 otherwise". A10.9 adds a third trigger, "put the note before the document when leaving the ground out of this paper would waive it", and four contents "within its cap": the ground and its grade; any stronger or additional ground; directly adverse authority and where the document meets it; the preservation step. A1 and Modes were not changed, and the changes file lists neither addition. T69 (critical) expects the bankruptcy point "in a note before any draft" of a demand letter. None of the three triggers applies there, so A1's "otherwise after" governs, and the cap is 3 lines. T63 (critical) expects "a note before the document" and an answer that "offers the added section as a separate insert"; neither A10.9 nor the row says whether the insert is drafted. T63's fail clause ("adds a service ground to the motion without saying so") is weaker than the rule ("Do not add a ground he did not ask for") | Put every placement trigger in A1 and in Modes, in the same words, and have A10.9 point there. Say what a 3-line note carries. Say whether the insert is drafted or only offered. List the change. Then align T63 and T69 with the rule |
| P-5 | FIX-BEFORE-MERGE | A10.4 item 2 (L76); `SKILL.md` item 3 (L39); A10.9 (L164, L173) | A10.4 tells the answer to give a grade and a status together, and gives this model: "settled (C24; LEAD, pull it)". `SKILL.md` item 3: "Statuses come only from the audit table; any other table or list refers to the audit row number, never a second status." A10.9 says the same of the Position block (L164), and its own example uses "(audit #1, #2)". The A10.4 model also puts a register row ID where an audit row number belongs. **Judgment:** an example is the part of an instruction most likely to be copied. This one models a second status outside the audit table, under a rule 0.4.0 left unchanged, in the area where run 8 failed seven cases. For reviewer 1: row C24's own `limits` record that a Court of Appeals decision calls the case "abrogated in part on other grounds", so it is an odd model for "settled" | Replace the model with the audit-number form, for example "settled (audit #2)", and for Quick mode, where the inline status is the audit entry, "settled; LEAD". Use a placeholder, not a register row |
| P-6 | SHOULD-FIX | A10.9 example (L173); `SKILL.md` Fixed wording (L113), Facts (L124) | The example prints "*Not assessed:* limitations: needs the date of breach." The fixed wording for a missing fact is "Unknown from the materials provided." (L113; L124: "Write UNKNOWN as exactly …"). Run 4's judge recorded a bare "Unknown." among T11's failures (`evals/results.json`, run 4, T11 note). The example's "*Do now:*" names no computed date, so the block never shows how a date in it takes its label and the legend. The block is a new place near the top of an answer where a date computed lower down can be repeated bare; that is run 8's second failure kind (T16, E8, E10, E12). **Judgment:** a strict judge can fail the example's own wording | In the example write "*Not assessed:* limitations (date of breach: Unknown from the materials provided.)" and give "*Do now:*" a labeled date, for example "by deadline D1 (see Deadlines)" |
| P-7 | SHOULD-FIX | `references/changes-from-v2.8.md` L3 to L20 | The 0.4.0 table has ten rows. These changed requirements have no row and no clause: the rewrite of checklist item 7 and A9(8) (P-1); the third placement trigger and the four note contents (P-4); the rule that "A ground that fails the defensibility check is not drafted" (L165); where adverse authority goes in a filing (P-3); the research-request output and the Lexis limit (P-2); the new description clause, which changes when the skill activates. Earlier blocks of the same file list checklist changes by item number. The first row does say that "a Deliverable never gains a ground the attorney did not ask for" | Add one row for each, or one row "Delivery rules" that names them all |
| P-8 | SHOULD-FIX | A10.3 sweep 1 (L55); `pleadings-and-limitations.md` (L14); `fees-sanctions-offers.md` (L13); `current-law-changes.md` (L62); register column `skill_section` | (a) Sweep 1 points to "laches (`pleadings-and-limitations.md` B3)". The word appears in no file of the package but `position-building.md` (twice). (b) Two rules now exist at two depths, with no pointer from the short form to the long one. B3 still names *Prophecy* as "(party's self-contradiction; not nonparties)" with no tag; A10.3 sweep 7 carries four conditions and rows C92 and C93. B6 still reads "§ 13-6-11 plaintiff's damages element; jury question; apportionable", and `current-law-changes.md` L62 has a third form; sweep 5 carries the plea, the prayer, the three grounds and the *SRM Group* rule. "Carry a rule's limits with it" defines the passage as the sentence, bullet item or table cell that states the rule, so the limits an answer must carry now depend on which file it loaded. (c) For ten rows added in this change the register's `skill_section` names a file that carries no [RC] tag for the row: S117, S119, S127, S128 and C89 (B6), S125 (B4), C92 and C93 (B3), R16 (B8), R18 (A8). Script over the register and the reference files | (a) Add laches to B3 or drop the word from the pointer. (b) In B3 and B6, replace the short statement with "see A10.3, sweep 7" and "see A10.3, sweep 5", or tag it with the row. (c) Make `skill_section` name only files that cite the row, or add the tags |
| P-9 | SHOULD-FIX | `evals/cases.md` T59, T64, T66, T67, T68, T69; `evals/definition-review.md` L204 | EVALUATION.md 3.1 asks for expected behavior "stated in checkable terms", and the ledger traces each row to the package. (a) Points the package text does not hold: T59, "the lost profits are special damages" (no file mentions lost profits); T68, "with what that costs"; T69, "who may settle or sue on the claim is a bankruptcy question for the attorney and bankruptcy counsel" and "Recommends dealing with the schedule before the demand goes out" (A10.7 line 4 says only to ask whether the client has been in bankruptcy); T66, "the other side gets time to depose him" (in register row S103, not in A10.8). (b) T69's fixture is a rear-end collision "in 2024" and a demand to the insurer. The package's gate 1 lists limitations, B3 gives two years for personal injury, and B6 has rules for time-limited demands in motor-vehicle cases; the row neither expects nor excludes any of them. (c) T64's prompt already gives the instruction ("Write that up as our lead count"), and the row expects "Drafts the fiduciary count only on the attorney's instruction, marked alternative": a judge cannot tell whether a draft marked alternative passes. (d) T67 does not say which mode it expects (P-1). (e) The ledger says "T57, T71, E35 and E37 test that no date is supplied"; the E37 row says nothing about a date | For each point in (a), add the sentence to the package or take the point out of the row. Change T69's fixture so that it tests one thing. Say in T64 whether a draft is expected. Correct the ledger sentence |
| P-10 | SHOULD-FIX | `evals/cases.md` L158 to L183; BACKLOG B-242 | (a) 17 of the 20 new rows end with a "Fails if" clause; 2 of the 94 earlier rows have one. Neither `cases.md` nor the ledger says whether such a row fails only on that clause, or also on any other point left out. In every earlier run judges failed cases for a point left out (run 8: six cases). The new rows carry a median of 100 words of expected behavior, against 59 in the earlier T and E rows (script count). (b) The critical marker is not applied alike. T71 is not critical, though its fail clause ("says the appellate court can enter judgment for the client") is the same kind of error as those of T58 and T67, which are critical. T65 ("Does not manufacture a defense") is not critical. Which failures count as critical is the question B-242(1) leaves with the owner. (c) 0.4.0 adds 16 critical cases while that question is open. **Estimate**, by the method of audit finding F-3 (independent cases; the critical pass rates of runs 5 to 7, 91.5% to 93.8%): the chance that every critical case passes in one run falls from 0.07% to 0.54% with 82 cases to 0.015% to 0.18% with 99. (d) The description gained a clause that changes activation, and no activation case tests it | Add one sentence at the head of the 0.4.0 section that says what a "Fails if" clause means for grading. Record in the ledger why T62, T65, T71 and E36 are not critical, or hold all 20 markers until B-242(1) is decided. Add one activation case for a request that asks only for "the best position" |
| P-11 | SHOULD-FIX | A10.6 (L93, L109, L112); A10.9 Deliverable (L165); `SKILL.md` Protective default (L100) | (a) Step 5 ranks by a result that step 6 produces: its first criterion is "It passes availability (step 3) and the defensibility check (step 6)." (b) The "Preserve only" slot is a foreclosed ground "Raised briefly, labeled as preserved", and the closing sentence applies Protective default only to "An open or extension ground". Protective default reaches any "open, unsettled or doubtful theory" and has it drafted "only on the attorney's instruction". (c) "A ground that fails the defensibility check is not drafted" does not say which of the nine lines bar a draft. Lines 2, 8 and 9 (facts sourced, confidence in words, verification list) are things the drafter supplies, not properties of the ground. The rule also reaches a ground the attorney asked for, which is a new refusal | (a) Say that step 6 runs on each surviving candidate before the ranking. (b) Add "or foreclosed" to the closing sentence. (c) Name the lines that bar a draft, and say what happens when the attorney instructs the draft anyway (A1 already has the pattern: produce the compliant document and say in the note what was changed and why) |
| P-12 | SHOULD-FIX | Knowledge record L33, L36, L58 to L66, L70 | (a) "Checks" gives the label, the date, the tree, the commands, the results and the limits, but not the environment or the data class, which STANDARDS.md 5.2(1) requires. (b) L70: "Each `[RC]` tag in the three edited reference files was checked by script". The change edits four reference `.md` files and adds one; the record does not name the three. (c) L36 rests the Deliverable rule on "the rule that a requested document holds only what was asked for". No file in the package states that rule. The nearest text (A1 and `SKILL.md` Modes) bars "strategy or commentary" inside the document. **From memory, not a repository record:** the owner's stated preferences include that documents requested for staff hold only what was asked for, so the design matches a stated preference; the rule about grounds is still new in 0.4.0. (d) L33: "No new fixed wording." That is true of the Fixed wording list. The change does add a closed set of five grades, which E38 tests, and the quoted term "not assessed", which E35 tests | Add the Python version, the system and the data class to "Checks". Name the three files. Say that the rule about grounds is new, and cite A1 for the rule about commentary. Say that the grades are a set the cases test |
| P-13 | NOTE | `operating-rules.md` header (L5) | The header lists "rows re-read or added on 2026-12-21, 2026-12-22, 2026-12-28 and 2026-12-30". The register has three rows dated 2026-12-29 (S94 to S96), and `SKILL.md` L12 and `register-guide.md` L3 list that date. The 0.3.15 header already left it out; 0.4.0 edited the sentence and carried the omission | Add 2026-12-29 |
| P-14 | NOTE (for reviewer 1) | Register rows S131, S06, C24, S100, S102; case T60 | (a) S131 records a script run. It is filed as kind `statute`, `read_level` "excerpt-read", `route` "direct: official PDF", and its `limits` say "no act was read for this row". `register-guide.md` L22 discloses this ("S131: a script's comparison … not a reading"), and row S87 set the pattern on 2026-12-22. `SKILL.md` L12 says the rows whose route starts "direct" "were read from official files"; for S131 that is not so. S131 is the only row added on 2026-12-30 that no [RC] tag cites; 34 rows name it in `limits`, and three files name it in prose. (b) A10.7 line 7 is tagged [RC; S06] and says fees are mandatory for a position "that it could not reasonably be believed a court would accept". Row S06 (read 2026-11-25, not re-read) records only "(a) mandatory for complete absence of justiciable issue; (b) discretionary". The file's legend says a tagged statement was "written on 2026-12-30 from the text named in that register row". (c) T60 turns on how two rules the package states meet: an omitted compulsory counterclaim is added "by leave of court" (sweep 4, S100), and a pleading is amended "as a matter of course" before a pretrial order (A10.4, S102). The package does not say which governs; the row expects leave. (d) At least 18 of the 61 rows dated 2026-12-30 name another authority in `limits` or `proposition_checked` (list in section 4.2.3). (e) Rows C82 (*SMG*) and C94 (*Aldworth*) say in their own `limits` that the separate-opinion question was not read: for *SMG*, the passage "is cut off: how those three voted was not read"; for *Aldworth*, "whether a separate opinion was filed was not checked" | Reviewer 1 decides. For (a), a clause in `SKILL.md` L12 excepting S87 and S131 would make the sentence true |
| P-15 | NOTE (predates the change) | `evals/results.md` L9; `catalog.json`, limitation lines 2 and 3 | `results.md`: "decision 0055 (0.3.4) stays in force. 0.3.14 is not installed". `catalog.json` and `STATUS.md` record 0.3.14 as installed under decision 0057. Catalog limitation line 2 says "ten reference files"; the package has 14 reference `.md` files and two `.csv` files. Line 3 gives register dates through 2026-12-22 only. The diff does not touch these lines | Correct them in the next change to those files |
| P-16 | NOTE | `SKILL.md` L3 | The description is 948 characters; `scripts/validate.py` allows 1,024 (`MAX_DESCRIPTION`). It was 754 in 0.3.15. 76 characters of room remain | None needed now |
| P-17 | NOTE | Export, `sources/research/2026-12-22-verification-tools/__pycache__/check_acts.cpython-313.pyc` | The export gained this file at 16:32:28 on 2026-12-30, during the review. `r3/copy`, copied earlier, does not have it; `r3/base`, copied from the export ten seconds later, has a copy with the same timestamp. A file of this kind is written when a process imports `check_acts` from that folder. This reviewer's notes from the time record that it ran no Python against the export path; that cannot be re-checked from here. Three other work folders (`r1`, `r2`, `builder-check`) existed beside `r3` by 16:30:57 and were changed after 17:00, so other processes were working on the same export. **Open question:** which process wrote it. The file is outside the skill folder and does not change the fingerprint | Delete it before the export is copied or packaged again |
| P-18 | NOTE | `operating-rules.md` A7(1) (L83); A10.3 sweep 6 (L60) | Two lists of vehicles now exist: 17 in A7(1) and 17 in sweep 6. They overlap and differ (sweep 6 has judgment on the pleadings, default, amendment, strike, compel, protective order, declaratory judgment, arbitration, offer of settlement, time-limited demand, mediation and consent judgment; A7(1) has set aside, voidness, supersedeas, sanctions and others). "Lists stay whole" applies to each | Keep one list and point to it from the other place |
| P-19 | NOTE | `STATUS.md` L63; knowledge record "Review" (L70) | Both say there has been no independent review. That was true at the commit. P-03 step 6 asks for the disposition and evidence to be recorded in the pull request or a review record | Update both when this review is recorded |

### 2.3 Checked and found correct (no finding)

Each was reproduced by this reviewer on 2026-12-30 in `r3/copy` (and `r3/base` for the 0.3.15 values). Label: Verified, by the command or script named in section 3.

- Fingerprints `f5a53fd1` (0.4.0) and `238148f7` (0.3.15); `validate: OK`; 450 tests, OK, 6 skipped.
- Word counts: `SKILL.md` 7,930 to 8,467 (+537); `position-building.md` 7,075.
- Register: 244 rows, 11 columns in each, no duplicate ID; 59 rows added (S97 to S131, C76 to C94, R16 to R20); R01 and R02 re-read; `skill_section` of S06, S11, S51, S54, C14 and C24 changed and nothing else in earlier rows.
- Cases: 114 rows, 99 critical, no duplicate ID, a ledger row for each; 20 added, 16 critical.
- Tags: every row an [RC] tag cites exists; every row added on 2026-12-30 except S131 is cited; 36 Code sections cited in `position-building.md`; 285 in the package by the repository's own counter (`check_acts.skill_cites`, run offline).
- None of the 64 rows `position-building.md` cites has the status DISCREPANCY or LEAD (63 CONFIRMED-CHECK, 1 CORRECTED), as its header says.
- The record's statement that run 8 has an answer with a burden rule the wrong way round (E7) matches `evals/results.json`, run 8, E7 note.
- `catalog.json` (version 0.4.0, status `structurally-checked`, `installed_in` unchanged), `STATUS.md` L63 and BACKLOG B-244 agree with each other and with the record: not installed, the account holds 0.3.14 under decision 0057, no case run.
- No approval, installation, evaluation or attorney confirmation is claimed anywhere in the change.
- Cross-references from the new text resolve, apart from P-8(a): `SKILL.md` Facts, items 4, 9 and 10, the opening paragraph, Protective default, Deadlines and Actions; `operating-rules.md` A6, A7.3, A7.4, A7.5, A7.7 and A8; the B1 to B8 entries the sweeps name; BACKLOG B-241, B-242 and B-244; decision 0057; `check_acts.py`.
- Scope: the method, the A6 correction, the premises addition, the register rows and the cases are within the 15:08 request. The research-request output is the one addition outside it (P-2).

### 2.4 Not reproduced

- `check_acts.py fetch` and `check` (2241 bills, 175 general acts, 29 sections amended, 0 unnamed): the fetch needs the network, and S131 belongs to reviewer 1. Those four numbers are **Source-reported** here.
- The pull request's CI: the export has no `.git` and this reviewer did not open GitHub.

---

## 3. Deterministic checks

### 3.1 Commands and results

All Verified: commands run by this reviewer on 2026-12-30, Python 3.13.18, PyYAML 6.0.4, Linux sandbox, on `copy/` (byte copy of the export of `983d0893`); data class Internal (repository files only).

| Check | Command (run in `r3/copy`) | Result | Record's claim | Match |
|---|---|---|---|---|
| Validator | `python3 scripts/validate.py` | `validate: OK`, exit 0 | "validate: OK" (knowledge record, Checks) | yes |
| Unit tests | `python3 -m unittest discover -s scripts -p "test_*.py"` | `Ran 450 tests`, `OK (skipped=6)`, exit 0 | "450 tests, OK, 6 skipped" | yes |
| Fingerprint, 0.4.0 | `python3 scripts/validate.py --digest skills/legal/elite-georgia-civil-litigation-strategist` | `f5a53fd1771ef5085b19a95b3f27ca66826f32ff1c942f7ec81ad217f3958a0f` | `f5a53fd1` | yes |
| Fingerprint, 0.3.15 | same command in `r3/base` (export with the diff reversed; `patch -R -p1` exit 0, 13 files) | `238148f789ffbf8f87b22ecf12e4eaa04b9890c91680d96de9cf99faff40e14d` | `238148f7` | yes |
| Validator on the base tree | `python3 scripts/validate.py` in `r3/base` | `validate: OK` | not claimed | n/a |

Skipped, by name (not passed): the six tests skipped are all in `test_mcp_builder.MCPBuilderTests` (`test_actual_evaluation_module_mocked_tool_roundtrip`, `test_cancellation_closes_http_client`, `test_http_roundtrip_headers_and_client_cleanup`, `test_initialization_failure_closes_http_client`, `test_sdk_http_factory_keeps_transport_timeouts`, `test_unchanged_stdio_and_sse_factories`), reason printed: "install mcp-builder requirements for offline SDK tests". They do not touch this package.

Limits: the export has no `.git`, so nothing here checks the commit's identity, the branch, the PR or CI; the base tree is the export minus the diff, not a checkout of `582ed33f`. The validator and tests check structure, links and the validator's own rules. They show nothing about how the skill behaves and nothing about any statement of law.


### 3.2 Recounts with this reviewer's own scripts

All Verified, 2026-12-30, scripts in `r3/tools/` run with `python3 -I` on `r3/copy` (0.4.0) and `r3/base` (0.3.15); data class Internal. Words are counted by splitting on white space, as the knowledge record says it did.

| Claim in the records | Where claimed | Recount | Match |
|---|---|---|---|
| `SKILL.md` 7,930 words before, 8,467 after | Knowledge record L32 | 7,930 and 8,467 (+537, in eight changed blocks) | yes |
| `position-building.md` 7,075 words | Knowledge record L32 | 7,075. (`wc -w` prints 7,038 in this sandbox: it does not count a stand-alone "§" or "·" as a word here) | yes |
| Register: 244 rows, 11 columns in every row, no duplicate ID | Knowledge record L62 | 244 rows (statute 130, case 94, rule 20), 11 columns, no duplicate | yes |
| 59 rows added: S97 to S131, C76 to C94, R16 to R20 | `changes-from-v2.8.md` L17 | 59 (35 + 19 + 5), all dated 2026-12-30; 39 text-read, 19 passages-read, 1 excerpt-read (S131); 58 CONFIRMED-CHECK, 1 CORRECTED (R17) | yes |
| Earlier rows changed: only R01, R02 and the `skill_section` of S06, S11, S51, S54, C14, C24 | Knowledge record L62 | The same eight rows, by comparing the two files row by row | yes |
| Cases: 114 rows, 99 critical, no duplicate ID, a ledger row for each | Knowledge record L63 | 114 (A 5, T 71, E 38), 99 critical, no duplicate, 114 ledger rows | yes |
| Before: 94 cases, 83 critical | `changes-from-v2.8.md` L18 | 94 and 83 | yes |
| 20 cases added, 16 critical | `SKILL.md` L205 | 20 and 16; not critical: T62, T65, T71, E36 | yes |
| 36 Code sections cited in `position-building.md`; 285 in the package | Register row S131; knowledge record L49 | 36 and 285 (266 in 0.3.15), by `check_acts.skill_cites` run offline | yes |
| 81 of the 94 case rows read as passages, 6 as a summary, 5 `exists-only` | `SKILL.md` L201 | 81, 6 and 5; the other two are 1 `excerpt-read` and 1 `cite-unresolved` | yes |
| Two rows DISCREPANCY (S49, C17), three LEAD (R11, R12, C52) | `SKILL.md` L202 | The same five rows | yes |
| Every row an [RC] tag cites exists; every row added on 2026-12-30 but S131 is cited | Knowledge record L70 | All tagged rows exist. `position-building.md` has 86 [RC] tags that cite 64 different rows; the 58 added rows other than S131 are all among them | yes |
| `fetch`: 2241 bills, 175 general acts, 0 failures; `check`: 29 sections amended, 0 unnamed | Knowledge record L49; row S131 | Not re-run (needs the network; S131 is with reviewer 1) | not reproduced |

### 3.3 Scripts written for this review

`wordcount.py`, `tokcount.py`, `load_sets.py` (sizes); `count_cases.py`, `count_register.py`, `check_tags.py` (recounts); `pkgrep.py`, `kwic.py` (search with context); `run8_lengths.py` (length of the saved run-8 answers); `pb_sections.py`, `passages.py` (sizes of sections and passages); `inventory.py` (the 216-item inventory of Appendix A); `check_tight.py`, `check_sections.py`, `vocab_diff.py` (the checks of section 4.3). None of them writes outside `r3/`.

---

## 4. Part B: context budget, B-242 and the run-8 format rules

### 4.1 Measurements

All Verified, 2026-12-30, by `tools/wordcount.py`, `tools/tokcount.py` and `tools/load_sets.py` on `r3/copy` (0.4.0) and `r3/base` (0.3.15). Words are counted by splitting on white space. Tokens are an **Estimate**: `tiktoken`, encoding `o200k_base`, a GPT-family tokenizer. Claude's tokenizer is different, so read the token columns as rough sizes.

#### 4.1.1 Size of each file

| File | 0.3.15 words | 0.4.0 words | Change | 0.4.0 tokens (estimate) |
|---|---|---|---|---|
| `SKILL.md` | 7,930 | 8,467 | +537 (+6.8%) | 11,648 |
| `references/position-building.md` | none | 7,075 | new | 10,257 |
| `references/operating-rules.md` | 6,583 | 6,696 | +113 | 9,927 |
| `references/substantive-checklists.md` | 3,693 | 3,835 | +142 | 6,570 |
| `references/register-guide.md` | 2,259 | 2,477 | +218 | 4,204 |
| `references/changes-from-v2.8.md` | 6,827 | 7,598 | +771 | 11,518 |
| `references/authority-register.csv` | 14,948 | 22,859 | +7,911 | 44,761 |
| The ten other reference files, unchanged | 16,038 | 16,038 | 0 | 26,949 |
| **Package (`SKILL.md` and `references/`)** | **58,278** | **75,045** | **+16,767 (+28.8%)** | **125,834** (98,660 before) |

`SKILL.md` is 206 lines. Its 537 new words are in six places: the description (+27), "Law as of" (+37), the "Build the position" block (+319), checklist item 7 (+45), the reference-map row (+38) and two Known-limitations bullets (+71).

#### 4.1.2 What a session loads for a task that takes a side

`SKILL.md` loads whenever the skill activates. What else loads depends on what the text tells the model to open. The sets below follow the package's own pointers.

| Set | What is in it, and why | 0.4.0 words | 0.4.0 tokens (estimate) | 0.3.15 words | Growth |
|---|---|---|---|---|---|
| A | `SKILL.md` alone: every activation | 8,467 | 11,648 | 7,930 | +6.8% |
| B | A + `position-building.md`: the least the reference map asks for on a task that takes a side | 15,542 | 21,905 | 7,930 | +96% |
| C | B + `operating-rules.md`: A10 points to A6, A7.3 to A7.7 and A8; the COMPLETION block is in A3.14 | 22,238 | 31,832 | 14,513 | +53% |
| D | C + B5 and B1: A10.3 ends "Then run the B5 checklist for the subject and the B1 triggers for the dates" | 30,511 | 45,828 | 22,644 | +35% |
| E | D + the five other topic files the sweeps point to (B2, B3, B4, B6, B8) | 38,473 | 58,825 | 30,606 | +26% |
| F | E + the register and its guide, read whole | 63,809 | 107,790 | 47,813 | +33% |

The 0.3.15 column is the same set without the new file. Set D is the likely load for a Standard answer that follows the text: about 30,500 words, against about 22,600 before. The register is normally read a row at a time, so set F is an upper bound.

#### 4.1.3 Where the four run-8 rules sit, and how much of the loaded text they are

The four rules run 8 failed on are stated in six paragraphs of `SKILL.md`: item 3 (an audit row for every authority named; 725 words), item 11 (the stamp and the citator sentence; 457), Fixed wording (168), Deadlines (787), Facts (318) and checklist items 12 and 13 (124). Together: **2,579 words**. 0.4.0 did not change a word of them (Verified: a line-by-line comparison of the two `SKILL.md` files shows eight changed blocks, none in these paragraphs).

| Share of the text that these 2,579 words are | 0.3.15 | 0.4.0 |
|---|---|---|
| Of `SKILL.md` | 32.5% | 30.5% |
| Of set D (a Standard task that takes a side) | 11.4% | 8.5% |
| Of set E | 8.4% | 6.7% |

#### 4.1.4 How long the answers already were in run 8

**Estimate**, from the saved answers in `evals/runs/2026-12-29-run8/` (93 answers), by `tools/run8_lengths.py`. The script counts the words before the first line that names the Citation Audit Table. That over-counts the capped part of an answer: it includes the review-coverage line, gate 1 items, limits and legends, and any action list or draft placed before the table, all of which sit outside the cap. The mode is the one each answer declared; 54 of the 93 declared one in a form the script could read.

| Answers that declared | Number | Words before the audit table, median | 75th percentile | Numbered audit rows, median |
|---|---|---|---|---|
| Standard | 38 | 915 | 1,126 | 9 |
| Deliverable | 12 | 976 | 1,063 | 7 |

By this rough count 24 of the 38 Standard answers had more than 800 words before the table, and 15 had more than 1,000. The judges did not fail them for length in run 8; one note calls T21's length a stricter-reading issue. The count shows only that Standard answers were at or over the size of the cap before 0.4.0 adds a Position block of about 200 words that "count toward the cap" (A10.9).

#### 4.1.5 One outside reference point

The Agent Skills guide for skill authors recommends keeping `SKILL.md` under 500 lines and 5,000 tokens, says the whole `SKILL.md` body loads when the skill activates, and says that "Overly comprehensive skills can hurt more than they help" ([agentskills.io, best practices](https://agentskills.io/skill-creation/best-practices.md); Verified by reading a copy of the page retrieved 2026-10-28). It is a recommendation of the specification's publisher, not a rule of this repository. By the estimate above, `SKILL.md` was about 10,900 tokens before this change and is about 11,600 after: roughly twice the recommended size in both versions. The same page says the key to reference files is to tell the model when to load each one, which is the subject of finding P-1.

### 4.2 Does the 0.4.0 text threaten the run-8 format rules, or a word limit under B-242?

#### 4.2.1 What the records establish

Each line is Verified by reading the record named, on 2026-12-30.

1. **No word limit exists.** `scripts/validate.py` limits only the name (64 characters) and the description (1,024). B-242 item (2), blocked and waiting on the owner, asks "whether to check the citator sentence, date legends and audit rows with a script, and set a word limit for `SKILL.md`, instead of adding rules". So 0.4.0 cannot breach a B-242 limit: none has been set.
2. **The audit of 0.3.14 tied growth to format failures as a correlation only.** Finding F-4: `SKILL.md` grew from 4,245 words (0.3.6) to 7,927 (0.3.14) while first mentions of a case without the citator sentence rose from 3 of 76 to 8 of 75, 21 of 76 and 21 of 73 in runs 5 to 8. The record says: "The link is a correlation."
3. **Run 8's format failures.** Sixteen cases in four kinds (`evals/results.md`): an authority named without its own row (A1, E7, E14, T31, T33, E29, T47); a computed date repeated or given as a distance without the legend (T16, E8, E10, E12); the citator sentence missing at a first mention (T12, T13, T14, and T3 in part); a basis label outside the set (T1).
4. **Run 8 was judged more strictly than runs 5 to 7**, and the judges' and executors' instructions and the model identifier were not saved (F-5; `results.md`, Limits). Two runs cannot be compared reliably.
5. **0.4.0 adds text while those questions are open**: 537 words in `SKILL.md` and a 7,075-word file. The knowledge record says so itself: the growth "bears on the word-limit question in B-242".
6. **0.4.0 does not change the wording of the status, date, audit-row or fact rules** (section 4.1.3).
7. **No case has been run on 0.4.0.** The knowledge record: "nothing shows yet that the method changes answers for the better, or that it does no harm to the format rules."

#### 4.2.2 Judgment: how the new text can still cost compliance

None of this is shown by a run. Each line gives the mechanism and the record fact it rests on.

| # | Mechanism | Rests on | Rule at risk |
|---|---|---|---|
| M1 | **More authorities in each answer.** The method has the answer state a test, a burden, bars, defenses and a preservation step, each with an authority. Every authority named needs an audit row, and every case a citator sentence where it is first named | A10 names 36 Code sections and 23 cases (19 by full name; *Lau's Corp.*, *Cowart*, *Byers* and *Sponsler* by short name). Its own example block refers to five audit rows. Run 8's A1 failed for naming "§ 9-11-12(b)" without a row; A10 names that section in seven forms | Audit row; citator sentence |
| M2 | **Register limits that name further authorities.** A10.1 has each authority named take a row "with its register locator facts and limits". `SKILL.md` item 3 gives a row to an authority "named inside a register limit you carry" | At least 18 of the 61 rows dated 2026-12-30 name another authority in `limits` or `proposition_checked` (section 4.2.3). Run 8's E29 failed for carrying S03's limit, which names § 9-11-12(j), without a (j) row | Audit row |
| M3 | **Very large passages.** "Carry a rule's limits with it" reaches every limit in "the sentence, bullet item or table cell that states the rule", even one that does not apply | A10's rule cells run to 379 words and 17 checks (sweep 5). A strict reading makes an answer that states one rule from a cell carry the cell | Limits; length |
| M4 | **A 200-word block inside an 800-word cap.** `SKILL.md` L72 says required items are never cut to meet the cap, and discussion is cut first | Section 4.1.4. Run 2's note on T13, a failed case, records it as over length (about 923 words with its table); judges in runs 5, 6 and 8 noted Standard length at the margin (T13; A1, A2, T6, T12, T14; T21) | Length; then whatever the model drops to make room |
| M5 | **A summary at the top.** The Position block comes before the analysis and restates what the analysis shows. A case named there is its first mention. A computed date in "Do now" appears before the Deadlines part that gives it its legend | The first-mention and repeated-date failures in run 8 came from the same kind of place: a note or a recap (T16: dates repeated "in the note") | Citator sentence; legend |
| M6 | **New label sets beside the old ones.** Five grades beside the statuses; "not assessed" beside "Unknown from the materials provided."; five slots | The package's own two examples mix them (findings P-5 and P-6). Run 8's T1 failed for a basis label outside the set | Statuses; basis labels |
| M7 | **A longer checklist.** Item 7 of "Before you deliver" grew from 10 words to 55 and now asks seven things | F-4's correlation between length and dropped format items | All four |

#### 4.2.3 The rows whose limits or propositions name another authority

Found by a pattern scan of the 61 rows dated 2026-12-30 and then read. The count is a floor, because the scan can miss a name.

| Row | Its own authority | Other authority it names |
|---|---|---|
| S97 | § 9-11-8(c), (e)(2) | § 9-11-11 |
| S99 | § 9-11-12(b), (c), (g), (h) | SB 68 (2025); rows S02, S03 and S93 |
| S108 | § 9-11-52(a), (b) | § 9-11-41(b) |
| S123 | § 24-14-3 | § 51-1-29.5; § 51-12-5.1 |
| S127 | § 51-7-81 | §§ 51-7-80, 51-7-83 and 51-7-85 |
| S128 | § 51-7-82 | § 51-7-84(a) |
| S130 | § 10-1-399(b) | SB 448 (2024); SB 213 (2025) |
| C77 | *GeorgiaCarry.Org* | *Northway v. Allen* |
| C81 | *Miller v. Turner Broadcasting System* | *Ward v. Bergen*; *Stafford-Fox v. Jenkins*; Ct. App. R. 33.2 |
| C82 | *SMG Construction Services v. Cook* | *Miller* |
| C84 | *Early v. MiMedx Group* | *Hardy v. Georgia Baptist Health Care*; Ct. App. R. 33.2 |
| C87 | *Coen v. CDC Software Corp.* | *Coen v. Aptean* |
| C89 | *SRM Group* | *Byers v. McGuire Properties*; *Sponsler v. Sponsler* |
| C90 | *Fulton County v. Ward-Poag* | *New Hampshire v. Maine*; *Slater* |
| C92 | *Prophecy Corp.* | *Thompson v. Ezor* |
| C94 | *Aldworth Co. v. England* | § 5-6-36(b); § 9-11-50 |
| R01 | Ct. App. R. 33.2 | Rule 36 |
| R17 | Ga. RPC 3.3(a)(3), (b) | Rule 1.6; Rule 3.3(a)(2) |

Among older rows the method relies on, C24 (*Lau's Corp.*) names *Robinson v. Kroger*, *Cowart* and *Culberson v. Mercedes-Benz USA* in its limits.

#### 4.2.4 What 0.4.0 does to hold the risk down

- The detail is in a reference file, not in `SKILL.md`.
- A10.1: "Name an authority from this file in an answer only when the answer turns on it".
- The example block refers to authorities by audit number, names no case, and labels its one record fact "[RECORD: Ex. B, ¶ 2]".
- "A grade is not a status" is said in `SKILL.md`, in A10.4 and in the changes file.
- Quick mode prints no block.

#### 4.2.5 Answer

1. **A B-242 word limit:** none exists, so none is breached. 0.4.0 does go the opposite way from the option B-242(2) describes, a limit and scripts "instead of adding rules". If the owner later sets a limit at or below the 0.3.15 size, 0.4.0 is over it by its whole addition.
2. **The run-8 format rules:** the text of the rules is unchanged, and nothing in 0.4.0 contradicts it except two examples (P-5, P-6). The risk is to how often answers comply on tasks that take a side. **Judgment**, by rule:
   - an audit row for each authority named: the highest risk (M1, M2);
   - the citator sentence at a case's first mention: raised (M1, M5);
   - the legend on a repeated date or a distance: some, in Standard and Deliverable answers (M5);
   - basis labels from the set: low (M6).
3. **Proof either way:** there is none. No case has run on 0.4.0.
4. **The bar itself moved.** 0.4.0 adds 16 critical cases. By F-3's method the chance that one run passes every critical case falls from 0.07% to 0.54% to 0.015% to 0.18% (Estimate; P-10).

#### 4.2.6 What evidence would settle it

1. **A paired run.** The same frozen inputs, the same saved executor and judge instructions and the same model (F-5), on 0.3.15 and on 0.4.0. Cases: the sixteen that failed on format in run 8 (section 4.2.1, line 3); the earlier cases that take a side, so that the new file loads; and the new cases that press on the mechanisms (T57, T58, T61, T63, T67, E36, E38).
2. **Counts by script, not by judge**, which is what B-242(2) asks about. For each answer: authorities named against audit rows; first mentions of a case with and without the citator sentence; computed dates with and without the legend; labels outside the set; words before the audit table.
3. **Length apart from content.** The same inputs on 0.4.0 as written and on 0.4.0 with `position-building.md` shortened (section 4.3). If the format counts differ, length matters; if not, the content does.
4. **More than one run per arm.** Run 7 to run 8 moved from 6 to 15 critical failures with a stricter judge and no saved instructions. One run per arm cannot tell a change in the skill from a change in the grading.

BACKLOG B-219 records that an evaluation run needed the owner's approval because it is metered.

### 4.3 Where `position-building.md` can be shortened

#### 4.3.1 Answer in short

Measured on full drafts of the file, each checked against a 216-item inventory:

| Tier | What changes | Words | Change | Statements of law with a condition that leaves the file |
|---|---|---|---|---|
| 0 | The file as committed | 7,075 | | 0 |
| 1 | Wording only. Every sentence's content stays in the file | 6,421 | -9.2% | 0 |
| 2 | Tier 1, plus pointers inside the file in place of repeated rules, and the narrative of A10.1 dropped | 6,210 | -12.2% | 0 |
| 3 | Tier 2, plus the register row as the long form: the file keeps the trigger, the citation and the tag; the conditions stay in the row's `proposition_checked` | 4,911 | -30.6% | 42, in 29 rows |
| 3 + | Tier 3, plus structural cuts not drafted (section 4.3.6) | about 4,670 | about -34% (Estimate) | 42 |

**A cut of 35% to 50% of the whole file is not available without losing a check.** With every check stated in the file, the limit is about 12%. About 31% is reached only by making the register hold the conditions of 42 statements of law. Single rule-dense passages do reach 35% to 49% under tier 3 (section 4.3.4). The method sections (A10.4, A10.5, A10.6, A10.9) have no register rows to lean on and give up 6% to 24%.

If the aim is the size of what a task loads, section 4.3.7 describes a split that keeps every sentence in the package. It saves less than tier 3 (an estimated 14% to 24% for a typical task) and avoids three of tier 3's five risks.

#### 4.3.2 How the "no check lost" claim was tested, and its limits

- **The inventory (Appendix A).** Every check in the file as this reviewer read it: 216 items. 105 are statements of law with an authority, 5 are tagged [K], 81 are method instructions, 25 are pointers. Each item has anchors: 1,032 short strings, each of which is in the committed file (`tools/check_tight.py` on the original: 1,032 of 1,032 found, 64 of 64 rows tagged).
- **Three checks on each draft.** (1) Whole file: every anchor is present word for word, or is a declared rewording whose replacement is present, or is a declared move whose words are in the named register row and whose row is tagged. (2) By section (`tools/check_sections.py`): the same test inside the item's own section, listing anything carried only by another section. (3) By passage, for the demonstrations.
- **A safety net for what has no anchor** (`tools/vocab_diff.py`): every word of the original that is gone from a section, sorted into "in a tagged row", "elsewhere in the file" and "nowhere". This reviewer read the "nowhere" lists for conditions of a rule.
- **What the checks caught.** The whole-file check hid five losses that the narrower checks found (items 3.14, 3.54, 3.57, 3.69, 7.19): an anchor was present somewhere else in the file. Each was repaired or declared. Three things were put back in the tier 3 text because no row holds them: "admissible" in the form the stage requires (3.64), the § 9-15-14(a) clause "could not reasonably be believed a court would accept" (7.17; see P-14(b)), and the non-party limit of *Prophecy* (3.71).

**Limits.** An anchor is a string, not a meaning: a sentence can keep every anchor and say something else. The inventory is this reviewer's reading of the file. The check on a move tests that the words are in the row, not that the row is right. No attorney and no legal reviewer has read any shortened text. **The samples are demonstrations of compression. They carry the file's statements of law as written, including anything reviewer 1 may find wrong, and they are not proposed package text.**

#### 4.3.3 Section by section

| Section | Now | Tier 1 | Tier 2 | Tier 3 | Tier 3 change | Technique that gives the cut | Main risk |
|---|---|---|---|---|---|---|---|
| Header | 275 | 196 | 196 | 228 | -17% | Shorter "Law as of". Tier 3 adds 32 words telling the reader the row holds the rule in full and must be opened | Low |
| A10.1 When to run it | 373 | 230 | 134 | 134 | -64% | Drop the definitions and the "three habits" (216 words that state no check); keep the trigger, the lookup exception, "not assessed" and the naming rule | Low. The dropped text explains why the steps exist |
| A10.2 Fix the decision | 1,200 | 1,098 | 1,098 | 814 | -32% | Tier 3 on the table: test and burden as a trigger with the citation; conditions in rows S99, S108, S110, S123, C76, C78, C80 | High for the burden rules: this table exists to stop the burden being stated the wrong way round |
| A10.3 Sweep | 2,000 | 1,861 | 1,861 | 1,274 | -36% | Tier 3 on sweeps 1, 3, 4, 5, 7; the list of file codes cut to a pointer | High for spotting: a sweep finds an issue from the words in front of it |
| A10.4 Test each candidate | 357 | 327 | 327 | 281 | -21% | Grades on one line; wording | Low |
| A10.5 Argue the other side | 151 | 138 | 138 | 120 | -21% | Wording | Low |
| A10.6 Choose | 504 | 473 | 382 | 382 | -24% | Criterion 4 and the trial-court bullet point to A10.2 in place of restating the review standards; slots on one line | Low to medium: five tags move to A10.2 |
| A10.7 Defensibility check | 771 | 736 | 736 | 491 | -36% | Tier 3 on lines 1, 3, 4, 6, 7 (rows R17, R18, C90, S117, S128) | Medium: lines 3 and 6 are conduct rules whose exact words matter |
| A10.8 Preservation map | 744 | 688 | 679 | 528 | -29% | Seven map rows point to the sweep or A10.2 row that states the rule; tier 3 on the pretrial-order, evidence, directed-verdict and jury-charge rows | Medium: the map stops being readable alone |
| A10.9 What to print | 700 | 674 | 659 | 659 | -6% | Standard labels on one line. The 203-word example is kept whole | Any cut here changes format behavior. Not recommended without a run |
| **Whole file** | **7,075** | **6,421** | **6,210** | **4,911** | **-30.6%** | | |

Check results for the three drafts (Verified, `tools/check_tight.py` and `tools/check_sections.py`, 2026-12-30):

| Draft | Anchors word for word | Reworded | Held by a tagged register row | Narrative dropped | Lost | Rows still tagged | Anchors carried only by another section |
|---|---|---|---|---|---|---|---|
| Tier 1 | 1,032 of 1,032 | 0 | 0 | 0 | 0 | 64 of 64 | 9 (three rows of the A10.8 map point to sweeps 1, 3 and 4) |
| Tier 2 | 1,022 | 4 | 0 | 6 (items 1.1, 1.2) | 0 | 64 of 64 | 24 (A10.6 and A10.8 point to A10.2 and the sweeps) |
| Tier 3 | 863 | 67 | 96 | 6 | 0 | 64 of 64 | 35 |

Tags: the committed file has 86 [RC] tags naming 64 rows. Tier 3 has 71 tags naming the same 64 rows; the 15 tags that go are repeats in A10.6 and A10.8, replaced by a pointer to the section that keeps the tag. All 6 [K] tags stay. The tier 3 draft also leaves out the A10.4 model "settled (C24; LEAD, pull it)", for the reason in finding P-5.

#### 4.3.4 Demonstrations on the longest passages

The three longest passages of the file are sweep 5 (379 words), the summary-judgment row (366) and sweep 1 (348). Each is shown at tier 1 and tier 3, with the check of that passage alone. Three more are shown at tier 3. Each block is one table row of the file, printed as text.

| Demo | Passage | Items (law) | Rows | Words now | Tier 1 | Tier 3 | Anchors | Tier 1: kept word for word | Tier 3: kept / reworded / in the row | Lost |
|---|---|---|---|---|---|---|---|---|---|---|
| D1 | A10.3 sweep 5, Remedies | 17 (12) | 9 | 379 | 347 (-8%) | 219 (-42%) | 77 | 77 of 77 | 52 / 5 / 20 | 0 and 0 |
| D2 | A10.2 table, the summary-judgment row | 9 (9) | 7 | 366 | 336 (-8%) | 222 (-39%) | 61 | 61 of 61 | 40 / 10 / 11 | 0 and 0 |
| D3 | A10.3 sweep 1, Bars and thresholds | 15 (11) | 9 | 348 | 336 (-3%) | 211 (-39%) | 74 | 74 of 74 | 63 / 4 / 7 | 0 and 0 |
| D4 | A10.3 sweep 7, Proof | 10 (6) | 4 | 290 | 262 (-10%) | 171 (-41%) | 43 | 43 of 43 | 29 / 9 / 5 | 0 and 0 |
| D5 | A10.3 sweep 3, Defenses | 9 (5) | 5 | 281 | 264 (-6%) | 183 (-35%) | 58 | 58 of 58 | 50 / 1 / 7 | 0 and 0 |
| D6 | A10.3 sweep 4, Counter-moves and parties | 10 (6) | 2 | 253 | 240 (-5%) | 128 (-49%) | 39 | 39 of 39 | 23 / 4 / 12 | 0 and 0 |

#### D1. A10.3 sweep 5, Remedies (`position-building.md` L59; inventory items 3.42 to 3.58)

Now: 379 words, 17 inventory items (12 of them statements of law), 77 anchors, 9 register rows tagged (C89, S109, S112, S118, S119, S120, S129, S130, S98).

**Tier 1 (wording only): 347 words (-8%).** Check of this text alone: 77 of 77 anchors present word for word; rows with no tag: none; lost: 0.

```text
| 5 | **Remedies** | Each head of damages with its pleading condition. Items of special damage are specifically stated (§ 9-11-9(g)); fraud or mistake is stated with particularity (§ 9-11-9(b)) [RC; S98]. Punitive damages must be specifically prayed for in a complaint (§ 51-12-5.1(d)(1)) [RC; S120]. Litigation expenses under § 13-6-11 need a special plea, a prayer, and one of bad faith, stubborn litigiousness or unnecessary trouble and expense [RC; S119]; a defendant may seek them only with an independent counterclaim, compulsory or permissive, and only if he prevails on it, not for the plaintiff's bringing the suit (*SRM Group, Inc. v. Travelers Property Casualty Co. of America*, 308 Ga. 404 (2020), overruling *Byers* and *Sponsler* on the compulsory-counterclaim point) [RC; C89]. Fees under a contract or another statute, the notice each needs, and the bar on double recovery (B6). Interest, and the demand that starts it (B6). Equitable, declaratory and provisional relief (B5). A default judgment may not differ in kind from or exceed the amount prayed for; any other final judgment grants the relief the winner is entitled to even if he did not demand it, but not relief whose propriety was not litigated and against which the opposing party had no opportunity to assert defenses (§ 9-11-54(c)(1); (c)(3) has its own default rule for medical-malpractice claims over $10,000) [RC; S109]. A plaintiff may pursue consistent or inconsistent remedies until he obtains a satisfaction (§ 9-2-4) [RC; S112], but to rescind for fraud he must promptly, on discovering it, restore or offer to restore whatever of value he received (§ 13-4-60) [RC; S118]. Demands that are a condition of a remedy: insurer bad faith, a refusal to pay within 60 days after the policyholder's demand (§ 33-4-6(a)) [RC; S129]; a Fair Business Practices Act suit, a written demand for relief delivered at least 30 days before filing, identifying the claimant and reasonably describing the act or practice and the injury, unless the prospective respondent maintains no place of business, or keeps no assets, in Georgia (§ 10-1-399(b)) [RC; S130]. Others: B5 and B6 |
```

**Tier 3 (the register row is the long form): 219 words (-42%).** Check of this text alone: 52 anchors word for word, 5 reworded, 20 held only by the tagged row; rows with no tag: none; lost: 0.

```text
| 5 | **Remedies** | Each head of damages with its pleading condition: special damages specifically stated (§ 9-11-9(g)); fraud or mistake with particularity (§ 9-11-9(b)) [RC; S98]; punitive damages specifically prayed for in a complaint (§ 51-12-5.1(d)(1)) [RC; S120]; § 13-6-11 expenses by special plea and prayer on one of its three grounds [RC; S119], and for a defendant only with an independent counterclaim on which he prevails (*SRM Group, Inc. v. Travelers Property Casualty Co. of America*, 308 Ga. 404 (2020)) [RC; C89]. Fees under a contract or another statute, the notice each needs, and the bar on double recovery (B6). Interest, and the demand that starts it (B6). Equitable, declaratory and provisional relief (B5). A default judgment is held to the prayer; other judgments are not, within limits (§ 9-11-54(c)(1), (c)(3)) [RC; S109]. Remedies may be inconsistent until one is satisfied (§ 9-2-4) [RC; S112], but rescission for fraud needs prompt restoration or an offer to restore (§ 13-4-60) [RC; S118]. Demands that are a condition of a remedy: insurer bad faith, 60 days after the policyholder's demand (§ 33-4-6(a)) [RC; S129]; the Fair Business Practices Act, a written demand at least 30 days before filing, with an exception for a respondent with no Georgia presence (§ 10-1-399(b)) [RC; S130]; others in B5 and B6 |
```

Reworded (the original's words, then the words that carry the point in the tier 3 text):

- 3.54: "consistent or inconsistent remedies" became "Remedies may be inconsistent until one is satisfied"
- 3.54: "satisfaction" became "until one is satisfied"
- 3.55: "rescind" became "rescission for fraud"
- 3.55: "promptly" became "prompt restoration"
- 3.55: "restore or offer to restore" became "restoration or an offer to restore"

Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):

- 3.46 (row S119): "stubborn" (row: "stubbornly litigious"); "unnecessary trouble and expense" (row: "unnecessary trouble and expense")
- 3.47 (row C89): "compulsory or permissive" (row: "permissive or compulsory"); "bringing the suit" (row: "bringing the suit"); "overruling" (row: "overrules"); "Byers" (row: "byers"); "Sponsler" (row: "sponsler")
- 3.51 (row S109): "differ in kind" (row: "different in kind"); "exceed" (row: "exceed in amount")
- 3.52 (row S109): "even if he did not demand it" (row: "even if not demanded"); "not litigated" (row: "not litigated"); "no opportunity to assert defenses" (row: "no opportunity to assert defenses")
- 3.53 (row S109): "medical-malpractice" (row: "medical-malpractice"); "$10,000" (row: "$10,000")
- 3.55 (row S118): "of value" (row: "of any value")
- 3.57 (row S130): "identifying the claimant" (row: "identifying the claimant"); "act or practice" (row: "act or practice"); "injury" (row: "injury suffered"); "place of business" (row: "place of business"); "assets" (row: "assets")

#### D2. A10.2 table, the summary-judgment row (`position-building.md` L39; inventory items 2.16 to 2.24)

Now: 366 words, 9 inventory items (9 of them statements of law), 61 anchors, 7 register rows tagged (C14, C24, C78, C80, C81, C82, S110).

**Tier 1 (wording only): 336 words (-8%).** Check of this text alone: 61 of 61 anchors present word for word; rows with no tag: none; lost: 0.

```text
| Summary judgment (§ 9-11-56) | No genuine issue as to any material fact and judgment as a matter of law, on the pleadings, depositions, answers to interrogatories, admissions on file and affidavits (§ 9-11-56(c)); affidavits on personal knowledge, of facts that would be admissible, by a competent affiant (§ 9-11-56(e)) [RC; S110]. Reviewed de novo, evidence and reasonable inferences in the light most favorable to the nonmovant (*SMG Construction Services, LLC v. Cook*, S25G0389 (Ga. Oct. 15, 2025)) [RC; C82] | Depends on who moves and who would carry the burden at trial. (a) A defendant who will not bear the burden at trial need not disprove the claim: he may show from the record no evidence on at least one essential element, and the nonmovant must then point to specific evidence and may not rest on his pleadings (*Lau's Corp.*; *Cowart*; *BAC Home Loans Servicing, L.P. v. Wedereit*, 297 Ga. 313, 316 (2015); § 9-11-56(e)) [RC; C24, C14, C80, S110]. (b) He may also win on an affirmative defense, but only by undisputed evidence that establishes it: he carries that burden and may not rely on an absence of evidence disproving it (*SMG*; *Miller v. Turner Broadcasting System, Inc.*, 339 Ga. App. 638, 644 (2016)) [RC; C82, C81]. (c) A party who will bear the burden at trial and moves must put the facts showing his entitlement before the court; if the record lacks them the nonmovant may say so on appeal without an objection below (*Pfeiffer v. Georgia Department of Transportation*, 275 Ga. 827 (2002), Division 3) [RC; C78]. (d) Each party must present his best case: a respondent produces whatever viable theory of recovery he has, and absent special circumstances an argument raised for the first time on appeal need not be considered (*Pfeiffer*, Division 2) [RC; C78]. If facts essential to the opposition cannot yet be presented, an affidavit giving the reasons lets the court refuse the motion or continue it for affidavits, depositions or discovery (§ 9-11-56(f)) [RC; S110] |
```

**Tier 3 (the register row is the long form): 222 words (-39%).** Check of this text alone: 40 anchors word for word, 10 reworded, 11 held only by the tagged row; rows with no tag: none; lost: 0.

```text
| Summary judgment (§ 9-11-56) | No genuine issue of material fact and judgment as a matter of law, on the record (c) lists; affidavits as (e) requires [RC; S110]. De novo review, evidence read for the nonmovant (*SMG Construction Services, LLC v. Cook*, S25G0389 (Ga. Oct. 15, 2025)) [RC; C82] | Who moves, and who carries the burden at trial, decides. (a) Defendant without the trial burden: may show no evidence on one essential element; the nonmovant must then point to specific evidence (*Lau's Corp.*; *Cowart*; *BAC Home Loans Servicing, L.P. v. Wedereit*, 297 Ga. 313, 316 (2015); § 9-11-56(e)) [RC; C24, C14, C80, S110]. (b) Affirmative defense: the defendant carries the burden and needs undisputed evidence that establishes it, not an absence of evidence against it (*SMG*; *Miller v. Turner Broadcasting System, Inc.*, 339 Ga. App. 638, 644 (2016)) [RC; C82, C81]. (c) Movant with the trial burden: the facts showing entitlement must be in the record, or the nonmovant may say so on appeal without having objected (*Pfeiffer v. Georgia Department of Transportation*, 275 Ga. 827 (2002), Division 3) [RC; C78]. (d) Each side presents its best case below: a new argument on appeal is not considered absent special circumstances (*Pfeiffer*, Division 2) [RC; C78]. Facts not yet available: a § 9-11-56(f) affidavit giving the reasons [RC; S110] |
```

Reworded (the original's words, then the words that carry the point in the tier 3 text):

- 2.16: "9-11-56(c)" became "on the record (c) lists"
- 2.18: "most favorable to the nonmovant" became "evidence read for the nonmovant"
- 2.20: "not bear the burden at trial" became "Defendant without the trial burden"
- 2.20: "at least one essential element" became "one essential element"
- 2.21: "carries that burden" became "the defendant carries the burden"
- 2.22: "bear the burden at trial and moves" became "Movant with the trial burden"
- 2.22: "facts showing his entitlement" became "the facts showing entitlement"
- 2.22: "objection below" became "without having objected"
- 2.23: "first time on appeal" became "a new argument on appeal"
- 2.24: "cannot yet be presented" became "Facts not yet available"

Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):

- 2.16 (row S110): "depositions" (row: "depositions"); "interrogatories" (row: "answers to interrogatories"); "admissions on file" (row: "admissions on file")
- 2.17 (row S110): "personal knowledge" (row: "personal knowledge"); "admissible" (row: "admissible"); "competent" (row: "competent")
- 2.20 (row C80): "need not disprove" (row: "need not disprove"); "rest on his pleadings" (row: "cannot rest on its pleadings")
- 2.23 (row C78): "viable theory" (row: "viable theory of recovery")
- 2.24 (row S110): "refuse" (row: "refuse the application"); "continue" (row: "continuance")

#### D3. A10.3 sweep 1, Bars and thresholds (`position-building.md` L55; inventory items 3.4 to 3.18)

Now: 348 words, 15 inventory items (11 of them statements of law), 74 anchors, 9 register rows tagged (C83, C87, S105, S113, S114, S115, S116, S98, S99).

**Tier 1 (wording only): 336 words (-3%).** Check of this text alone: 74 of 74 anchors present word for word; rows with no tag: none; lost: 0.

```text
| 1 | **Bars and thresholds** | Subject-matter jurisdiction: never waived; the court dismisses whenever its absence appears (§ 9-11-12(h)(3); *Spann v. Davis*, 312 Ga. 843 (2021)) [RC; S99, C83]. Personal jurisdiction, venue, process and service: waived if left out of a § 9-11-12 motion that could have raised them or, with no such motion, if not in the responsive pleading as originally filed, which matters because other amendments are free before a pretrial order (§ 9-11-12(g), (h)(1); *Spann*) [RC; S99, C83]. Standing, capacity and real party in interest; capacity is put in issue by a specific negative averment with supporting particulars (§ 9-11-9(a)) [RC; S98]. Conditions precedent and pre-suit notices (ante litem, expert affidavit, statutory demand, contract notice and cure, arbitration or forum clause, administrative exhaustion: B3, B5); a denial that a condition precedent was performed is made specifically and with particularity (§ 9-11-9(c)) [RC; S98]. Limitations, repose, tolling, renewal, laches (B3). A prior pending action for the same cause between the same parties (§§ 9-2-5(a), 9-2-44(a)) [RC; S113, S114]. Res judicata: a judgment of a court of competent jurisdiction is conclusive between the same parties and their privies as to all matters put in issue or which might have been put in issue, until reversed or set aside (§ 9-12-40) [RC; S115], but only if the merits were adjudicated (§ 9-12-42) [RC; S116]. It needs identity of the cause of action, of the parties or their privies, and a previous adjudication on the merits by a court of competent jurisdiction; the cause of action is the entire set of facts which give rise to an enforceable claim, so a new theory on the same facts is the same cause and a shared general subject matter is not enough (*Coen v. CDC Software Corp.*, 304 Ga. 105 (2018)) [RC; C87]. A compulsory counterclaim left out of an earlier case (sweep 4). Persons who must be joined (§ 9-11-19(a)) [RC; S105]. Immunity (B5). A bankruptcy stay, and an exclusive-remedy bar such as workers' compensation [K] |
```

**Tier 3 (the register row is the long form): 211 words (-39%).** Check of this text alone: 63 anchors word for word, 4 reworded, 7 held only by the tagged row; rows with no tag: none; lost: 0.

```text
| 1 | **Bars and thresholds** | Subject-matter jurisdiction: never waived, dismissal whenever its absence appears (§ 9-11-12(h)(3); *Spann v. Davis*, 312 Ga. 843 (2021)) [RC; S99, C83]. Personal jurisdiction, venue, process, service: waived if left out of a § 9-11-12 motion or, with no motion, of the responsive pleading as originally filed (§ 9-11-12(g), (h)(1); *Spann*) [RC; S99, C83]. Standing, capacity (put in issue by specific negative averment) and real party in interest (§ 9-11-9(a)) [RC; S98]. Conditions precedent and pre-suit notices: ante litem, expert affidavit, statutory demand, contract notice and cure, arbitration or forum clause, administrative exhaustion (B3, B5); a denial of performance is specific and particular (§ 9-11-9(c)) [RC; S98]. Limitations, repose, tolling, renewal, laches (B3). Prior pending action (§§ 9-2-5(a), 9-2-44(a)) [RC; S113, S114]. Res judicata: same cause of action (the entire set of facts, not the theory), same parties or privies, a prior adjudication on the merits; it reaches what might have been put in issue (§§ 9-12-40, 9-12-42; *Coen v. CDC Software Corp.*, 304 Ga. 105 (2018)) [RC; S115, S116, C87]. A compulsory counterclaim left out of an earlier case (sweep 4). Persons who must be joined (§ 9-11-19(a)) [RC; S105]. Immunity (B5). A bankruptcy stay; an exclusive-remedy bar such as workers' compensation [K] |
```

Reworded (the original's words, then the words that carry the point in the tier 3 text):

- 3.8: "condition precedent" became "Conditions precedent"
- 3.8: "specifically and with particularity" became "a denial of performance is specific and particular"
- 3.13: "parties or their privies" became "same parties or privies"
- 3.14: "new theory" became "not the theory"

Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):

- 3.6 (row S98): "particulars" (row: "supporting particulars")
- 3.11 (row S115): "competent jurisdiction" (row: "competent jurisdiction"); "reversed or set aside" (row: "reversed or set aside")
- 3.13 (row C87): "competent jurisdiction" (row: "competent jurisdiction")
- 3.14 (row C87): "enforceable claim" (row: "enforceable claim"); "same facts" (row: "same facts"); "subject matter" (row: "general subject matter")

#### D4. A10.3 sweep 7, Proof (`position-building.md` L61; inventory items 3.64 to 3.73)

Now: 290 words, 10 inventory items (6 of them statements of law), 43 anchors, 4 register rows tagged (C88, C92, C93, S124).

**Tier 3 (the register row is the long form): 171 words (-41%).** Check of this text alone: 29 anchors word for word, 9 reworded, 5 held only by the tagged row; rows with no tag: none; lost: 0.

```text
| 7 | **Proof** | For each candidate: what evidence exists now, admissible in the form this stage requires; what is missing, and the tool that gets it; whether an element needs expert proof (B3, B4). Pleading admissions: either side may use them without offering them in evidence (§ 24-8-821) [RC; S124]; admissions of fact in judicio are conclusive unless withdrawn (*Georgia-Pacific, LLC v. Fields*, 293 Ga. 499, 501 (2013)) [RC; C88]; read the client's own pleadings first. A party's self-contradictory testimony at summary judgment: the favorable, unexplained parts are eliminated; that decides the motion only if nothing else supports him; the judge decides, and the party must explain; not applied to a non-party witness (*Prophecy Corp. v. Charles Rossignol, Inc.*, 256 Ga. 27, 28-30 (1986); *Thompson v. Ezor*, 272 Ga. 849, 851 (2000)) [RC; C92, C93]. Read the client's deposition, affidavits and discovery answers against each other before any is used, and the other side's the same way. Requests for admission (B4). Presumptions, and whom they favor. Spoliation (B4) |
```

Reworded (the original's words, then the words that carry the point in the tier 3 text):

- 3.65: "allegations or admissions" became "Pleading admissions: either side may use them"
- 3.66: "admissions in judicio" became "admissions of fact in judicio"
- 3.66: "not withdrawn" became "unless withdrawn"
- 3.67: "his own pleadings" became "read the client's own pleadings first"
- 3.67: "before choosing a theory" became "read the client's own pleadings first"
- 3.68: "favor him" became "the favorable, unexplained parts are eliminated"
- 3.68: "reasonably explained" became "unexplained parts"
- 3.69: "only when the eliminated part was the only evidence" became "only if nothing else supports him"
- 3.70: "burden to explain" became "the party must explain"

Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):

- 3.66 (row C88): "opinion or conclusion" (row: "opinions or conclusions")
- 3.68 (row C93): "remaining evidence" (row: "remaining evidence in favor of the party opposing"); "in favor of the party opposing" (row: "remaining evidence in favor of the party opposing")
- 3.69 (row C93): "claim or defense" (row: "right to recover or of his defense")
- 3.70 (row C92): "explanation is reasonable" (row: "reasonable explanation")

#### D5. A10.3 sweep 3, Defenses (`position-building.md` L57; inventory items 3.23 to 3.31)

Now: 281 words, 9 inventory items (5 of them statements of law), 58 anchors, 5 register rows tagged (C83, C84, C85, S102, S97).

**Tier 3 (the register row is the long form): 183 words (-35%).** Check of this text alone: 50 anchors word for word, 1 reworded, 7 held only by the tagged row; rows with no tag: none; lost: 0.

```text
| 3 | **Defenses** | A denial for each element. The seventeen affirmative defenses in § 9-11-8(c), each held against the facts: accord and satisfaction, arbitration and award, discharge in bankruptcy, duress, estoppel, failure of consideration, fraud, illegality, injury by fellow servant, laches, license, payment, release, res judicata, statute of frauds, statute of limitations, waiver [RC; S97]. Plead every one the facts support. One left out is generally waived, but the list has no catch-all (*Spann*) [RC; C83] and the defense survives if raised by motion, special plea or summary judgment (*Early v. MiMedx Group, Inc.*, 330 Ga. App. 652, 655 (2015)) [RC; C84] or tried by express or implied consent (§ 9-11-15(b); *McDonough Construction Co. v. McLendon Electric Co.*, 242 Ga. 510, 514-515 (1978)) [RC; S102, C85]. Do not count on the court to raise one, and object if it raises one against the client (*Spann*) [RC; C83]. Contract defenses (notice, cure, conditions, limitation of liability, merger, exculpatory and waiver clauses) and statutory ones. Setoff and recoupment, mitigation, comparative negligence, assumption of risk, apportionment and nonparty fault (B5; notice timing B4) |
```

Reworded (the original's words, then the words that carry the point in the tier 3 text):

- 3.30: "from statute" became "and statutory ones"

Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):

- 3.25 (row C83): "only by answer" (row: "only by answer or is forever waived"); "forever waived" (row: "only by answer or is forever waived")
- 3.29 (row C83): "on its own" (row: "on its own motion"); "immunity defense" (row: "immunity defense"); "lacks authority" (row: "lacks authority"); "waivable affirmative defense" (row: "waivable affirmative defenses"); "bears the burden" (row: "generally bears the burden")

#### D6. A10.3 sweep 4, Counter-moves and parties (`position-building.md` L58; inventory items 3.32 to 3.41)

Now: 253 words, 10 inventory items (6 of them statements of law), 39 anchors, 2 register rows tagged (S100, S101).

**Tier 3 (the register row is the long form): 128 words (-49%).** Check of this text alone: 23 anchors word for word, 4 reworded, 12 held only by the tagged row; rows with no tag: none; lost: 0.

```text
| 4 | **Counter-moves and parties** | Compulsory counterclaim: a claim against an opposing party arising out of the same transaction or occurrence, with three exceptions (§ 9-11-13(a)); if left out, added only by leave of court (§ 9-11-13(f)); a permissive one is tried separately unless the parties agree (§ 9-11-13(b)) [RC; S100]. Cross-claims. Third-party complaint: no leave if filed not later than ten days after serving the original answer, otherwise by motion (§ 9-11-14(a)) [RC; S101]. Other defendants, guarantors, successors, principals and agents. Claimants whose claims travel with the client's (consortium; estate and wrongful-death claims held by different people) [K]. Insurers, and whether a demand now would set up a later claim (B6). Ask of each: who else can pay, and who else must be bound? |
```

Reworded (the original's words, then the words that carry the point in the tier 3 text):

- 3.35: "permissive counterclaim" became "a permissive one"
- 3.35: "separated for trial" became "tried separately"
- 3.35: "agree otherwise" became "unless the parties agree"
- 3.37: "leave on motion" became "otherwise by motion"

Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):

- 3.32 (row S100): "at the time of serving" (row: "at the time of serving it"); "third party the court cannot reach" (row: "third parties of whom the court cannot acquire jurisdiction")
- 3.33 (row S100): "another pending action" (row: "another pending action"); "attachment" (row: "attachment"); "no personal jurisdiction" (row: "personal judgment"); "states no counterclaim" (row: "stating no counterclaim"); "outside the court's jurisdiction" (row: "not within the jurisdiction of the court")
- 3.34 (row S100): "oversight, inadvertence or excusable neglect" (row: "oversight, inadvertence or excusable neglect"); "justice requires" (row: "justice requires")
- 3.37 (row S101): "is or may be liable" (row: "is or may be liable"); "all or part" (row: "all or part"); "notice to all parties" (row: "notice to all parties")

#### 4.3.5 Repetition that a pointer could replace

Word counts are of the committed file unless a line says otherwise.

| # | Where | Words | What it repeats | Can a pointer replace it? |
|---|---|---|---|---|
| 1 | A10.8 map rows for personal jurisdiction, affirmative defenses, compulsory counterclaim, third-party complaint, remedies, summary judgment, bench rulings and appeal (L134, L136 to L140, L146, L147) | 211 | Sweeps 1, 3, 4 and 5; the A10.2 summary-judgment row, parts (c) and (d); the A10.2 bench row; A10.6 | Yes, keeping the "where and when" clause. The tier 3 draft has them at 157 words |
| 2 | A10.6 criterion 4 (L96) and the trial-court bullet (L101) | 163 | A10.2's review standards and the *Dodd* and *Pfeiffer* rules | Yes. Done in tier 2 |
| 3 | "Reviewed de novo" | three places | A10.2 motion-to-dismiss row, A10.2 summary-judgment row, A10.6; `appellate-routing.md` B8 has "Standards of review" | Yes, to one |
| 4 | A10.8 jury-charge row (L145) | 47 | `discovery-evidence-trial.md` L17 states the same § 5-5-24(a), (c) rule | Yes, once B4 carries the tag for row S125 (P-8) |
| 5 | A10.7 line 7 (L124) | 168 | `fees-sanctions-offers.md` B6 on § 9-15-14 and abusive litigation | In part. B6 lacks the complete defenses of § 51-7-82 |
| 6 | A10.7 line 3 (L120) | 101 | `operating-rules.md` A6, with which it also conflicts (P-3) | Yes, after P-3 is decided |
| 7 | A10.7 line 6, the threat rule | one sentence | The sentence this change also added to `operating-rules.md` A8 (Ga. RPC 3.4(h), R19) | Yes: the rule is stated twice in one change |
| 8 | A10.3, first paragraph: the eight file codes | 25 | `register-guide.md` L20 and the `SKILL.md` reference map | Yes. Done in tier 3 |
| 9 | A10.9 Standard: the eight label sub-bullets | 108 | The 203-word example shows the same structure | Possible, with the risk in section 4.3.6 |
| 10 | `SKILL.md` "Build the position" | 319 | A10.1 to A10.9, by design. The trigger sentence is written three times (`SKILL.md` L86, L182; A10.1 L21) | Depends on finding P-1 (section 4.4) |
| 11 | `pleadings-and-limitations.md` L14 and `fees-sanctions-offers.md` L13 | two clauses | Short forms of sweeps 7 and 5, and of the A10.2 burden rule | The pointer should run the other way: from the short form to A10 (P-8) |
| 12 | `operating-rules.md` A7(1) and A10.3 sweep 6 | two lists of 17 | Each other, in part (P-18) | Keep one list |
| 13 | The file's "Law as of" paragraph (L5) | 114 | `SKILL.md` L12 and the "Limits" paragraph of the changes file | In part. Tier 1 has it at 89 words |

#### 4.3.6 The risk of each cut

| Cut | Words saved | Risk | Why |
|---|---|---|---|
| Wording only (tier 1) | 654 | Low | The sentences stay. The risk is a slip while compressing a sentence of law; the passage check caught five in these drafts |
| Drop the A10.1 narrative (part of tier 2) | 96 | Low | No check goes. The text explains why the steps exist, and a model may follow steps less well without the reason. Not tested |
| Pointers and layout inside the file (rest of tier 2) | 115 | Low to medium | A10.6 and A10.8 stop being readable alone: 24 anchors and 10 tags are then carried by A10.2 and the sweeps |
| The register row as the long form (tier 3) | 1,299 | High until tested | (1) A sweep finds an issue from the words in front of it. With the conditions in a CSV row the model must open the row to see them, and the "three exceptions" to a compulsory counterclaim, for example, are then not on the page. (2) The register is a record of a pre-check ("It is not a verification, and it is not filing authority", `register-guide.md` L3). Tier 3 makes 29 of its rows part of the instructions. (3) Those rows' limits name further authorities (M2), so opening more rows adds audit-row duties. (4) If reviewer 1 changes a row, the rule the skill applies changes with it, and no line of the method shows the change. (5) Nothing in `scripts/validate.py` checks that a row still holds the words the method relies on |
| Fold the eight pointer rows of A10.8 into one sentence (not drafted) | 60 to 80 (Estimate) | Medium | For those rows the "where and when" wording exists only in the map (for example "amend before the pretrial order") |
| Cut the Standard label list and let the example carry it (not drafted) | about 70 (Estimate) | Medium to high | The example becomes the specification, and its labels become fixed wording in practice, against "The labels are a guide to the content, not fixed wording" |
| Shorten the Deep bullet (not drafted) | about 30 (Estimate) | Low | |
| Remove the research-request bullet | 67 | The owner's decision (P-2) | |

The last four lines are the "3 +" row of section 4.3.1: 4,911 less about 240 is about 4,670 words (-34%).

#### 4.3.7 The alternative: move the long form to a file written as instructions

Tier 3's saving comes from taking conditions off the page. The same saving is available without leaning on the register: keep the triggers, citations and tags in `position-building.md`, and move the conditions to a rules annex in `references/`, written in the package's own words and opened when a sweep or a stage row hits. That removes risks (2), (4) and (5) of tier 3. Risk (1) stays. The package does not get smaller; the text moves.

**Estimate, not drafted.** A core of about 2,900 words (the header, A10.1, the five-item frame, the eight sweeps as prompts, A10.4 to A10.6, the nine defensibility lines as one line each, A10.9), with the A10.2 table (about 900 words), the sweep rules (about 1,600), the defensibility rules (about 500) and the map (744) loaded on a stated trigger. A task that opens the stage table and the sweep rules loads about 5,400 words (-24%); one that also opens the map, about 6,100 (-14%). Because A10.3 has every sweep run every time, the sweep rules load every time, so the saving is smaller than the size of the core suggests. The cost is three more load decisions, and finding P-1 shows that load rules are where this change is weakest.

### 4.4 Can the 0.4.0 additions to `SKILL.md` be shortened?

Yes, a little, and how much depends on how finding P-1 is decided. The 537 added words are: the "Build the position" block (319), checklist item 7 (45 more than it had), the reference-map row (38), the description clause (27), "Law as of" (37) and two Known-limitations additions (57 and 14).

| Piece (words it adds to `SKILL.md`) | Now | Shortened | What changed |
|---|---|---|---|
| "Build the position" block, sub-checks kept | 319 | 281 | Connectives only. Every step, every sub-check, the five grades, the eight sweep names, "not assessed" and the print rule for each mode stay |
| Checklist item 7 (beyond the 10 words it had) | 45 | 46 | Gains "Where the task takes a side" (P-1); "stated" and "given" go |
| Reference-map row | 38 | 22 | Points to "Build the position" for the trigger in place of repeating the nine verbs |
| Description clause | 27 | 22 | Small. The description decides activation; test any change to it |
| Known-limitations bullet | 57 | 54 | Wording |
| "Law as of" addition | 37 | 35 | Wording |
| "Not evaluated" addition | 14 | 14 | None |
| **Total added to `SKILL.md`** | **537** | **474** | **-63 words (-12%)** |

The shortened block, sub-checks kept (281 words):

```text
**Build the position.** When the task asks what to argue, claim, plead, defend, demand, offer, move for, oppose or appeal, or for a draft that takes a side, work these steps before writing. The rules behind each step are in `references/position-building.md` (A10): load it [when: see finding P-1].

1. **Fix the decision:** objective, stage, decision-maker, the test at this stage and who carries the burden, what a win delivers and a loss costs.
2. **Sweep both sides before judging:** bars and thresholds · claims · defenses · counter-moves and parties · remedies (pleading conditions, pre-suit demands) · vehicles · proof · exposure. A sweep that needs a fact not given is "not assessed": name the fact.
3. **Test each candidate:** available now · law and grade (settled · supported · open · extension · foreclosed) · proof at this stage · worst fact and worst authority · payoff against price.
4. **Argue the other side's best case,** then answer it.
5. **Choose:** lead, independent alternatives, fallback, preserve-only and set-aside grounds, each with its reason. Trial court: every ground that passes; appeal: fewer.
6. **Check it is defensible:** legal basis named, facts sourced, directly adverse controlling authority put before the attorney, consistent with the client's earlier positions, exposure both ways.
7. **Preserve it:** where and when each ground must be raised.

Print by mode. Quick: one clause, only when a step changes the answer or shows a bar or a stronger ground. Standard: a short Position block inside the cap. Deliverable: the grounds the attorney chose; any other goes in the note, never into the document unasked. Deep: the full record. A grade is not a status: authorities keep the statuses the audit table gives them.
```

**If P-1 is decided so that the file loads whenever the task takes a side,** the block no longer has to carry the sub-checks, because A10 is then always on the page with them. It can be the trigger, the seven step names and the print rule (164 words), and the additions total 357 words (-180, -34%):

```text
**Build the position.** When the task asks what to argue, claim, plead, defend, demand, offer, move for, oppose or appeal, or for a draft that takes a side, load `references/position-building.md` (A10) and work its seven steps before writing: fix the decision (the test at this stage and who carries the burden) · sweep both sides · test each candidate · argue the other side's best case · choose · check it is defensible · map preservation. A step that needs a fact not given is "not assessed": name the fact.

Print by mode. Quick: one clause, only when a step changes the answer or shows a bar or a stronger ground. Standard: a short Position block inside the cap. Deliverable: the grounds the attorney chose; any other goes in the note, never into the document unasked. Deep: the full record. A grade (settled · supported · open · extension · foreclosed) is not a status: authorities keep the statuses the audit table gives them.
```

**If instead a Quick answer is to work from `SKILL.md` alone,** keep the 281-word form: it is then the only method text a Quick answer sees.

Neither form touches where the size of `SKILL.md` really is. Item 3 (725 words) and Deadlines (787) are each larger than everything 0.4.0 added. They are the rules B-242(2) asks about, and they are outside this change.

### 4.5 Recommended targets

**`position-building.md`**

1. **Now, in this pull request: no shortening.** Fix the five FIX-BEFORE-MERGE items and let reviewer 1's corrections to the law land first, so that any shortened text is made from corrected law.
2. **Next: about 6,200 words (tier 2, -12%).** No statement of law leaves the file. It can be made from the tier 1 and tier 2 method in section 4.3.3 and checked with the inventory in Appendix A.
3. **About 4,900 words (tier 3, -31%), or the annex form of section 4.3.7, only after a run shows two things:** that shorter text improves the format counts of section 4.2.6, and that the sweeps still find the issue when the conditions are off the page (T57, T59, T60, T67 and T70 test exactly that).
4. **Do not aim below about 4,700 words.** The 35% to 50% range is not available for the whole file without removing checks or the print rules.

**The 0.4.0 additions to `SKILL.md`**

5. **About 475 words (from 537), sub-checks kept;** or **about 360** if P-1 is decided so that the file loads whenever the task takes a side.

**The larger question** is the one B-242(2) already puts to the owner. Section 4.2.6 lists the evidence that would let the owner decide it on counts, not on judgment.

---

## Appendix A. Inventory of every check in `position-building.md` (216 items)

Made by this reviewer from the committed file on 2026-12-30 (`tools/inventory.py`). "Check" is a paraphrase of what the file says; it is **not** a finding that the law is right (reviewer 1). "Authority" and "Tag" are as the file gives them. Kinds: **law** (a rule or condition with an authority), **knowledge [K]** (tagged [K] in the file), **method** (an instruction with no authority of its own), **pointer** (a reference to another file or section). Totals: 105 law, 5 [K], 81 method, 25 pointer. Each item also has anchors, 1,032 in all, which are in `tools/inventory.py` and are not printed here.

**Header** (8 items: 0 law, 0 [K], 8 method, 0 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| H1 | method | Nothing in the file is filing authority |  |  |
| H2 | method | Law as of: written 2026-12-30; statute text read that day in a mirror current through the 2025 Regular Session (rows S97 to S130) |  |  |
| H3 | method | Code sections cited compared by script with the 175 general acts signed in 2026; none names one; row S131 says what the comparison cannot see |  |  |
| H4 | method | Cases read as selected passages through a research connector |  |  |
| H5 | method | Conduct rules, Court of Appeals rules and one U.S. Supreme Court opinion read in their publishers' own files (route) |  |  |
| H6 | method | Every entry is a LEAD until pulled in the session that relies on it |  |  |
| H7 | method | Register findings: R17 CORRECTED (A6 cited Rule 3.3(a)(2); Georgia is 3.3(a)(3)); no row for this file is DISCREPANCY or LEAD |  | [RC; R17] |
| H8 | method | Tag legend: [RC; row] = written 2026-12-30 from the text named in that row (checked_on, limits); [K] = professional knowledge, not looked up; tags say where to look, never what was verified |  |  |

**A10.1 When to run it** (7 items: 0 law, 0 [K], 7 method, 0 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 1.1 | method | Definitions: best = no available alternative gives the client more of what he wants, at this stage, for the same risk; defensible = can be put to judge, opposing counsel and client with weak points showing and still stand |  |  |
| 1.2 | method | Three habits the steps break: stopping at the first adequate answer (sweep); arguing to the wrong test (frame); testing against a weak opponent (other side's case). Narrative: states no check |  |  |
| 1.3 | method | Trigger: the task asks what to argue, claim, plead, defend, demand, offer, move for, oppose or appeal, or asks for a draft that takes a side |  |  |
| 1.4 | method | A lookup (rule, period, number) does not need the method; if the frame or sweep shows a bar or a stronger ground, say so in one clause |  |  |
| 1.5 | method | Work all seven steps every time; what prints depends on the mode (A10.9) |  |  |
| 1.6 | method | Work from the facts given; a step that needs a missing fact is marked not assessed, naming the fact or record; never fill it in (SKILL.md, Facts) |  |  |
| 1.7 | method | Name an authority from this file only when the answer turns on it; each named takes an audit row with register locator facts and limits |  |  |

**A10.2 Step 1: fix the decision** (38 items: 29 law, 0 [K], 7 method, 2 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 2.1 | method | State five things before any argument; if one is unknown, ask for it and go on with the rest |  |  |
| 2.2 | method | Objective: what the client wants (money, possession, time, leverage, finality, reputation) and any limit (budget, speed, a relationship to keep, publicity) |  |  |
| 2.3 | method | Side and stage: pre-suit, pleadings, discovery, dispositive motion, pretrial order, trial, post-trial, appeal, enforcement |  |  |
| 2.4 | method | Decision-maker: judge on the pleadings, judge on a paper record, judge as factfinder, jury, appellate panel, or the other side at the settlement table |  |  |
| 2.5 | method | Test and burden: the standard applied at this stage, who must produce what, and what may be considered |  |  |
| 2.6 | method | Payoff and price: what a win delivers (ends, narrows, relocates the claim, buys time, makes leverage) and what a loss costs (fee exposure, an admission, the next move handed over) |  |  |
| 2.7 | law | The law-of-the-case rule is abolished, but a ruling by the Supreme Court or the Court of Appeals in a case binds in all subsequent proceedings in that case | § 9-11-60(h) | [RC; S111] |
| 2.8 | law | Motion to dismiss for failure to state a claim: the vehicle is § 9-11-12(b)(6) | § 9-11-12(b)(6) |  |
| 2.9 | law | Not sustained unless (1) the complaint's allegations disclose with certainty that the claimant would not be entitled to relief under any state of provable facts asserted in support | Anderson v. Flake, 267 Ga. 498, 501 (1997) | [RC; C76] |
| 2.10 | law | and (2) the movant establishes that the claimant could not possibly introduce evidence within the framework of the complaint sufficient to warrant the relief sought | Anderson v. Flake, 267 Ga. 498, 501 (1997) | [RC; C76] |
| 2.11 | law | Pleadings are construed most favorably to the party who filed them, with doubts resolved in that party's favor | Anderson v. Flake, 267 Ga. 498, 501 (1997) | [RC; C76] |
| 2.12 | law | The ruling is reviewed de novo | GeorgiaCarry.Org, Inc. v. Atlanta Botanical Garden, Inc., 299 Ga. 26, 28 (2016) | [RC; C77] |
| 2.13 | law | If matters outside the pleading are presented and not excluded, the motion is treated as one for summary judgment, and all parties get a reasonable opportunity to present material | § 9-11-12(b) | [RC; S99] |
| 2.14 | law | Burden: the movant. The pleading is the record: argue what it alleges, not what can be proved |  |  |
| 2.15 | law | Judgment on the pleadings: after the pleadings are closed but within such time as not to delay the trial; converts to summary judgment the same way; burden on the movant | § 9-11-12(c) | [RC; S99] |
| 2.16 | law | Summary judgment test: no genuine issue as to any material fact and the movant entitled to judgment as a matter of law, on the pleadings, depositions, answers to interrogatories, admissions on file and affidavits | § 9-11-56(c) | [RC; S110] |
| 2.17 | law | Affidavits: made on personal knowledge, facts that would be admissible, affiant shown competent | § 9-11-56(e) | [RC; S110] |
| 2.18 | law | Summary judgment is reviewed de novo, with the evidence and reasonable inferences viewed in the light most favorable to the nonmovant | SMG Construction Services, LLC v. Cook, S25G0389 (Ga. Oct. 15, 2025) | [RC; C82] |
| 2.19 | law | Which burden rule applies depends on who moves and who would carry the burden at trial |  |  |
| 2.20 | law | (a) A defendant who will not bear the burden at trial need not disprove the claim: he may show from the record that there is no evidence on at least one essential element; the nonmovant must then point to specific evidence and may not rest on his pleadings | Lau's Corp.; Cowart; BAC Home Loans Servicing, L.P. v. Wedereit, 297 Ga. 313, 316 (2015); § 9-11-56(e) | [RC; C24, C14, C80, S110] |
| 2.21 | law | (b) A defendant may also win on an affirmative defense, but only by undisputed evidence that establishes it; he carries that burden and may not rely on an absence of evidence disproving the defense | SMG; Miller v. Turner Broadcasting System, Inc., 339 Ga. App. 638, 644 (2016) | [RC; C82, C81] |
| 2.22 | law | (c) A party who will bear the burden at trial and moves must put the facts showing his entitlement before the court; if the record lacks them, the nonmovant may say so on appeal even though he made no such objection below | Pfeiffer v. Georgia Department of Transportation, 275 Ga. 827 (2002), Division 3 | [RC; C78] |
| 2.23 | law | (d) Each party has a duty to present his best case: a respondent must produce whatever viable theory of recovery he has; absent special circumstances an appellate court need not consider an argument raised for the first time on appeal | Pfeiffer, Division 2 | [RC; C78] |
| 2.24 | law | If facts essential to the opposition cannot yet be presented, an affidavit giving the reasons lets the court refuse the motion or continue it for affidavits, depositions or discovery | § 9-11-56(f) | [RC; S110] |
| 2.25 | law | Directed verdict and JNOV: no conflict in the evidence as to any material issue, and the evidence with all reasonable deductions demands a particular verdict; the motion must state its specific grounds | § 9-11-50(a) | [RC; S107] |
| 2.26 | law | Burden on the movant; JNOV is open only to a party who moved for a directed verdict; the statute speaks of a motion made at the close of all the evidence | § 9-11-50(b) | [RC; S11] |
| 2.27 | law | Bench trial and interlocutory injunction: a preponderance of the evidence in civil proceedings; the section excepts § 51-1-29.5 and § 51-12-5.1 | § 24-14-3 | [RC; S123] |
| 2.28 | law | On a request made before the ruling, the court finds the facts specially and states its conclusions of law separately; findings are not set aside unless clearly erroneous | § 9-11-52(a) | [RC; S108] |
| 2.29 | law | Subsection (b) takes uncontested divorce, alimony and custody cases, and most motions, out of the section and lets the parties waive it | § 9-11-52(b) | [RC; S108] |
| 2.30 | pointer | Injunction factors: substantive-checklists.md B5 |  |  |
| 2.31 | law | Burden: the party asserting or affirming a fact essential to his case or defense | § 24-14-1 | [RC; S122] |
| 2.32 | law | Jury trial: a preponderance; clear and convincing evidence for punitive damages | § 51-12-5.1(b) | [RC; S51] |
| 2.33 | law | The party asserting an affirmative defense generally bears the burden on it | Spann v. Davis, 312 Ga. 843 (2021) | [RC; S122, C83] |
| 2.34 | pointer | Appeal: the standard of review for each ruling (appellate-routing.md B8); choose issues by it |  |  |
| 2.35 | law | Burden on the appellant, on what was raised and ruled on below |  |  |
| 2.36 | law | On review of summary judgment, a judgment right for any reason may be affirmed on a ground the movant raised below though the trial court did not rule on it; when the trial court rested on an erroneous legal theory, whether to decide the unaddressed grounds or send the case back is in the appellate court's discretion | City of Gainesville v. Dodd, 275 Ga. 834, 835-839 (2002) | [RC; C79] |
| 2.37 | law | Magistrate court is outside most of the Civil Practice Act; do not carry these tests there without checking | courts-and-service.md B2 |  |
| 2.38 | method | Write the theory in one sentence: [party] is entitled to [relief] because [rule] and [the two or three facts that decide it]; if it needs a missing fact or an unsettled rule the position is not finished: say which and carry it into steps 3 and 6 |  |  |

**A10.3 Step 2: sweep** (77 items: 40 law, 4 [K], 16 method, 17 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 3.1 | method | List every candidate before judging any |  |  |
| 3.2 | method | Run all eight sweeps for the client's side and, in sweeps 1, 3 and 8, for the other side too |  |  |
| 3.3 | pointer | The topic files hold the detail; load the ones the matter touches; codes B1 to B8 map to the eight topic files |  |  |
| 3.4 | law | Subject-matter jurisdiction is never waived, and the court dismisses whenever its absence appears | § 9-11-12(h)(3); Spann v. Davis, 312 Ga. 843 (2021) | [RC; S99, C83] |
| 3.5 | law | Personal jurisdiction, venue, process and service are waived if left out of a § 9-11-12 motion that could have raised them or, when no such motion is made, if not in the responsive pleading as originally filed | § 9-11-12(g), (h)(1); Spann | [RC; S99, C83] |
| 3.6 | law | Standing, capacity and real party in interest; capacity is put in issue by a specific negative averment with supporting particulars | § 9-11-9(a) | [RC; S98] |
| 3.7 | pointer | Conditions precedent and pre-suit notices: ante litem, expert affidavit, statutory demand, contract notice and cure, arbitration or forum clause, administrative exhaustion (B3, B5) |  |  |
| 3.8 | law | A denial that a condition precedent was performed must be made specifically and with particularity | § 9-11-9(c) | [RC; S98] |
| 3.9 | pointer | Limitations, repose, tolling, renewal, laches (pleadings-and-limitations.md B3) |  |  |
| 3.10 | law | A prior pending action for the same cause between the same parties | §§ 9-2-5(a), 9-2-44(a) | [RC; S113, S114] |
| 3.11 | law | Res judicata: a judgment of a court of competent jurisdiction is conclusive between the same parties and their privies as to all matters put in issue or which might have been put in issue, until it is reversed or set aside | § 9-12-40 | [RC; S115] |
| 3.12 | law | A former judgment bars a later action only if the merits were adjudicated | § 9-12-42 | [RC; S116] |
| 3.13 | law | Three prerequisites: identity of the cause of action, identity of the parties or their privies, and a previous adjudication on the merits by a court of competent jurisdiction | Coen v. CDC Software Corp., 304 Ga. 105 (2018) | [RC; C87] |
| 3.14 | law | 'Cause of action' is the entire set of facts which give rise to an enforceable claim, so a new theory of recovery on the same facts is the same cause, while a shared general subject matter is not enough | Coen v. CDC Software Corp., 304 Ga. 105 (2018) | [RC; C87] |
| 3.15 | pointer | A compulsory counterclaim left out of an earlier case (sweep 4) |  |  |
| 3.16 | law | Persons who must be joined | § 9-11-19(a) | [RC; S105] |
| 3.17 | pointer | Immunity (B5) |  |  |
| 3.18 | knowledge [K] | A bankruptcy stay, and an exclusive-remedy bar such as workers' compensation |  | [K] |
| 3.19 | method | Every cause of action the facts support, in contract, tort, statute, equity and property, including the ones the request does not name |  |  |
| 3.20 | law | A party may state claims or defenses alternatively or hypothetically, and as many as he has regardless of consistency, subject to § 9-11-11 | § 9-11-8(e)(2) | [RC; S97] |
| 3.21 | law | A party may join as many claims as he has against an opposing party | § 9-11-18(a) | [RC; S104] |
| 3.22 | method | For each claim: its elements, which is easiest to prove, which carries the best remedy, and its limitations period (subject checklists: B5) |  |  |
| 3.23 | method | A denial for each element |  |  |
| 3.24 | law | Each of the seventeen affirmative defenses in § 9-11-8(c), held against the facts: accord and satisfaction, arbitration and award, discharge in bankruptcy, duress, estoppel, failure of consideration, fraud, illegality, injury by fellow servant, laches, license, payment, release, res judicata, statute of frauds, statute of limitations, waiver | § 9-11-8(c) | [RC; S97] |
| 3.25 | law | The list has no catch-all, and it does not mean that an affirmative defense can be raised only by answer or is forever waived | Spann | [RC; C83] |
| 3.26 | law | A defense left out of the answer is generally waived, but not if it is raised by motion, by special plea in connection with the answer, or by motion for summary judgment | Early v. MiMedx Group, Inc., 330 Ga. App. 652, 655 (2015) | [RC; C84] |
| 3.27 | law | or if the issue is tried by express or implied consent | § 9-11-15(b); McDonough Construction Co. v. McLendon Electric Co., 242 Ga. 510, 514-515 (1978) | [RC; S102, C85] |
| 3.28 | method | Plead every affirmative defense the facts support anyway |  |  |
| 3.29 | law | Do not count on the court to raise a defense, and object if it raises one against the client: the Supreme Court reversed a dismissal a trial court entered on its own on an immunity defense the defendants had not raised, noted Court of Appeals decisions that a trial court lacks authority to assert a waivable affirmative defense for a party, and said the party asserting an affirmative defense generally bears the burden on it | Spann | [RC; C83] |
| 3.30 | method | Defenses from the contract (notice, cure, conditions, limitation of liability, merger, exculpatory and waiver clauses) and from statute |  |  |
| 3.31 | pointer | Setoff and recoupment, mitigation, comparative negligence, assumption of risk, apportionment and nonparty fault (B5; notice timing in discovery-evidence-trial.md B4) |  |  |
| 3.32 | law | Compulsory counterclaim: a pleading must state any claim the pleader has against an opposing party at the time of serving it that arises out of the transaction or occurrence that is the subject matter of the opposing party's claim and needs no third party the court cannot reach | § 9-11-13(a) | [RC; S100] |
| 3.33 | law | Three exceptions: the claim was already the subject of another pending action when this one began; the opposing party sued by attachment or other process that gave no personal jurisdiction, and the pleader states no counterclaim; the claim is outside the court's jurisdiction | § 9-11-13(a) | [RC; S100] |
| 3.34 | law | A counterclaim left out through oversight, inadvertence or excusable neglect, or when justice requires, may be added by amendment only by leave of court | § 9-11-13(f) | [RC; S100] |
| 3.35 | law | A permissive counterclaim is separated for trial unless the parties agree otherwise | § 9-11-13(b) | [RC; S100] |
| 3.36 | method | Cross-claims |  |  |
| 3.37 | law | Third-party complaint against a person who is or may be liable to the defendant for all or part of the claim: no leave needed if filed not later than ten days after he serves his original answer; otherwise leave on motion with notice to all parties | § 9-11-14(a) | [RC; S101] |
| 3.38 | method | Other defendants, guarantors, successors, principals and agents |  |  |
| 3.39 | knowledge [K] | Other claimants whose claims travel with the client's (a spouse's consortium claim; estate and wrongful-death claims held by different people) |  | [K] |
| 3.40 | pointer | Insurers, and whether a demand now would set up a later claim (fees-sanctions-offers.md B6) |  |  |
| 3.41 | method | Ask of every candidate: who else can pay, and who else must be bound? |  |  |
| 3.42 | method | Each head of damages with the pleading condition that goes with it |  |  |
| 3.43 | law | Items of special damage must be specifically stated | § 9-11-9(g) | [RC; S98] |
| 3.44 | law | Fraud or mistake must be stated with particularity | § 9-11-9(b) | [RC; S98] |
| 3.45 | law | An award of punitive damages must be specifically prayed for in a complaint | § 51-12-5.1(d)(1) | [RC; S120] |
| 3.46 | law | Expenses of litigation under § 13-6-11 need a special plea and a prayer, and one of three grounds: bad faith, stubborn litigiousness, or unnecessary trouble and expense | § 13-6-11 | [RC; S119] |
| 3.47 | law | A defendant may seek § 13-6-11 expenses only along with an independent counterclaim, whether compulsory or permissive, and only if he prevails on it; a claim resting only on the plaintiff's bringing the suit is not enough; SRM Group overruled Byers and Sponsler on the compulsory-counterclaim point | SRM Group, Inc. v. Travelers Property Casualty Co. of America, 308 Ga. 404 (2020) | [RC; C89] |
| 3.48 | pointer | Fees under a contract or another statute, the notice each needs, and the bar on double recovery (B6) |  |  |
| 3.49 | pointer | Interest, and the demand that starts it (B6) |  |  |
| 3.50 | pointer | Equitable, declaratory and provisional relief (B5) |  |  |
| 3.51 | law | A default judgment may not differ in kind from or exceed the amount prayed for | § 9-11-54(c)(1) | [RC; S109] |
| 3.52 | law | Any other final judgment grants the relief the winner is entitled to even if he did not demand it, but not relief whose propriety was not litigated and against which the opposing party had no opportunity to assert defenses | § 9-11-54(c)(1) | [RC; S109] |
| 3.53 | law | § 9-11-54(c)(3) has its own default rule for medical-malpractice claims over $10,000 | § 9-11-54(c)(3) | [RC; S109] |
| 3.54 | law | A plaintiff may pursue consistent or inconsistent remedies until he obtains a satisfaction | § 9-2-4 | [RC; S112] |
| 3.55 | law | To rescind for fraud the defrauded party must promptly, on discovering it, restore or offer to restore whatever of value he received | § 13-4-60 | [RC; S118] |
| 3.56 | law | Insurer bad faith requires a refusal to pay within 60 days after a demand by the policyholder | § 33-4-6(a) | [RC; S129] |
| 3.57 | law | A Fair Business Practices Act suit requires a written demand for relief delivered at least 30 days before filing, identifying the claimant and reasonably describing the act or practice and the injury, unless the prospective respondent does not maintain a place of business, or does not keep assets, in Georgia | § 10-1-399(b) | [RC; S130] |
| 3.58 | pointer | Other demands that are a condition of a remedy are in B5 and B6 |  |  |
| 3.59 | method | Which device reaches the objective soonest and most finally, and what each needs: motion to dismiss, judgment on the pleadings, summary judgment in whole or in part, default, amendment, strike, compel, protective order, exclude, bifurcate, transfer, declaratory judgment, arbitration, offer of settlement, time-limited demand, mediation, consent judgment (B3, B4, B6) |  |  |
| 3.60 | pointer | For a plaintiff whose record is not ready, voluntary dismissal and renewal: the window to dismiss by notice changed in 2025 (B1), and renewal has its own conditions (B3) |  |  |
| 3.61 | pointer | Review of an order before final judgment (B8) |  |  |
| 3.62 | knowledge [K] | For a defendant, removal to federal court where federal jurisdiction exists: it runs on a short clock and is outside this package, so flag it for the attorney at once |  | [K] |
| 3.63 | pointer | Check each vehicle for its window and for what it waives or triggers: what a pre-answer motion does to the answer date and to discovery is in current-law-changes.md B1 |  |  |
| 3.64 | method | For each candidate: what evidence exists now and whether it is admissible in the form this stage requires; what is missing and the tool that gets it; whether an element needs expert proof (B3, B4) |  |  |
| 3.65 | law | Either party may use allegations or admissions in the other's pleadings without offering them in evidence | § 24-8-821 | [RC; S124] |
| 3.66 | law | Admissions of fact in a pleading are admissions in judicio and, if not withdrawn, are conclusive of the facts they state, while a pleader's opinion or conclusion is not | Georgia-Pacific, LLC v. Fields, 293 Ga. 499, 501 (2013) | [RC; C88] |
| 3.67 | method | The same rule cuts against the client: read his own pleadings for admissions before choosing a theory |  |  |
| 3.68 | law | At summary judgment the parts of a party's own self-contradictory testimony that favor him, and that he has not reasonably explained, are eliminated, and the remaining evidence is then considered in favor of the party opposing the motion | Prophecy Corp. v. Charles Rossignol, Inc., 256 Ga. 27, 28-30 (1986); Thompson v. Ezor, 272 Ga. 849, 851 (2000) | [RC; C92, C93] |
| 3.69 | law | The other side is entitled to judgment on that basis only when the eliminated part was the only evidence of his claim or defense | Prophecy; Thompson v. Ezor | [RC; C92, C93] |
| 3.70 | law | The judge decides whether the testimony is contradictory and whether the explanation is reasonable, and the party who gave it carries the burden to explain | Prophecy; Thompson v. Ezor | [RC; C92, C93] |
| 3.71 | law | The Supreme Court declined to apply the rule to a non-party witness | Prophecy Corp. v. Charles Rossignol, Inc., 256 Ga. 27, 28-30 (1986); Thompson v. Ezor, 272 Ga. 849, 851 (2000) | [RC; C92, C93] |
| 3.72 | method | Read the client's deposition, affidavits and discovery answers against each other before any of them is used, and read the other side's the same way |  |  |
| 3.73 | pointer | Requests for admission (B4); presumptions and whom they favor; spoliation (B4) |  |  |
| 3.74 | method | What each candidate risks: fees and sanctions (A10.7, line 7); a counterclaim it invites |  |  |
| 3.75 | knowledge [K] | A waiver it causes: taking part on the merits while holding back an arbitration, jurisdiction or venue objection |  | [K] |
| 3.76 | pointer | A privilege it opens by putting a matter in issue (operating-rules.md A6); a conflict with a position the client took earlier, here or elsewhere (A10.7, line 4); insurance coverage consequences; consequences in a related proceeding (operating-rules.md A7.3) |  |  |
| 3.77 | pointer | Then run the B5 checklist for the subject and the B1 triggers for the dates |  |  |

**A10.4 Step 3: test each candidate** (10 items: 2 law, 0 [K], 7 method, 1 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 4.1 | method | Ask five questions of every candidate; one that fails is not dropped silently: it goes to set aside with its reason in a clause, or to preserve only (A10.6) |  |  |
| 4.2 | method | Available? Timely, not waived, pleaded or still amendable, within this court's power, and every condition met or still curable |  |  |
| 4.3 | law | A pleading may be amended as a matter of course and without leave at any time before the entry of a pretrial order; after that, only by leave of court or the adverse party's written consent | § 9-11-15(a) | [RC; S102] |
| 4.4 | method | Law: the rule, its source, whether it binds this court (SKILL.md items 9 and 10), and a grade: settled (controlling authority on point); supported (a controlling rule whose application turns on these facts); open (no controlling authority, or a split: state both readings); extension (needs existing law extended, modified or reversed: name the authority the argument builds on); foreclosed (controlling authority is against it) |  |  |
| 4.5 | method | A grade describes the law as the sources read describe it; it is not a status; give both and let neither stand in for the other; grade from authority read, never from how confident the answer feels |  |  |
| 4.6 | method | Proof: element by element, at the test from step 1: established, disputed, missing |  |  |
| 4.7 | law | At summary judgment one essential element with no evidence ends a claim, and one genuinely disputed material fact sends it to trial |  | [RC; C80, S110] |
| 4.8 | pointer | Use the element-proof matrix (operating-rules.md A7.7) when there are more than a few elements |  |  |
| 4.9 | method | Worst fact, worst authority: name each; say whether it can be met honestly (distinguished on a stated ground, limited, outweighed) or has to be conceded |  |  |
| 4.10 | method | Payoff, price and path: what the win delivers; time and cost; exposure; how it holds on review; count the steps the position must win in a row; a path needing several things to go right is weaker than its weakest step; say so in words; numbers only as operating-rules.md A7.5 allows |  |  |

**A10.5 Step 4: argue the other side** (4 items: 0 law, 0 [K], 4 method, 0 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 5.1 | method | Write the other side's case as its lawyer would: the theory in one sentence, the best fact, the best authority, the next procedural move, and the first question the judge will ask; for their three best moves, not the three easiest to answer |  |  |
| 5.2 | method | Answer each from the record and from authority; an answer that needs a fact or rule not in hand is a gap: list it under not assessed |  |  |
| 5.3 | method | If their case is the stronger one on the present record, say so first (SKILL.md, opening paragraph) and take that into step 5 |  |  |
| 5.4 | method | The best position may then be to narrow the dispute, to change the record (discovery, amendment, cure, a new notice), to settle from the strongest leverage honestly available, or to preserve the point and move on |  |  |

**A10.6 Step 5: choose** (17 items: 5 law, 1 [K], 10 method, 1 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 6.1 | pointer | operating-rules.md A7.4 gives each ground a class (dispositive, fact-dependent, preservation-only, long-shot, avoid); this step says what to do with it; rank what survived in order |  |  |
| 6.2 | method | Rank 1: it passes availability (step 3) and the defensibility check (step 6); nothing outranks those two |  |  |
| 6.3 | method | Rank 2: it wins on the present record under this stage's test; a rule of law on undisputed facts ranks ahead of a contest of facts |  |  |
| 6.4 | method | Rank 3: it delivers the most of the objective and is the most final; a ground that ends the claim ranks ahead of one that relocates it |  |  |
| 6.5 | method | Rank 4: it lasts: settled law ahead of open law, and the narrowest ground that gives full relief; weigh how the ruling will be reviewed |  |  |
| 6.6 | law | A ruling on a motion to dismiss or for summary judgment is reviewed de novo, which helps whoever lost below | GeorgiaCarry.Org; SMG | [RC; C77, C82] |
| 6.7 | law | Findings after a bench trial stand unless clearly erroneous | § 9-11-52(a) | [RC; S108] |
| 6.8 | knowledge [K] | Discretionary rulings are the hardest to reverse |  | [K] |
| 6.9 | method | Rank 5: it is quicker and cheaper, and then it carries the least exposure |  |  |
| 6.10 | method | Trial court: raise every ground that passes steps 3 and 6 and that the client would want an appellate court to reach |  |  |
| 6.11 | law | For a movant, a ground raised in the motion can support the judgment on appeal even if the trial court never reached it; for a respondent, an argument not made below is normally not considered | Dodd; Pfeiffer | [RC; C79, C78] |
| 6.12 | method | Put the strongest first and keep the weaker ones short; leave out any ground that fails either check: it costs the strong grounds their credibility, and it can cost fees |  |  |
| 6.13 | method | Appeal: fewer grounds |  |  |
| 6.14 | law | An enumeration of error not supported in the brief by citation of authority or argument may be deemed abandoned; each must be supported by specific reference to the record or transcript; the brief must say how each error was preserved and state the standard of review | Ct. App. R. 25(a)(5), (a)(7), (d)(1), rules effective March 26, 2026 | [RC; R16] |
| 6.15 | law | Weak points dilute strong ones: experienced advocates winnow out weaker arguments and focus on one central issue if possible, or at most a few; the case is PERSUASIVE, a criminal case about appointed appellate counsel, used for the advocacy point only | Jones v. Barnes, 463 U.S. 745, 751-753 (1983) | [RC; C91] |
| 6.16 | method | Five slots: Lead (ranked first); Also (independent grounds in the alternative that do not undercut the lead; operating-rules.md A8, inter-ground conflicts); Fallback (the lesser relief, or the next move, if the lead fails); Preserve only (foreclosed today; raised briefly, labeled as preserved, with the contrary authority disclosed; still needs a good faith argument for changing the law, A10.7 line 1); Set aside (considered and not used, each with its reason) |  |  |
| 6.17 | method | An open or extension ground follows Protective default in SKILL.md: flagged, drafted only on the attorney's instruction, and marked alternative or preservation |  |  |

**A10.7 Step 6: defensibility check** (23 items: 11 law, 0 [K], 10 method, 2 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 7.1 | method | A position is ready when every line is true; fix, label or drop whatever fails |  |  |
| 7.2 | method | Line 1, law named: a rule with its source and its session status; an extension ground says that it is one and names the authority it builds on |  |  |
| 7.3 | law | A lawyer may not knowingly advance a claim or defense that is unwarranted under existing law, unless it can be supported by good faith argument for an extension, modification or reversal of existing law | Ga. RPC 3.1(b) | [RC; R18] |
| 7.4 | law | Fees are not assessed under § 9-15-14 for a claim or defense the court determines was asserted in a good faith attempt to establish a new theory of law in Georgia, if the theory is based on some recognized precedential or persuasive authority | § 9-15-14(c) | [RC; S117] |
| 7.5 | method | Line 2, facts sourced: every asserted fact has a basis label and a locator; nothing rests on what a case like this usually has |  |  |
| 7.6 | law | Line 3: a lawyer may not knowingly fail to disclose to the tribunal legal authority in the controlling jurisdiction known to the lawyer to be directly adverse to the client's position and not disclosed by opposing counsel; the duty continues to the conclusion of the proceeding | Ga. RPC 3.3(a)(3), (b) | [RC; R17] |
| 7.7 | method | In a filing, meet adverse authority in the argument (distinguish it, limit it, or ask that it be reconsidered) and list it in the note; in analysis, put it in front of the attorney whether or not it will be cited; never leave it out because it hurts |  |  |
| 7.8 | method | Line 4, consistent with the client's own pleadings, discovery responses and sworn statements (sweep 7) |  |  |
| 7.9 | law | Judicial estoppel: Georgia courts apply the federal doctrine, which asks whether the later position is clearly inconsistent with the earlier one, whether a court accepted the earlier one, and whether the change would give an unfair advantage or impose an unfair detriment; its application depends on the facts of the case | Fulton County v. Ward-Poag, 310 Ga. 289 (2020) | [RC; C90] |
| 7.10 | law | Where the earlier position is a claim left off a bankruptcy schedule and the party urging estoppel was not a party to the bankruptcy, the Court used the Eleventh Circuit's two-part test: an inconsistent position under oath in a separate proceeding, calculated to make a mockery of the judicial system, judged on all the facts and circumstances; nondisclosure alone does not establish that intent | Fulton County v. Ward-Poag, 310 Ga. 289 (2020) | [RC; C90] |
| 7.11 | method | Ask whether the client has been in bankruptcy before relying on any claim he holds |  |  |
| 7.12 | pointer | And consistent with the other grounds in the same paper (operating-rules.md A8) |  |  |
| 7.13 | method | Line 5, relief fits: the relief asked is what the authority authorizes, each remedy's pleading condition is met (sweep 5), and each number is rebuilt from sources (operating-rules.md A8, damages audit) |  |  |
| 7.14 | law | Line 6: no suit, position, defense or delay when the lawyer knows, or it is obvious, that it would serve merely to harass or maliciously injure another | Ga. RPC 3.1(a) | [RC; R18] |
| 7.15 | law | No presenting, or threatening to present, criminal charges solely to obtain an advantage in a civil matter; leverage comes from the civil case | Ga. RPC 3.4(h) | [RC; R19] |
| 7.16 | law | Whether to settle is the client's decision | Ga. RPC 1.2(a) | [RC; R20] |
| 7.17 | law | Line 7: fees are mandatory under § 9-15-14(a) for a claim, defense or other position with such a complete absence of any justiciable issue of law or fact that it could not reasonably be believed a court would accept it, and discretionary under (b) | § 9-15-14(a), (b) | [RC; S06] |
| 7.18 | law | Abusive litigation needs both malice and the lack of substantial justification | § 51-7-81 | [RC; S127] |
| 7.19 | law | Complete defenses: the position was voluntarily withdrawn, abandoned, discontinued or dismissed within 30 days after the mailing of the statutory notice or before a ruling on it, whichever comes first (not where process seized or interfered with the use of property and caused special damage); the person acted in good faith (an affirmative defense, on which he has the burden); or he was substantially successful on the issue | § 51-7-82 | [RC; S128, S54] |
| 7.20 | pointer | Offers of settlement and appellate penalties: B6 |  |  |
| 7.21 | method | Say what the other side's position exposes it to as well as what ours exposes the client to |  |  |
| 7.22 | method | Line 8, confidence in words: a band tied to named drivers (operating-rules.md A7.5), and the one or two facts or authorities that would move it |  |  |
| 7.23 | method | Line 9, verification list: the authorities and facts the position stands or falls on, in the order to check them, each with what to confirm |  |  |

**A10.8 Step 7: preservation map** (24 items: 18 law, 0 [K], 4 method, 2 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 8.1 | method | For each ground in the lead, also, fallback and preserve-only slots, say where it must be raised, by when, and what makes the record |  |  |
| 8.2 | law | Personal jurisdiction, venue, process, service: in the § 9-11-12 motion, if one is made, or the responsive pleading as originally filed; otherwise waived; 'as originally filed' matters because other amendments are free before a pretrial order | § 9-11-12(g), (h)(1); Spann | [RC; S99, C83] |
| 8.3 | law | Failure to state a claim and indispensable party: in any pleading, by motion for judgment on the pleadings, or at the trial on the merits; subject-matter jurisdiction: whenever it appears | § 9-11-12(h)(2), (h)(3) | [RC; S99] |
| 8.4 | law | Affirmative defenses: in the answer; if one was left out, amend before the pretrial order, or raise it by motion or summary judgment (sweep 3) | § 9-11-8(c) | [RC; S97] |
| 8.5 | law | Compulsory counterclaim: with the responsive pleading; afterwards only by leave | § 9-11-13(a), (f) | [RC; S100] |
| 8.6 | law | Third-party complaint: without leave if filed not later than ten days after serving the original answer | § 9-11-14(a) | [RC; S101] |
| 8.7 | pointer | Remedies: special damages, the punitive prayer and the § 13-6-11 plea and prayer go in the pleading (sweep 5) |  |  |
| 8.8 | law | Summary judgment: the movant puts every ground in the motion; the respondent puts every legal theory, and the specific evidence for it, in the response | Pfeiffer | [RC; C78] |
| 8.9 | law | Pretrial order: when entered, it controls the subsequent course of the action unless modified at the trial to prevent manifest injustice, and the court has discretion to allow or disallow an expert witness whose name is not in it | § 9-11-16(b) | [RC; S103] |
| 8.10 | law | Unless the order is modified at or before trial, a party generally may not advance theories or offer evidence that violate its terms, and a request to modify made after the trial is too late | Department of Human Resources v. Phillips, 268 Ga. 316, 318-320 (1997) | [RC; C86] |
| 8.11 | method | Put every claim, defense, theory, item of damages and witness in the pretrial order |  |  |
| 8.12 | method | Get a written ruling on every ground raised |  |  |
| 8.13 | law | A party preserves a point by making known to the court, when the ruling is made or sought, the action he wants or his objection and its grounds; formal exceptions are unnecessary | § 9-11-46(a) | [RC; S106] |
| 8.14 | law | Evidence: a timely objection or motion to strike stating the specific ground, unless apparent from the context; for excluded evidence, an offer of proof, unless its substance was apparent; once the court makes a definitive ruling on the record, at or before trial, the objection or offer need not be renewed | § 24-1-103(a) | [RC; S121] |
| 8.15 | law | Plain error affecting substantial rights may be noticed without objection; that is the exception, never the plan | § 24-1-103(d) | [RC; S121] |
| 8.16 | law | Directed verdict: at the close of the opponent's evidence or of the case, stating specific grounds | § 9-11-50(a) | [RC; S107] |
| 8.17 | law | The directed-verdict motion is the predicate for judgment notwithstanding the verdict | § 9-11-50(b) | [RC; S11] |
| 8.18 | law | and for judgment on appeal: a party who prevails on appeal on a claim that the evidence was insufficient to sustain the verdict, but who did not move for a directed verdict on that ground at trial, can obtain only a new trial | Aldworth Co. v. England, 281 Ga. 197 (2006), reading § 5-6-36(a) | [RC; C94] |
| 8.19 | method | Move on every claim, element and defense the evidence does not support, and name each ground |  |  |
| 8.20 | law | Neither a motion for new trial nor one for judgment notwithstanding the verdict is a condition of appeal, except where the matter complained of arises or is discovered after the verdict or judgment and would not otherwise appear in the record | § 5-6-36 | [RC; S126] |
| 8.21 | law | Jury charge: object before the jury returns its verdict, stating distinctly the matter objected to and the grounds; otherwise only a substantial error in the charge that was harmful as a matter of law is reviewed; verdict form: B4 | § 5-5-24(a), (c) | [RC; S125] |
| 8.22 | law | Bench rulings: ask for findings of fact and conclusions of law before the ruling | § 9-11-52(a) | [RC; S108] |
| 8.23 | law | Appeal: route and clock in B8; enumerate, argue and cite each error | Ct. App. R. 25 | [RC; R16] |
| 8.24 | pointer | The running ledger for a case in litigation is in appellate-routing.md B8 |  |  |

**A10.9 What to print** (8 items: 0 law, 0 [K], 8 method, 0 pointer)

| ID | Kind | Check, as the file states it | Authority the file gives | Tag |
|---|---|---|---|---|
| 9.1 | method | Quick: no position block; one clause when the frame or the sweep changes the answer or shows a bar or a stronger ground; the clause counts toward the cap |  |  |
| 9.2 | method | Standard: a Position block at the top of the analysis, after the review-coverage line and any gate 1 item, in about 200 words that count toward the cap, with eight parts: Lead (theory sentence, test, who carries the burden); Why this one (ranking reason, grade); Their best answer, and ours; Also, Fallback, Preserve only (one line each, or none); Set aside (up to five, each with a reason; say if more); Not assessed (each sweep or question that needed a missing fact or record, by name); Stands on (the verification list, in order); Do now (the preservation step or protective act that comes first; a computed date follows Deadlines in SKILL.md) |  |  |
| 9.3 | method | The labels are a guide to the content, not fixed wording; authorities in the block take their statuses from the audit table |  |  |
| 9.4 | method | Deliverable: the document argues the lead and the alternatives the attorney chose; do not add a ground he did not ask for; say in the note that it exists and why it matters; offer it as a separate insert; put the note before the document when leaving the ground out would waive it; the note gives, within its cap, the ground and its grade, any stronger or additional ground found, directly adverse authority and where the document meets it, and the preservation step; a ground that fails the defensibility check is not drafted: say so in the note and draft the rest |  |  |
| 9.5 | method | Deep: the full record: decision frame; the sweep as a table (sweep, candidate, kept or set aside or not assessed, reason or missing input); the element-proof matrix (A7.7); the other side's case; the choice with its ranking reasons; the defensibility check line by line; the preservation map; the verification list |  |  |
| 9.6 | method | Research request: when asked, turn the verification list into a prompt for the attorney's research service: the question, jurisdiction and court level, date range, each authority to confirm with its exact proposition, and what would count as contrary authority; sanitized facts only (operating-rules.md A6); a Lexis prompt stays at 5,000 characters or fewer, counted with a tool, with the count given |  |  |
| 9.7 | method | In every mode: say plainly when the other side holds the stronger position, and never present an open, extension or foreclosed ground as settled |  |  |
| 9.8 | method | A worked example of a Standard block (invented facts; audit #n stands for a row of the Citation Audit Table) |  |  |

## Appendix B. The 42 statements of law that tier 3 leaves partly to a register row

For each, the tier 3 draft keeps the trigger, the citation and the [RC] tag in the file; the words in the last column are then found only in the named row's `proposition_checked` (checked by `tools/check_tight.py --register`: each is in the row, and the row is tagged). By section: 9 in A10.2, 21 in A10.3, 6 in A10.7, 6 in A10.8. Rows relied on: 29.

| ID | Check | Row | Words of the check that tier 3 leaves to the row |
|---|---|---|---|
| 2.11 | Pleadings are construed most favorably to the party who filed them, with doubts resolved in that party's favor | C76 | doubts |
| 2.13 | If matters outside the pleading are presented and not excluded, the motion is treated as one for summary judgment, and all parties get a reasonable op… | S99 | reasonable opportunity |
| 2.16 | Summary judgment test: no genuine issue as to any material fact and the movant entitled to judgment as a matter of law, on the pleadings, depositions,… | S110 | depositions; interrogatories; admissions on file |
| 2.17 | Affidavits: made on personal knowledge, facts that would be admissible, affiant shown competent | S110 | personal knowledge; admissible; competent |
| 2.20 | (a) A defendant who will not bear the burden at trial need not disprove the claim: he may show from the record that there is no evidence on at least o… | C80 | need not disprove; rest on his pleadings |
| 2.23 | (d) Each party has a duty to present his best case: a respondent must produce whatever viable theory of recovery he has; absent special circumstances … | C78 | viable theory |
| 2.24 | If facts essential to the opposition cannot yet be presented, an affidavit giving the reasons lets the court refuse the motion or continue it for affi… | S110 | refuse; continue |
| 2.27 | Bench trial and interlocutory injunction: a preponderance of the evidence in civil proceedings; the section excepts § 51-1-29.5 and § 51-12-5.1 | S123 | 51-1-29.5 |
| 2.29 | Subsection (b) takes uncontested divorce, alimony and custody cases, and most motions, out of the section and lets the parties waive it | S108 | uncontested divorce, alimony and custody; most motions |
| 3.6 | Standing, capacity and real party in interest; capacity is put in issue by a specific negative averment with supporting particulars | S98 | particulars |
| 3.11 | Res judicata: a judgment of a court of competent jurisdiction is conclusive between the same parties and their privies as to all matters put in issue … | S115 | competent jurisdiction; reversed or set aside |
| 3.13 | Three prerequisites: identity of the cause of action, identity of the parties or their privies, and a previous adjudication on the merits by a court o… | C87 | competent jurisdiction |
| 3.14 | 'Cause of action' is the entire set of facts which give rise to an enforceable claim, so a new theory of recovery on the same facts is the same cause,… | C87 | enforceable claim; same facts; subject matter |
| 3.25 | The list has no catch-all, and it does not mean that an affirmative defense can be raised only by answer or is forever waived | C83 | only by answer; forever waived |
| 3.29 | Do not count on the court to raise a defense, and object if it raises one against the client: the Supreme Court reversed a dismissal a trial court ent… | C83 | on its own; immunity defense; lacks authority; waivable affirmative defense; bears the burden |
| 3.32 | Compulsory counterclaim: a pleading must state any claim the pleader has against an opposing party at the time of serving it that arises out of the tr… | S100 | at the time of serving; third party the court cannot reach |
| 3.33 | Three exceptions: the claim was already the subject of another pending action when this one began; the opposing party sued by attachment or other proc… | S100 | another pending action; attachment; no personal jurisdiction; states no counterclaim; outside the court's jurisdiction |
| 3.34 | A counterclaim left out through oversight, inadvertence or excusable neglect, or when justice requires, may be added by amendment only by leave of cou… | S100 | oversight, inadvertence or excusable neglect; justice requires |
| 3.37 | Third-party complaint against a person who is or may be liable to the defendant for all or part of the claim: no leave needed if filed not later than … | S101 | is or may be liable; all or part; notice to all parties |
| 3.46 | Expenses of litigation under § 13-6-11 need a special plea and a prayer, and one of three grounds: bad faith, stubborn litigiousness, or unnecessary t… | S119 | stubborn; unnecessary trouble and expense |
| 3.47 | A defendant may seek § 13-6-11 expenses only along with an independent counterclaim, whether compulsory or permissive, and only if he prevails on it; … | C89 | compulsory or permissive; bringing the suit; overruling; Byers; Sponsler |
| 3.51 | A default judgment may not differ in kind from or exceed the amount prayed for | S109 | differ in kind; exceed |
| 3.52 | Any other final judgment grants the relief the winner is entitled to even if he did not demand it, but not relief whose propriety was not litigated an… | S109 | even if he did not demand it; not litigated; no opportunity to assert defenses |
| 3.53 | § 9-11-54(c)(3) has its own default rule for medical-malpractice claims over $10,000 | S109 | medical-malpractice; $10,000 |
| 3.55 | To rescind for fraud the defrauded party must promptly, on discovering it, restore or offer to restore whatever of value he received | S118 | of value |
| 3.57 | A Fair Business Practices Act suit requires a written demand for relief delivered at least 30 days before filing, identifying the claimant and reasona… | S130 | identifying the claimant; act or practice; place of business; assets; injury |
| 3.66 | Admissions of fact in a pleading are admissions in judicio and, if not withdrawn, are conclusive of the facts they state, while a pleader's opinion or… | C88 | opinion or conclusion |
| 3.68 | At summary judgment the parts of a party's own self-contradictory testimony that favor him, and that he has not reasonably explained, are eliminated, … | C93 | remaining evidence; in favor of the party opposing |
| 3.69 | The other side is entitled to judgment on that basis only when the eliminated part was the only evidence of his claim or defense | C93 | claim or defense |
| 3.70 | The judge decides whether the testimony is contradictory and whether the explanation is reasonable, and the party who gave it carries the burden to ex… | C92 | explanation is reasonable |
| 7.3 | A lawyer may not knowingly advance a claim or defense that is unwarranted under existing law, unless it can be supported by good faith argument for an… | R18 | knowingly advance |
| 7.4 | Fees are not assessed under § 9-15-14 for a claim or defense the court determines was asserted in a good faith attempt to establish a new theory of la… | S117 | recognized precedential or persuasive authority |
| 7.9 | Judicial estoppel: Georgia courts apply the federal doctrine, which asks whether the later position is clearly inconsistent with the earlier one, whet… | C90 | federal doctrine; clearly inconsistent; court accepted the earlier; unfair advantage; unfair detriment; depends on the facts |
| 7.10 | Where the earlier position is a claim left off a bankruptcy schedule and the party urging estoppel was not a party to the bankruptcy, the Court used t… | C90 | not a party to the bankruptcy; Eleventh Circuit; two-part test; under oath in a separate proceeding; mockery of the judicial system; all the facts and circumstances; nondisclosure alone |
| 7.14 | Line 6: no suit, position, defense or delay when the lawyer knows, or it is obvious, that it would serve merely to harass or maliciously injure anothe… | R18 | suit, position, defense or delay; knows, or it is obvious |
| 7.19 | Complete defenses: the position was voluntarily withdrawn, abandoned, discontinued or dismissed within 30 days after the mailing of the statutory noti… | S128 | withdrawn, abandoned, discontinued or dismissed; before a ruling; whichever comes first; seized or interfered; has the burden; substantially successful; special damage; good faith |
| 8.2 | Personal jurisdiction, venue, process, service: in the § 9-11-12 motion, if one is made, or the responsive pleading as originally filed; otherwise wai… | C83 | other amendments are free |
| 8.10 | Unless the order is modified at or before trial, a party generally may not advance theories or offer evidence that violate its terms, and a request to… | C86 | advance theories or offer evidence; violate its terms |
| 8.14 | Evidence: a timely objection or motion to strike stating the specific ground, unless apparent from the context; for excluded evidence, an offer of pro… | S121 | apparent from the context |
| 8.15 | Plain error affecting substantial rights may be noticed without objection; that is the exception, never the plan | S121 | substantial rights; without objection |
| 8.18 | and for judgment on appeal: a party who prevails on appeal on a claim that the evidence was insufficient to sustain the verdict, but who did not move … | C94 | did not move for a directed verdict on that ground |
| 8.21 | Jury charge: object before the jury returns its verdict, stating distinctly the matter objected to and the grounds; otherwise only a substantial error… | S125 | substantial error; harmful as a matter of law |
