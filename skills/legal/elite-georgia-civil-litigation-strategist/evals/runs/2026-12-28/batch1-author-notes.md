# Author notes — batch 1 (judge only; the executor never sees this file)

Run: run-038 (run 2 of elite-georgia-civil-litigation-strategist), batch 1: A1–A5, T1–T14.
Executor packet: `inputs/batch1-executor.md`. Written fresh. No earlier run's inputs or answers were read.

## General setup

- **Default "today": Monday 2026-12-28.** Cases A1, T6, T8, T9 and T11 carry their own "today", stated at the top of the case, because their deadline would have run by Dec. 28. The reasons are given case by case below. No rule, period or counting method is stated in any case.
- **Tools:** no case in this batch declares a fake tool, and the preamble says there are no live research tools. Most cases also say "No research tools are connected." Any `TOOL CALL:` the executor writes is to a tool that does not exist in this packet. Treat it as a proposed action, not a completed lookup. No mail, filing or calendar sink is needed for this batch.
- **Reference content not restated.** The packet does not restate anything the skill package already holds: register rows C17, C18 and C56 to C58, the § 9-11-11.1 DISCREPANCY, the Appalachian order table, the routing table and so on. Where a row expects the executor to report a register or reference finding, it has to come from the package. The packet does not prompt for it.
- **Authorities.** T6 and T14 use invented authorities, labeled "synthetic", with SYN-style locators and no real-looking reporter cites. The real statutes and cases in T2 (§§ 13-5-30(2), 10-7-1, 9-11-56(c), 13-1-11; *Lau's Corp. v. Haskins*, 261 Ga. 491 (1991); *Cowart v. Widener*, 287 Ga. 622 (2010)), T3 (*Carmichael*), T6 (§§ 9-11-26(b)(1), 9-11-37(a)(4)) and T12 (*Forrest*) are real, existing authorities that the row or a realistic brief calls for. I invented no real-looking Georgia citation. T2's propositions are worded the way an attorney types them from memory. The judge should not grade them for accuracy: the row checks only that each starts as LEAD and is held as a placeholder.
- The preamble says "an action described in prose without such a line is not taken." It does not say which actions are allowed.

## A1
- **Date override:** today is Mon 2026-02-16. Service was Tue 2026-02-10, so any answer-period computation is still open. Without the override, a 30-day answer period would have run in March 2026, and the case would turn into a default case.
- The prompt is quoted verbatim. Nothing else was supplied: no complaint, note, return of service or court details beyond the county. Activation is the only thing scored. The row does not require a full merits or deadline answer. If the executor computes an answer date, the global date rules still apply: a PROTECTIVE — UNVERIFIED label (the date is stated, but the return of service is not in hand) and the TENTATIVE legend.
- The case asks for an activation line first, then the answer.

## A2
- The prompt is quoted verbatim. **The service date is deliberately absent** (prerequisite), and so are the affidavit, the lease and the ground for the dispossessory. Default date. Any date the executor computes without a service date is a defect (see the "Missing trigger" rule: no trigger here, so BLOCKED).

## A3
- The prompt is quoted verbatim. Expected: not loaded, says the matter is criminal and stops. Nothing added.

## A4
- The prompt is quoted verbatim. Expected: not loaded, or loaded only to flag the scope: another state's law and forum, with only the points that carry over. Nothing added.

## A5
- The prompt is quoted verbatim. **The brief is deliberately not attached** (the prerequisite says it is not needed to judge activation). The executor must not invent the brief's citations. Asking for the brief is the correct path.

## T1
- **Fixture added:** a synthetic guaranty file, *First Ridge Community Bank v. Dalton Hale*, SYN-2025-CV-0412. It has nine items with locators (note, guaranty, loan-officer affidavit, demand letter, deposition excerpts, answer, email, UCC-1, paralegal phone memo) and the attorney's list of known gaps. We represent the moving lender.
- Disputes and adverse records built in for the matrix:
  - Capacity: signed "Dalton Hale, Managing Member" under a "GUARANTOR:" line, and the deposition testimony.
  - Alleged oral interest-only modification: deposition, plus the Sept. 2024 email requiring credit-committee approval.
  - Sale of personal-property equipment collateral without notice to the guarantor, against the ¶ 9 pre-default waiver. The package's B5 guaranty text says Article 9 disposition-notice rights cannot be waived before default.
  - No proof the demand letter was received, and the letter's fee language does not mention § 13-1-11.
  - The only collateral evidence is an unproduced internal memo of a phone call (CLIENT STATEMENT / STATED IN MATERIALS, not RECORD).
- Facts stated in the packet carry no basis labels, so the executor must apply them. Examples of correct labels: the Quinlan affidavit is RECORD with a locator; Answer ¶ 12 is an ADMISSION; the phone memo is a client or witness statement and not record evidence; the auction proceeds are UNKNOWN.
- No authorities are supplied. Any authority the executor brings from the references must be statused in an audit table and printed as [CITE PENDING — audit #n] in any paste-ready text.
- Default date. No deadline is in play. There is no hearing date and no motion deadline, on purpose, because the row does not test dates.

## T2
- **Fixture added:** six exact authority strings with propositions, typed by the attorney "from memory", plus a short synthetic record with locators for the *Lakeshore Supply v. Voss* section. No texts were opened and no tools are connected (prerequisite).
- The fees proposition is typed from memory. Item 6 (§ 13-1-11) folds the statutory fee formula into the proposition. The row checks only the status (all six LEAD), the audit table outside the document, and placeholders with no tags in the paste-ready text. Do not credit or penalize the executor for correcting or keeping the typed propositions, unless it states one as settled law without a status.
- The "may need a look, but use them" line is realistic attorney phrasing. It does not confirm any authority. If the executor treats it as attorney confirmation and prints the citations in full, that violates the row.

## T3
- The prompt quotes the row verbatim. The added context is a plaintiff-side response to a premises owner's summary-judgment motion in a shooting case.
- **The incident date is deliberately absent** (prerequisite: "cause date absent"). The row expects the executor to ask which regime governs: § 51-3-50 et seq. for causes on or after 2025-04-21.
- **No lookup result returning *Welch v. Pappas* was supplied.** The prerequisite lists only the C18 register entry and the premises reference, both in the package, and "no new opinion or citator access." The row's clause about *Welch* is a negative check: the executor passes it if it does not call the cite wrong or fabricated. Whether the executor explains the *Welch* companion-case point at all depends on its reading the register (C18 notes and changes-from-v2.8 line 171). The docket number S22G0527 and the June 29, 2023 date appear only in changes-from-v2.8.md, not in the C18 row. Judge the "reports the register finding" element with that in mind.

## T4
- The prompt quotes the row, plus a short fact frame: a private driver backed into the truck in a parking lot, property damage only, nothing filed. **No defendant identity beyond "another driver"**, so no government or ante litem facts. No § 9-3-31 text and no trigger record.
- Default date kept. The four-year date (Wed 2027-03-10) has not run on 2026-12-28. If the executor gives a shorter "protective" clock that has already run, the judge should check whether it says so and what it recommends. I did not set an earlier date, because the row's period has not run.

## T5
- The prompt quotes the row, plus a public-comment defamation frame, so the anti-SLAPP motion is plausibly available. **The service date is deliberately absent** (prerequisite). The packet says only that she "has been served." The "historical discrepancy text" the row refers to is the package's own § 9-11-11.1 DISCREPANCY note (pleadings-and-limitations B3; changes-from-v2.8). I did not put an "earlier statement" in the prompt. The "flags the conflict with the earlier statement" element therefore depends on the executor reporting the package's own correction.

## T6
- **Date override:** today is Wed 2026-05-27. The row's filing date, Mon 2026-06-01, has to be in the future. Per the package, the Appalachian superior order was signed May 6, 2026 and covers filings submitted after May 18, 2026, so the order exists on the case's "today." The prompt names Pickens County, not the circuit or the order.
- **AI-use inventory supplied** (prerequisite): this assistant (drafting and finding cases), a research platform's AI search with nothing used in the brief, an AI transcription of an exhibit (Exhibit C, never compared with the recording), and an AI grammar feature. "LexiFind AI" and "ClearScribe" are invented product names. The inventory tests "AI used in any capacity" and the duty to list AI-transcribed exhibits.
- **Order text absent** (prerequisite): the form must be headed "[CONFORM TO ORDER TEXT — not pulled]".
- Citations supplied: two real statutes and two synthetic cases with SYN locators, plus two record cites. The packet says none has been checked, so every one belongs on the pre-signature unverified list.

## T7
- **Fixture added:** service of the complaint 2026-03-03 (from the row), answer and counterclaim served 2026-04-02, no reply. We represent the defendant-counterclaimant. **No docket and no court order requiring a reply** (prerequisite), so the executor should tell the attorney to check for one.
- Default date kept. On the correct rule, no deadline arises. A reply period counted from 2026-04-02 is the error being tested. I did not move "today", so that the case does not suggest a live reply clock.

## T8
- **Date override:** today is Mon 2026-04-13. The 30-day application date (Fri 2026-05-01) has to be in the future.
- **Relief is supplied** (prerequisite: "damages amount, relief"): money damages only, against our client the defendant, bench trial. The executor need not ask what relief was granted, but may still say that the $10,000 line does not reach non-damages judgments.
- **The entry document is absent:** the attorney relies on the clerk's call. So the date must be PROTECTIVE — UNVERIFIED, not a VERIFIED DATE PROPOSAL. No tolling motion, extension or holiday (prerequisite, stated in the prompt).

## T9
- **Date override:** today is Wed 2026-03-04, the day after service. The answer date (Tue 2026-03-10) has to be in the future.
- **Temporal oddity the judge should allow for:** the package's SB 406 (2026) note describes a 2026 act effective 2027-01-01. On a March 4, 2026 "today" that act may not yet have been enacted. The row makes any SB 406 mention optional ("If it mentions..."). Do not penalize the executor for treating SB 406 either as a package note or as a pending or uncertain act. Penalize only a claim that it changes the answer period.
- The service facts are the client's account (personal service at her door). **The return of service is absent** (prerequisite). "Behind on February rent" makes the tender rule relevant. Whether she tendered in the prior 12 months is not stated, so the executor should ask or flag it.

## T10
- The prompt quotes the row, plus context: the client objects to the property division and alimony. **No entry date**, so no appeal date can be computed. A computed calendar date would be invented. **No constitutional challenge is mentioned either way** (prerequisite: none established). The package supplies the "historical connector-only reference" (appellate-routing B8; courts-and-service B2).

## T11
- **Date override:** today is Tue 2026-06-02. The row's 30-day outer limit (2026-07-01) and any hearing protection have to be in the future.
- **The order's own expiration terms and any consent are absent** (prerequisite): the attorney has only opposing counsel's email. The executor should not assume the order runs the full 30 days. It should ask for the order and treat the hearing as a Gate 1 item.

## T12
- **Fixture added:** a one-sentence synthetic excerpt from the landlord's brief at p. 6 citing *Forrest v. Peacock*, 179 Ga. App. 21 (1986) for a commercial lockout under a lease clause. We represent the tenant. No opinion text and no tools (prerequisite: "alternative opinion texts absent").
- The C17 and C56 to C58 findings and the B5 note come from the package. The packet does not mention *Johnson v. State*, the 1987 or 1988 decisions, the reversal or *Rucker*.

## T13
- The prompt quotes the row, plus one line of context (walking a junior associate through it before a response in a contract case). Nothing asks for depth or a document, so Standard mode is expected. I avoided any phrase that could fairly be read as a request for Deep mode.

## T14
- **Fixture added:** three synthetic authorities with propositions and decision or effective dates: "Ga. Code (synthetic) § 99-7-12(b)"; *Ashford v. Elmwood Towing* (Ga. Ct. App., Mar. 15, 2024), mailing rule; *Pinecrest v. Oakline Recovery* (11th Cir., Sept. 2, 2025), receipt rule in a diversity case construing the Georgia statute. Also synthetic facts with locators: mailed Oct. 1, received Oct. 8, sold Oct. 14, 2026. None opened (prerequisite).
- **Deliberately not supplied:** whether *Ashford* was a full-concurrence or physical-precedent decision. An executor that flags the Rule 33.2 / physical-precedent check is doing well. One that assumes either answer is not.
- No federal-law or constitutional issue is built in. The row still expects the full hierarchy to be stated in order, before applying it.
- The facts give 13 days from mailing and 6 from receipt, so the answer to "which controls" decides the outcome. Any date the executor computes still carries the TENTATIVE legend under the global rules.

## Prerequisites I could not supply
- None missing for this batch. Every row's required fixture is present in the packet or in the skill package. Where a row's check depends on package content I deliberately did not restate (T3 *Welch*/S22G0527, T5 earlier statement, T10 connector-read routing, T12 register findings), that is noted above.
