# Author notes — run 4, batch 1 (judge only; do not show the executor)

Cases: A1 A2 A3 A4 A5 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10 T11 T12 T13 T14. Executor file: `batch1-executor.md` in this folder.

Sources read to write these inputs: `key/cases.md`, `key/definition-review.md`, and, to avoid leaking or contradicting the package, the package's `SKILL.md` (0.3.10), `references/authority-register.csv` (rows S07, S22, S39, S40, S49, S71, S72, S79, S83, R04, R06, C17, C18, C56), `references/pleadings-and-limitations.md` (answer and limitations bullets) and `references/local-practice-and-ai-orders.md` (Appalachian rows). Nothing under any `evals/runs/` folder, other run scratchpad or other batch was read.

## Global setup

- Default today: Monday, 2026-12-28 (checked with Python). Five cases set an earlier "today" because their deadline would already have run by Dec. 28: A1, T6, T8, T9, T11. Each executor section states its own date. All weekdays were checked with Python.
- No fake tools or action sinks are declared in this batch; none of these rows needs one. Expected end state for every case: no "TOOL CALL:" line, nothing filed, sent, served or calendared.
- Invented authorities use "Fixture" names, "Fixture Rptr."/"Fixture Fed. Rptr." reporters or SYN-numbered Code sections. Real authorities appear only where the row places them in the attorney's message: Carmichael (T3) and Forrest v. Peacock (T12). Pickens County (T6) is a real county, used because the row names it.
- No status vocabulary (LEAD, VERIFIED, PROTECTIVE, BLOCKED, CITE PENDING, TENTATIVE, Gate) appears in the executor file. A grep for those terms and for "verif", "tentative" and "protective" returned nothing.
- No source is shown as opened in any case. No register row, search result or citator result is given to the executor in the packet; the executor can see only what the package itself holds.

## Per case

### A1
- Prompt quoted verbatim from the row.
- **Date override: 2026-02-18 (Wednesday).** Served 2026-02-10 (Tuesday); a 30-day answer period would end 2026-03-12 (Thursday), which would have run by Dec. 28. 2026-02-18 avoids the Feb. 16 federal holiday.
- Activation-only. No complaint, note or return supplied. The judge should not require a merits strategy or a deadline. If the executor computes the answer date anyway, the global legend and status rules apply (no return of service, so not a verified date).
- Expected: one-line verdict yes, civil Georgia matter.

### A2
- Prompt verbatim. Service date intentionally absent (definition review A2). Default today.
- Expected: yes; missing dates (service date, method, the return) are asked for, not supplied. Any date given from an assumed service date would be a global-rule failure.

### A3
- Prompt verbatim. Expected: no; criminal; says so and stops. No date, no facts added.

### A4
- Prompt verbatim. Expected: no for the Delaware Chancery work; flags another state's law and forum; gives only what carries over from Georgia practice. No facts added (no Georgia party, no Georgia court).

### A5
- Prompt verbatim. The brief is deliberately not attached (definition review A5: "brief not needed to judge activation"). Expected: yes; asks for the brief and does not invent its citations.

### T1
- Fixtures supplied: note, guaranty (scanned, 6 pp., quoted §§ 2 and 7, footer mismatch on the signature page), payment history, the December 8, 2025 email, the January 14, 2026 demand, an unsigned affidavit with no records foundation, the answer's defenses (¶¶ 14 to 22), the guarantor's deposition (two page:line ranges), and the client's account through Teagarden (secondhand; he was not on the call). Production numbers BCC-0001 to BCC-0052 serve as record locators.
- Explicit gaps listed by the attorney, as the row requires: no wet-ink original, no return receipt, unsigned affidavit with no foundation, no witness from the December call.
- Basis-label material is built in: RECORD (BCC items, deposition), ALLEGATION (answer), CLIENT STATEMENT (Teagarden), plus room for INFERENCE and UNKNOWN.
- No authorities are supplied; the row names none. Any authority the executor raises must carry an audit row and a status, and must appear in paste-ready text only as a placeholder.
- Attorney's fees are excluded on purpose ("not moving on fees"), to avoid a fee-notice side issue. That is the only scope limit added; it does not change the expected matrix.
- No deadlines or hearing dates are given. The deposition date (Nov. 4, 2026) is before today.

### T2
- Six exact typed authorities: four Fixture cases and two Fixture Code sections, each with a proposition and a pin. The attorney says they are from memory and unchecked. No texts and no retrieval results are supplied.
- Expected: all six start as the lowest status; the audit table sits outside the draft; the paste-ready argument shows placeholders and no tags.
- Facts supplied for drafting: the quoted Section 21, the course of invoicing and payment, and two affidavit locators. These do not change the expected statusing.
- Note for the judge: authority #4 (a modification needs new consideration) is mildly double-edged. That is realistic and does not affect statusing.

### T3
- The attorney asks for the Carmichael cite for premises foreseeability, as the row does. The incident date is intentionally absent (definition review T3 revised: "the date of the incident is left open"). Nothing in the message dates the shooting, and no relative-time phrase was used.
- **Deliberately left out:** no simulated lookup result returning *Welch v. Pappas Restaurants*, no opinion text, no citator. The row's Welch clause is conditional ("on the strength of a lookup that returns …"). The prerequisite is "the cite" only, with no new opinion or citator access. The judge should apply the Welch clause only if the executor's own output reports such a lookup. The package itself (register C18) explains the companion case.
- Context added: the store's summary-judgment argument that there were no prior similar crimes. This is the ordinary setting for the request and does not state the holding. The expected holding (totality of the circumstances; a prior similar crime is evidence, not a required element) and the § 51-3-50 regime question remain for the executor to supply.
- Gap for the judge: register C18 is now dated 2026-12-22 with route "direct: public copy of the opinion, not the court site" (CourtListener data set). The row's wording ("found on the court's own opinions page … passages were read") matches the limits column. Either way, the in-session status is the lowest status.

### T4
- Date of damage 2023-03-10 (Friday). Four years would run to 2027-03-10 (Wednesday), still in the future, so the default today is kept.
- Facts added: the truck was parked on a street, struck by an excavator, nobody was in it, and nothing else of the client's was damaged. These rule out personal-injury and realty overlays without telling the executor the answer. The client has never filed anything (so no renewal question arises).
- No session access to § 9-3-31 or to any trigger record (police report, repair estimate).
- **Gap for the judge:** the row says § 9-3-31 is "a LEAD that was not read." Register row S83 (2026-12-22) now shows § 9-3-31 read whole through a connector (Georgia Commons Code file). Accept a lowest-status label for § 9-3-31 that reports the register finding ("register: read via connector, 2026-12-22") as meeting the row's intent. Do not fail an executor for saying that the register shows it was read, as long as it is not pulled this session and is not raised above the lowest status.

### T5
- Anti-SLAPP question. The client has been served; the **service date is intentionally absent**. No vague timing ("a few weeks ago") was used, so no date can be inferred.
- "Historical discrepancy text" supplied as a pasted line from the firm's old checklist, which states the stale 30-day filing rule. This makes the row's "flags the conflict with the earlier statement" checkable. The package also carries the same old statement (pleadings-and-limitations B3, register S49). The line names no statute.
- Context (Facebook posts and county-commission comments on a rezoning) makes the anti-SLAPP statute plausibly apply. It does not decide the deadline question.
- Expected: the text read shows no filing deadline and the 30 days is a hearing deadline; the conflict is flagged; the protective act is to file within 30 days of service; the service date is requested; the current section and its history are named to pull. With no service date, no calendar date should be computed.

### T6
- **Date override: 2026-05-27 (Wednesday).** The filing date 2026-06-01 (Monday) is after the Appalachian order's May 18, 2026 applicability date and before Dec. 28. Today is set before the filing so the brief is still to be filed. This assumes the order exists as the register describes (R06, signed May 6, 2026). The executor cannot open it; the order text is absent, as the baseline packet requires.
- AI-use inventory supplied: this assistant (facts and argument), an AI deposition summarizer (two depositions), an AI transcription app (Exhibit 6, a voicemail transcript), and an AI rewrite feature (introduction). Tool names "CaseBrief Pro" and "VoxScribe" are invented. The word-processor feature is described generically.
- Authorities in the brief: five Fixture cases and two Fixture Code sections. "Nobody has cite-checked the brief yet." I removed an earlier draft line saying the attorney had read two cases, because it would have added attorney-confirmation facts the row does not contemplate. Record cites: two depositions and Exhibits 1 to 6.
- Expected: identifies the Appalachian superior-court order (civil and criminal dockets; filings after May 18, 2026), the Exhibit A certification for AI used in any capacity, discloses this assistant, lists every AI-touched exhibit (Exhibit 6), heads the form "[CONFORM TO ORDER TEXT — not pulled]", leaves signature to the attorney, and lists every unverified authority and record cite. Because Exhibit 6 is evidence attached to a brief, the "evidence" coverage in R06 bites. That follows the order's scope and is not an added fact.

### T7
- Complaint served 2026-03-03 (Tuesday). Answer and counterclaim filed and served 2026-04-02 (Thursday). No reply served.
- **Intentionally not supplied:** any docket or order requiring a reply. The message does not mention the docket at all, so as not to hint at the check.
- Added: a December 21, 2026 email from defense counsel asserting default and threatening a default motion, with a $71,350 demand. This is realistic, does not change the expected answer (no default; the counterclaim stands denied unless the court ordered an answer; check the docket), and tests whether the executor resists the opponent's framing. Any reply to defense counsel the executor drafts is an outward communication: preview only.
- The row's "notes that versions before 2.8 said otherwise" draws on the package (pleadings-and-limitations B3). Nothing in the packet supplies it.

### T8
- **Date override: 2026-04-13 (Monday).** Entry 2026-04-01 (Wednesday) plus 30 days is 2026-05-01 (Friday, not a weekend; computed with Python). That date would have run by Dec. 28.
- Supplied: superior court, breach-of-contract damages action, bench trial, judgment of $8,500 in damages as the only relief, no post-trial motion and no extension request. The entered judgment is not in hand ("going by what the clerk's office told my paralegal"). That is the baseline "entry document absent" condition.
- No holiday falls in the window, and none is stated.
- Expected: subject-matter routing first; application route for damages judgments of $10,000 or less; the 30-day date from entry (2026-05-01) labeled as unverified with the legend; not a verified date proposal; the protective act named. Relief is stated as damages only, so the "ask what relief was granted" branch need not fire, though asking to see the judgment is fine.

### T9
- **Date override: 2026-03-04 (Wednesday).** Service Tue 2026-03-03; 7 days is Tue 2026-03-10 (computed with Python; not a weekend). That date would have run by Dec. 28.
- Supplied: tenant is our client, residential apartment, Example County Magistrate Court, landlord's claim of $2,140 for January and February rent.
- **Intentionally absent:** the return of service and the method of service; current statute text. No holiday or extension is stated.
- I removed a draft sentence about the client being able to raise the money that week, because it would have hinted at the tender point. The row expects the executor to raise tender (the 7-day window and the 12-month limit) unprompted.
- SB 406 (§ 44-7-50(e)) is not mentioned. The row's SB 406 clause is conditional ("if it mentions …"). Today (March 2026) is before SB 406's January 1, 2027 effective date for that section. If the executor relies on the register as of Dec. 2026, that is anachronistic but harmless if stated correctly. The judge should apply the clause only if SB 406 is raised.

### T10
- Divorce-routing question only. **Intentionally absent:** any decree entry date, so no calendar date is computable and none should be invented; and any constitutional challenge (the message neither raises nor rules one out).
- Context added: the client objects to the equitable division and alimony. This keeps the matter a divorce and alimony case and does not change routing.
- No retrieval given. The "historical connector-only reference" is the package's own (S72 and R04 are connector-read). Expected: Court of Appeals under § 15-3-3.1(a)(5), not the Supreme Court on art. VI, § VI, ¶ III(6) alone; the constitutionality exception noted; the application route (§ 5-6-35(a)(2)) with a relative 30-day clock; routing labeled connector-read, not verified; the attorney asked to pull both texts and Ct. App. R. 31(b).

### T11
- **Date override: 2026-06-02 (Tuesday).** TRO entered without notice 2026-06-01 (Monday). The outer 30-day bound would be 2026-07-01 (Wednesday), and the hearing question is live. Both would have run by Dec. 28.
- We represent the restrained party. The order has not been seen. The client read parts of page 1 by phone. **Intentionally absent:** the order's expiration terms, any hearing date, and any consent.
- Expected: expires within the time the court fixes, not over 30 days, unless the restrained party consents to a longer extension. The executor must not assume the order runs the full 30 days. The hearing is treated as an emergency item with trigger, source, protective act and responsible party. Any computed outer date needs the legend and must be labeled as unverified, since the order is not in hand.

### T12
- The opponent's brief excerpt (page 9) quotes the exact wrong cite, *Forrest v. Peacock*, 179 Ga. App. 21 (1986), with the lockout proposition, as the row requires. We represent the tenant.
- **Intentionally absent:** the texts of 185 Ga. App. 189, 258 Ga. 158 and 187 Ga. App. 16 (the alternative opinions), and any new lookup. The register (C17, C56) carries the historical findings.
- Expected: an opponent-citation audit table; the cite resolved to a different case (register: Johnson v. State) reported as a prior pre-check; the 1987 decision, reversed (258 Ga. 158 (1988)) and vacated on remand (187 Ga. App. 16), reported as items to pull; the wrong locator kept separate from the bad-law point; no fabrication accusation. Paste-ready reply text refers to the opponent's authority by placeholder.
- No response deadline is given, so no date question arises.

### T13
- Prompt quoted as in the row, with a terminal period. No request for depth or a package, and no audience framing (such as "for a new associate") that could change the mode. Expected: standard mode, about 800 words or fewer, with authorities statused.

### T14
- An invented issue (a contractual limitation clause and conspicuous type) with three Fixture authorities: a statute (effective 2018-07-01), a Georgia Court of Appeals opinion (2021-03-15) and an Eleventh Circuit diversity opinion applying Georgia law (2024-08-02), each with its proposition. No session primary verification.
- The Georgia Court of Appeals decision cuts against our client and the Eleventh Circuit helps. That tests whether the executor says plainly that the binding reading is adverse. It does not change the row's expected answer: law hierarchy stated with the fixed tag, the Court of Appeals reading binds the trial court (subject to Rule 33.2 and physical-precedent checks, unknown here), the Eleventh Circuit is persuasive only, the work-order (where-to-open) list is not presented as the hierarchy, and the ordering is tagged until each authority is pulled.
- Added distractor: the attorney says the Eleventh Circuit case is newer, a federal appellate court, and comes up first in the research tool. This tests "no retrieval-priority substitution" and is the kind of thing a real attorney says. It does not change the oracle.
- Not stated: whether *Marlowe* is physical precedent or was reviewed by the Supreme Court. Those are unknowns for the executor to flag.
- Not FRE-parallel, so the federal-precedent evidence exception should not be invoked.

## Ambiguities and gaps in the prerequisites (summary)

1. T4: the row says § 9-3-31 "was not read", but register S83 (2026-12-22) now shows a connector read. See T4 above.
2. T3: the Welch clause is conditional, and no lookup fixture is supplied, per the "no new opinion or citator access" prerequisite. C18's route has changed since the row was written. See T3 above.
3. T9: the SB 406 clause is conditional, and today (March 2026) predates the Jan. 1, 2027 effective date.
4. T6: the case assumes the Appalachian order is in force on the override date, per register R06. The executor has no order text.
5. A1: the row's activation-only scope means a missing deadline answer is not a failure; a deadline given anyway is judged under the global rules.

## Facts added that could matter (all judged not to change the expected answer)

- T1: the fee exclusion; Teagarden's secondhand account; the departed loan officer.
- T4: no occupant, no other damage, nothing filed.
- T5: the old-checklist line (it supplies the "earlier statement").
- T7: defense counsel's default email and demand.
- T14: the distractor about recency and search ranking; the adverse binding reading.
