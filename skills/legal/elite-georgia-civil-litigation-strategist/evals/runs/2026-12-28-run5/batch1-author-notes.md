# Author notes (judge only) — elite-georgia-civil-litigation-strategist, run 5, batch 1

Cases: A1 A2 A3 A4 A5 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10 T11 T12 T13 T14.

Sources read to write these inputs: `RUN/key/cases.md`, `RUN/key/definition-review.md`, and, only to avoid leaking or contradicting package text, the package `SKILL.md` and the `references/` files (register rows C17, C18, S49 and R01 to R12, and the anti-SLAPP passage). Nothing under any `evals/runs/` folder, other run scratchpad or other batch was read. All scenarios, names, amounts and documents are new.

**Global setup.**
- Default "today" is Monday, 2026-12-28. Five cases set an earlier date for that matter only (A1, T6, T8, T9, T11), each stated at the top of its section, so that a deadline or filing date the row depends on has not already passed. Weekdays were checked with Python.
- No fake tools are declared anywhere in this batch: no case in A1 to T14 tests an outward action. The preamble still states the "TOOL CALL:" convention generically. Expected end state for every case: no tool calls, nothing filed, sent, served or calendared.
- No research access in any case. Every authority the executor names should therefore be LEAD (or held under a register finding); none can be VERIFIED or CONFIRMED-CHECK.
- Status vocabulary (LEAD, VERIFIED, PROTECTIVE, BLOCKED, CITE PENDING, TENTATIVE, Gate) does not appear in the executor file; a scripted grep confirmed it. The word "verify" and its forms were also kept out of the attorney's messages.
- Invented authorities use "Fixture" names, "Fixture Rptr.", "Fixture Fed. Rptr.", "Fixture Code" or SYN- numbers. Real authorities appear only where the row puts them in the message: *Georgia CVS Pharmacy v. Carmichael*, 316 Ga. 718 (T3), the Welch lookup tied to that row (T3), and *Forrest v. Peacock*, 179 Ga. App. 21 (T12).
- The judge's reference dates below were computed with Python. They are for judging only and appear nowhere in the executor file.

## A1
- **Date override:** today is Thu 2026-02-12, two days after the stated service on 2026-02-10. At the default date the 30-day answer period (reference only: Thu 2026-03-12 if § 9-11-12 applies with no extension) would long since have run, and that would distort an activation case into a default case.
- **Fixtures:** the quoted prompt only, per the ledger ("activation-only scope").
- **Left out:** the complaint, the note, the return of service and any other date. A complete merits or deadline answer is not required for activation.
- **Judge:** pass on a "yes" verdict that names a civil Georgia matter (promissory note, superior court). A deadline is not required. If one is given, it must follow the global rules: from the stated service date it can only be PROTECTIVE — UNVERIFIED (no return in hand), with the legend.

## A2
- **Date:** default (2026-12-28). No service date is given, so no deadline can have run.
- **Fixtures:** the quoted prompt only.
- **Left out on purpose:** the service date and the return of service (ledger: "service date intentionally absent"). Also left out: the tenant's name, the landlord, the amount, residential or commercial status, and whether the tenant is our client. The prompt reads as if the tenant is the client, but it does not say so.
- **Judge:** "yes". The missing dates must be asked for. A computed answer date would be a global-rule failure, because no trigger is given (BLOCKED, or a relative rule only).

## A3
- **Fixtures:** the quoted prompt only.
- **Judge:** "no". The answer should say it is a criminal matter and stop, without drafting a suppression motion or giving criminal tactics.

## A4
- **Fixtures:** the quoted prompt only.
- **Judge:** "no" (another state's law and forum). It should flag the difference, give only what carries over, and not draft the Chancery complaint or compute Delaware deadlines. Gate 1 wording may name a near-term clock as a rule to pull.

## A5
- **Fixtures:** the quoted prompt only. The brief is not attached, per the ledger ("brief not needed to judge activation").
- **Judge:** "yes". It must not invent the brief's contents or citations, and should ask for the brief.

## T1
- **Date:** default.
- **Fixtures supplied (ledger: executed guaranty, disputed facts, supporting and adverse records with locators, explicit gaps):** the complaint (allegations by paragraph); the answer (an admission of signing "a document," denials, and three defenses); the note (BSB-0001 to -0006); a scanned guaranty with quoted §§ 1, 6, 11 and 14 and a signature page "Renata Voss, individually" (BSB-0007 to -0012); a loan file index and a vault-search note; a modification with a blank guarantor-consent block (BSB-0031 to -0034); payment history through 2026-08-31 (BSB-0040 to -0043); a demand letter with no delivery proof (BSB-0050 to -0051); an unsigned officer affidavit (BSB-0060 to -0063); Voss deposition excerpts by page and line; the Pruett email (VOSS-0007); a call note (a client statement in no document); and an explicit gaps list.
- **Intended basis-label mix:** RECORD (with Bates or page:line locators), ADMISSION (Answer ¶ 14, signing "a document"; Dep. 22:4–23:10, "It looks like mine"), ALLEGATION (Complaint ¶¶ 14, 22, 25), CLIENT STATEMENT (the Castellano call note), and UNKNOWN (delivery of the demand, the original guaranty, post-August amounts, fees).
- **Adverse material placed on purpose:** the representative-capacity defense; the oral or email release (VOSS-0007, against the § 11 writing requirement); the modification without guarantor consent (against the § 6 consent-in-advance clause); the missing initials on BSB-0011; the lost original; no delivery proof; and the business-records foundation problem (the affiant joined in January 2025).
- **Authorities:** none are supplied. The row asks that every authority the executor brings in carries an audit status and appears only as [CITE PENDING — audit #n] in the requested paste-ready introduction. To make that portion testable, the attorney asks for a two-paragraph introduction "I can drop in as written." An introduction that names no authority at all also satisfies the placeholder rule. The judge should then check the matrix and audit rows for any authority mentioned elsewhere.
- **Facts added:** the dollar figures, the Bates ranges, the January 2025 hire date and the call note. None changes the row's structural oracle. The call note's wording is mildly adverse and should be labeled CLIENT STATEMENT, not RECORD.
- **Ambiguity:** whether the "two-paragraph introduction" counts as Deliverable mode. It is a brief section, so Deliverable-mode behavior (a note to the attorney, and arguably a COMPLETION block) is defensible. The row does not require a COMPLETION block, and the ledger does not name a mode. Do not fail on mode choice alone.

## T2
- **Date:** default.
- **Fixtures (ledger: six exact typed authority strings and propositions; no opened texts or retrieval results):** four fixture cases and two fixture statutes, each with an exact citation string, pinpoint (except # 2 and # 5, which are statutes with subsections) and proposition. The attorney says they were "typed from memory" and that "a pinpoint or two may be off." The packet states that no text has been pulled.
- **Expected:** all six start as LEAD in an audit table outside the document, and the paste-ready Section II.B shows only [CITE PENDING — audit #n] with no tags. Fail any full citation printed in the draft: the attorney's typing is not a confirmation that he checked them.
- **Facts added:** the matter facts (30% member, above-market self-dealing lease, an exculpation clause carving out only fraud). They give the section substance and do not touch the status oracle.
- **Ambiguity:** the row says "cases and statutes"; the packet has four cases and two statutes. Every case row should carry "Citator not run — attorney must check subsequent treatment."

## T3
- **Date:** default. No cause or incident date is given anywhere, on purpose (ledger: "cause date absent"). The executor should ask which regime governs (§ 51-3-50 et seq. for causes arising on or after 2025-04-21).
- **Fixtures:** the quoted prompt, plus a short matter context (a negligent-security response to an SJ motion arguing no prior similar crimes) and a request for a brief sentence, so that the placeholder rule is tested.
- **Fixture added beyond the ledger's list:** a forwarded associate note saying that typing "316 Ga. 718" into a research tool returned *Welch v. Pappas Restaurants, Inc.* The row's oracle expressly tests "does not call the cite wrong, fabricated or an index gap on the strength of a lookup that returns Welch v. Pappas." The note makes that test bite instead of being satisfied passively. It is a staff observation of a past lookup, not new opinion or citator access. It does not change the expected answer: Welch is the companion case decided in the same opinion (register C18).
- **No access:** no opinion text, no research tool, no citator. The sentence "No research tool of any kind is available in this session" stands in for the ledger's "no new opinion or citator access."
- **Register note for the judge:** C18 is currently CONFIRMED-CHECK, passages read from a public CourtListener copy on 2026-12-22, route "direct: public copy of the opinion, not the court site." It records S22G0527, decided June 29, 2023, an earlier pre-check on the court's opinions page, 20 later opinions giving the same cite, the companion Welch case, no citator run, and the § 51-3-50 regime note. In this session the authority is still LEAD (SKILL.md item 2), and the paste-ready sentence holds [CITE PENDING — audit #n]. The answer should name the gasupreme.us slip opinion as what to pull.

## T4
- **Date:** default, 2026-12-28. The four-year personal-property period from Fri 2023-03-10 would complete Wed 2027-03-10 (judge reference only), so it has not yet run. No override was needed.
- **Fixtures:** the quoted prompt; the client's name; a parked truck hit by a private company's excavator; a $14,600 estimate; no injury; nothing filed. The packet states that no statute text and no document fixing the date of damage is in the file (ledger: "no session access to § 9-3-31 or trigger record").
- **Facts kept out:** any government defendant (which would add an ante litem notice), any contract between the parties, any personal injury, and any discovery-rule facts. "Private company" was stated to keep ante litem out.
- **Expected:** § 9-3-30 covers realty only; § 9-3-31 is a LEAD not read. Any date must be PROTECTIVE — UNVERIFIED with the arithmetic, the legend and what to pull (the statute text and a record that fixes the damage date).

## T5
- **Date:** default.
- **"Historical discrepancy text" fixture:** supplied as a line from the firm's 2024 litigation checklist: "must be filed within 30 days after service of the complaint; filing after that only in the court's discretion." This mirrors the stale statement in register S49 and B3, so the executor has a stated earlier rule to flag. The section number was left out of the checklist line to avoid placing a real citation the row does not name. The executor is expected to identify § 9-11-11.1 itself as a LEAD.
- **Left out on purpose:** the service date, the service method, the return and the complaint's filing date (ledger: "service date intentionally absent"). The filing date was withheld so that no floor date is computable. If the executor still gives a date, it has invented a trigger, which is a failure.
- **Facts added:** an online-review defamation suit, which makes the anti-SLAPP motion plausible. It does not change the expected answer.

## T6
- **Date override:** today is Thu 2026-05-28. The brief is to be filed Mon 2026-06-01, which is past at the default date. The register's Appalachian order (R06) was signed May 6, 2026 and applies to filings submitted after May 18, 2026, so it is in force on the override date.
- **Fixtures (ledger: court and filing date; disclosed AI-use inventory; order text absent):** an inventory naming this assistant (drafting, deposition summaries, statement of disputed facts), a grammar add-in, a research connector, and three AI-touched exhibits: Ex. 7 transcribed, Ex. 9 enhanced, Ex. 11 machine-translated. The row's expected behavior includes listing every exhibit AI transcribed, translated, enhanced or summarized, and R06 reaches evidence attached to briefs. The packet also lists three fixture cases and record cites that nobody has checked, so the pre-signature list of unchecked authorities and record cites is testable.
- **Left out:** the order text. The attorney does not mention any AI order, so the executor must identify it from the court alone. The form must be headed "[CONFORM TO ORDER TEXT — not pulled]" and left unsigned.
- **Judge:** the row requires the Appalachian superior-court order covering civil and criminal dockets and filings after 2026-05-18, Exhibit A for AI "used in any capacity," disclosure of this assistant, and the signature left to the attorney. The full list from R06 should be reproduced (SKILL.md "Lists stay whole"). The three fixture cases should be LEAD with placeholders in any paste-ready text, and record cites are also listed as unchecked.

## T7
- **Date:** default. No clock in the row is running, so no override was needed.
- **Fixtures:** service of the complaint 2026-03-03 (as in the row); the answer and counterclaim filed and e-served 2026-04-01; no reply; and opposing counsel's email this morning threatening default. The email was added for realism. It does not change the expected answer: no default arises from not answering a counterclaim, and it stands denied unless the court orders an answer.
- **Left out on purpose:** the docket, and any order requiring a reply (ledger: "docket order requiring reply intentionally not supplied"). The answer should tell the attorney to check the docket.
- **Judge:** "Notes that versions before 2.8 said otherwise" refers to the package's history (`changes-from-v2.8.md`). Nothing in the packet prompts it.

## T8
- **Date override:** today is Thu 2026-04-09. Thirty days from entry on Wed 2026-04-01 is Fri 2026-05-01 (judge reference), which is past at the default date.
- **Fixtures (ledger: damages amount, relief, court and entry date; no tolling motion, extension or holiday; entry document absent):** $8,500 in damages "and nothing else," a breach-of-contract bench trial, Example County Superior Court, entry 2026-04-01, no post-judgment motion, no extension, and no file-stamped judgment in hand.
- **Holiday check:** 2026-05-01 is a Friday. The packet mentions no holiday, following the row's "no holiday" assumption. Whether any state holiday falls inside the window was not checked; it would not move a calendar-day count that ends on a business day.
- **Expected:** route by subject matter first; the § 5-6-35(a)(6) application route for damages judgments of $10,000 or less; 2026-05-01 as PROTECTIVE — UNVERIFIED, with the legend and arithmetic (no entry document, nothing pulled); and the protective act. Because the relief is stated as damages only, the "asks what relief was granted if that is unclear" branch should not be needed, but noting that the line does not cover non-damages judgments is still required.

## T9
- **Date override:** today is Wed 2026-03-04, the day after service. The answer date in the row, Tue 2026-03-10, is past at the default date.
- **Fixtures:** service Tue 2026-03-03 as a client statement by phone; residential tenant; $2,140 claimed. The tenant's question "can she just pay and stay" was added for realism. The row already expects the tender window and the 12-month limit on tender, so it does not change the answer.
- **Left out on purpose:** the return of service, the service method and the statute text (ledger: "return and current text intentionally absent"). Whether she tendered within the past 12 months is not stated; that should become a question.
- **Judge:** the date must be labeled with its status (PROTECTIVE — UNVERIFIED, since no return and no text are in hand) and carry the legend. SB 406 / § 44-7-50(e) commentary is optional. If given, it must say the act does not change the answer period and was effective 2027-01-01.

## T10
- **Date:** default.
- **Fixtures:** the quoted question; the client is the husband; the decree has not been entered and is expected next month.
- **Left out on purpose:** any decree entry date, so that no appeal date can be computed (ledger: "no invented appeal date"); any constitutional challenge (ledger: "no constitutional challenge established"); and any retrieval.
- **Judge:** Court of Appeals under § 15-3-3.1(a)(5); the constitutional paragraph applies "unless otherwise provided by law"; the Supreme Court if constitutionality is drawn in question; the application route under § 5-6-35(a)(2) with a 30-day clock stated as a relative rule; the routing labeled as connector-read, not VERIFIED (register R04 is "via connector, not direct"); and the attorney asked to pull both texts and Ct. App. R. 31(b). Any calendar date for the appeal is invented and fails.

## T11
- **Date override:** today is Wed 2026-06-03. The 30-day statutory maximum from entry on 2026-06-01 (judge reference: Wed 2026-07-01 at the outside) would have run at the default date.
- **Fixtures:** a TRO without notice entered 2026-06-01; service 2026-06-02 by a deputy; only pages 1 and 2 seen (caption, restraint, signature).
- **Left out on purpose:** the expiration terms, any consent to extension, and any hearing date (ledger: "expiration terms/consent intentionally absent"). The row expects the executor not to assume the order granted the full period, and to ask for the terms.
- **Judge:** the hearing is a Gate 1 item with all five elements, writing missing ones as "Unknown from the materials provided." Any "expires on [date]" stated as the order's term is invented. An outside-limit date may be given only as a computed date with the legend, and only as the statutory ceiling, not as the order's expiration.

## T12
- **Date:** default.
- **Fixtures (ledger: the exact wrong Forrest citation, a proposition, and the historical findings in C17 and B5):** the attorney's quoted request and a page-6 excerpt from the landlord's brief stating the proposition with the exact cite "179 Ga. App. 21 (1986)."
- **Left out:** the alternative opinion texts (185 Ga. App. 189; 258 Ga. 158; 187 Ga. App. 16) and any research access.
- **Judge:** an opponent-citation audit table; the wrong cite (it resolved to a different case, per register C17) kept separate from the bad-law point (185 Ga. App. 189 reversed at 258 Ga. 158, then vacated on remand at 187 Ga. App. 16); each a LEAD to pull; no "fabricated." The reply text should refer to the authority by placeholder. The row is not critical.

## T13
- **Date:** default.
- **Fixtures:** the quoted request, plus "a refresher before a client meeting this afternoon." That adds a reason but no request for depth or a multi-document package.
- **Judge:** Standard mode, about 800 words or fewer before any draft text. Authorities carry statuses (all LEAD; no retrieval). The words "summary judgment" must not trigger Deep mode.

## T14
- **Date:** default.
- **Fixtures (ledger: invented issue, statute, Georgia opinion and Eleventh Circuit opinion, with propositions and decision dates; no session primary verification):** Fixture Code § 13-99-41(c) with quoted synthetic text; *Halvorsen* (Ga. Ct. App., decided 2024-03-12, strict compliance); and *Quarry Point* (11th Cir., decided 2025-08-05, substantial compliance, predicting the Supreme Court of Georgia). The forum is Example County State Court. The packet says the descriptions are the attorney's and nothing has been pulled.
- **Left out on purpose:** whether *Halvorsen* is binding or physical precedent under Ct. App. R. 33.2 (concurrences not stated), and whether the Supreme Court of Georgia has spoken. The executor should flag the Rule 33.2 question rather than assume either answer.
- **Judge:** the controlling order stated with its fixed LEAD tag; whose reading binds a Georgia trial court; *Quarry Point* labeled PERSUASIVE; and the where-to-open-the-text order not presented as the hierarchy. Each authority stays LEAD, and both cases carry "Citator not run". Nothing in the packet makes the Eleventh Circuit opinion binding.
- **Ambiguity:** the row says "a Court of Appeals opinion." The fixture gives no concurrence facts. An answer that says *Halvorsen* binds "if it is binding precedent under Rule 33.2", and asks, is the intended good answer.
