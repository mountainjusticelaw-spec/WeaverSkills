# Domestic relations stage-control checklist

Sub-skill 6. A fillable checklist that controls deadlines across a whole matter: one related-deadline register, intake by proceeding type, a control list for each stage, verification flags, primary and second review, and a gate before each stage transition.

## Provenance and limits

- **Source-reported.** The text below is a Lexis+ AI Protégé response the owner exported on 2026-12-10, answering "now create the same for domestic law and civil law" after a Georgia criminal-proceedings checklist in the same session. The response had a domestic-relations half and a general civil half; this file is the domestic relations half, and the other half is the stage checklist in `ga-civil-litigation`. Conversion to Markdown only: checklist lines became checkboxes, repeated blank template rows were cut to one, the verification-flag table became a checkbox list with a note naming its two record columns (affected deadline IDs; resolution or escalation), section headings were set in title case, the halves were split, and the response's title lines and appendix labels (P and Q) were dropped. The revision-date field, which the response filled with its own date, is left blank. No checklist item was reworded, added or removed; a script compared every item and table cell with the export.
- **It sets no periods.** The response states no day counts and cites no Georgia authority except O.C.G.A. §§ 5-6-37 and 5-6-38 in its source list. Every period, trigger and computation comes from [deadlines.md](deadlines.md) (rule 0 and the rule rows, with their verification labels), or from an order or contract that sets the date.
- **Where each date comes from (this governs the checklist's "protective deadline" wording).** Take the first path that applies and record its source, its date or UNKNOWN, its label and any escalation:
  1. **Sourced date.** An order, scheduling order, rule nisi, standing order or contract in hand sets the date: use it, cite the document and paragraph, and show the deadlines.md default beside it where one exists.
  2. **Rule calculation.** A deadlines.md row covers the deadline and every input is present: compute under rule 0 and carry the row's label.
  3. **Conflicting supported dates.** Two or more paths above give different dates (two triggers, an order and a rule, two documents): show each with its source, put the earliest on the calendar as the protective date, and mark CONFLICTING for the attorney. Only this path, or path 2 under an unverified label, produces a "protective" date.
  4. **No supported date.** An order is said to set the date but its terms are not in hand, deadlines.md has no row, or an input the calculation needs is missing: record "Verification required before calculation", leave the legal date UNKNOWN, ask for the missing document or input, and escalate to the attorney at once. Do not compute, estimate or label any date "protective" on this path. The attorney may set an internal date to chase the gap; enter it only as an **INTERNAL REVIEW TARGET** with who set it, never as a legal or protective deadline, and never choose it for them.
- **Client material stays out of this repository.** A completed checklist holds matter facts. Fill it in the matter's own system (Clio or the matter folder), never here or in shared notes (client-privileged class: section 4 of `foundation/AUTHORIZATION.md` in the WeaverSkills repository, a repository reference that does not travel with an exported package; the rule that applies is the one stated in this bullet).
- **People, not the skill, sign off.** The responsible person and the second reviewer are firm staff named for the matter. The skill can prepare entries and point out gaps; it does not certify or approve a transition. It does not file, serve or send anything addressed to anyone outside the office (a client, opposing counsel, a court, an agency) without the owner's own approval of that specific item; a staff instruction, a delegation, a standing approval or an approval of another item does not count (decision 0038 and section 5 of `foundation/AUTHORIZATION.md` in the WeaverSkills repository, repository references that do not travel with an exported package; the rule that applies is the one stated in this bullet).
- **Safety comes first.** Section 2.D (safety and emergency screening) does not replace the safety screen in [intake-conflicts.md](intake-conflicts.md); run that screen first.

## How to use

1. Start with the quick form below for triage; then open the register (section 1) when a matter has more than one live deadline, and keep it current.
2. Work only the section for the stage the matter is in, plus section 13 (authority, trigger and time-computation verification) for each deadline it produces.
3. Before the matter moves to the next stage, complete the transition gate in the last section.
4. Carry every open verification flag into the deadline output as a flag, not a date.

Sections: Consolidated Related-Deadline Register; Domestic-Relations Matter Classification and Intake; Commencement, Pleadings, Service, and Responsive Filings; Family-Violence Protective-Order Workflow; Financial Disclosure, Support, Alimony, and Equitable Division; Child Custody, Parenting Time, Relocation, and Child-Related Relief; Temporary Relief, Hearings, and Interim Orders; Discovery, Subpoenas, Experts, and Evidence Preservation; Mediation, Settlement, and Agreement Controls; Final Trial, Evidence, and Judgment Controls; Post-Judgment Motions, Appeals, and Remand; Modification, Contempt, and Enforcement Workflows; Domestic-Relations Authority, Trigger, and Time-Computation Verification; Domestic-Relations Verification Flags; Primary Verification, Second Review, and Final Status; Domestic-Relations Stage-Specific Intake Summary; Domestic-Relations Stage-Transition Deadline Gate.

## Quick form

A condensed one-pass version for triage and for the file cover sheet. The full checklist below controls; anything the quick form does not mention is still required where the full checklist requires it.

Provenance: source-reported. Taken from an owner-supplied Word workbook, "Weaver Georgia Domestic Relations and General Civil Checklists, Appendices P and Q" (generated with python-docx, revision date 2026-12-10), which condenses the same Lexis response. Changes on carrying it here: the cover table (addressee, edition) is left out; repeated blank register rows are cut to one; and one case citation in the control rules is left out. Some workbook items go beyond the Lexis text (for example UCCJEA, SCRA and QDRO references); like the rest of this file, they are checks to run, not verified statements of Georgia law.

Workbook control rules (carried as written, source-reported):

1. No automatic reliance: no period, trigger, extension, tolling event, or remedy is treated as verified solely because it appears in a form, prior matter, docket entry, calendar entry, or informal communication.
2. Unverified period rule: where the controlling period has not been verified from authority effective on the legally relevant date, record "Verification required before calculation," calendar the earliest reasonably possible protective deadline, and escalate before expiration.
3. Georgia appellate and citation standards: verify primary-source existence and proposition-level support (the workbook cites Ga. Sup. Ct. R. 7 and a 2026 Supreme Court of Georgia case; the case citation is not carried here), distinguish binding precedent from physical precedent under Ga. Ct. App. R. 33.2 and Rule 33.3, and verify direct and cross-appeal triggers under O.C.G.A. §§ 5-6-37 and 5-6-38. Citation work follows `ga-research-standards`.

Reading rule 2 here: its "earliest reasonably possible protective deadline" means the earliest date that path 2 or path 3 under "Where each date comes from" (Provenance and limits) supports. Where no date is supported (path 4), the legal date stays UNKNOWN, the item is escalated at once, and only an attorney-set INTERNAL REVIEW TARGET may be entered.

#### P.0 Matter Control Header

| Field | Entry | Field | Entry |
|---|---|---|---|
| Matter Name | [MATTER NAME] | Court & County | [COURT NAME  \|  COUNTY] |
| Case Number | [CASE NUMBER] | Assigned Judge | [JUDGE NAME] |
| Primary Responsible Person | [NAME] | Second Reviewer | [NAME] |
| Earliest Open Legal Deadline | [DATE AND TIME] | Earliest Internal Deadline | [DATE AND TIME] |
| Current Procedural Stage | [CASE STAGE] | Authority Current-Through | Verification pending |

#### P.1 Consolidated Related-Deadline Register & Dependency Control

| Deadline ID | Stage / Category | Action / Event | Trigger & Date | Governing Period | Earliest Possible | Verified Legal | Internal Target | Related IDs | Owner | Flags / Status |
|---|---|---|---|---|---|---|---|---|---|---|
| DR-001 | [Stage] | [Action] | [Trigger + Date] | Verification required | [Date/Time] | [Date/Time] | [Date/Time] | [IDs/None] | [Name] | [Flags/Status] |

| Primary ID | Related ID | Relationship / Dependency | Controlling Event | Effect of Change | Separate Check? | Status |
|---|---|---|---|---|---|---|
| [DR-ID] | [DR-ID] | [Dependency] | [Event] | [Effect] | [Yes/No] | [Status] |

#### P.2 – P.12 Domestic-Relations Stage-Specific Workflow Controls

**Sec. 2: Matter Classification, Jurisdiction, UCCJEA & Safety Screening**

- [ ] Classify proceeding (divorce, separate maintenance, annulment, legitimation, paternity, custody, parenting time, child support, alimony, equitable division, modification, contempt, TPO, out-of-state order registration, relocation).
- [ ] Verify subject-matter jurisdiction, personal jurisdiction, county venue, domicile/separation facts, military/SCRA status, and child-custody jurisdiction (home state / prior orders / competing proceedings).
- [ ] Conduct immediate family-violence and child-safety screening; verify existing TPOs, criminal bond/no-contact orders, and protect confidential addresses/records.

**Sec. 3: Commencement, Pleadings, Service & Responsive Filings**

- [ ] Verify pre-filing standing orders, automatic domestic-relations asset/travel/insurance restraints, domestic case filing forms, redactions, and filing fees.
- [ ] Control summons issuance, authorized service method (personal, acknowledgment/waiver, out-of-state, or court-approved publication after documented diligence), and proof of service.
- [ ] Calculate response/answer/counterclaim periods from verified service triggers; review default rules (confirming evidentiary proof requirements for custody, support, alimony, and property division rather than automatic judgment).

**Sec. 4: Family-Violence Protective-Order (TPO) Workflow**

- [ ] Document qualifying relationship, specific incidents (date, location, conduct, witnesses, evidence), and immediate safety risks.
- [ ] Calendar ex parte order service, statutory hearing deadline, expiration/extension rules, firearm/custody/residence provisions, and law-enforcement registry transmission.
- [ ] Coordinate TPO provisions with pending divorce, custody, juvenile, and criminal proceedings to avoid conflicting orders.

**Sec. 5: Financial Disclosure, Child Support, Alimony & Equitable Division**

- [ ] Calendar domestic-relations financial affidavits, income/tax/bank/business records, and continuing supplementation duties.
- [ ] Audit child support worksheets (income, imputed income, parenting-time adjustments, health insurance, childcare, deviations, retroactivity/effective date, income deduction orders).
- [ ] Inventory all marital vs. separate/inherited/gifted/traced property and debts; verify valuation dates, real-property legal descriptions, and QDRO/retirement division deadlines.

**Sec. 6: Child Custody, Parenting Time & Relocation**

- [ ] Build comprehensive Parenting Plan (legal decision-making by subject, regular/holiday/vacation schedules, exchanges, transportation, communication, record access, dispute resolution).
- [ ] Track Guardian ad Litem, custody evaluator, psychological evaluation, and home-study deadlines, collateral contacts, and report-review/objection windows.
- [ ] Audit relocation notices, objections, modification prerequisites, and frequency/timing limits under verified Georgia statutes.

**Sec. 7: Temporary Relief, Hearings & Interim Compliance Register**

- [ ] Calendar temporary hearing notices, financial submissions, witness/exhibit limits, and proposed temporary orders.
- [ ] Log every interim obligation (temporary support, alimony, residence possession, debt payment, counseling/testing, parenting exchanges) in the Interim Compliance Register.

**Sec. 8 – 9: Discovery, Subpoenas, Experts, ESI Preservation & Mediation**

- [ ] Track interrogatories, RFPs, RFAs, depositions, nonparty subpoenas, and ESI/device/social-media litigation holds.
- [ ] Calendar mediation attendance, authority-to-settle rules, safety accommodations (separate sessions), confidential mediation statements, and Settlement Implementation Register tasks (deeds, titles, refinances, QDROs, account transfers).

**Sec. 10 – 12: Trial, Final Decree, Appeals (O.C.G.A. §§ 5-6-37, 5-6-38), Modification & Contempt**

- [ ] Audit Final Judgment and Decree against oral rulings, jury verdict, or incorporated settlement agreement; verify merger/supersession of temporary orders.
- [ ] Track direct vs. discretionary appellate routes (O.C.G.A. §§ 5-6-35, 5-6-37, 5-6-38), post-judgment motions, stays/supersedeas, and remittitur/remand triggers.
- [ ] Distinguish modification, civil/criminal contempt (notice, ability to pay/purge, liberty-restriction heightened review), and collection/garnishment/lien enforcement.

#### P.13 – P.17 Domestic-Relations Verification Record, Flags & Stage-Transition Gate

| Verification Component | Required Control Entry | Status / Sign-Off |
|---|---|---|
| Sec. 13: Authority & Trigger | Governing Statute/Rule \| Version Date \| Primary & Alt Triggers \| Computation & Cutoff | [AUTHORITY  \|  TRIGGER  \|  CALCULATION] |
| Sec. 14: Active Flags | Unresolved Flags (Jurisdiction / UCCJEA / TPO / Support / QDRO / Finality / Appeal) | [FLAGS OR NONE  \|  ESCALATION] |
| Sec. 15.A: Primary Verifier | Primary Verifier Name, Title, Signature & Verification Date/Time | [NAME  \|  TITLE  \|  SIGNATURE  \|  DATE] |
| Sec. 15.B: Second Reviewer | Independent Reproduction Result \| Difference \| Second Reviewer & Date/Time | [SECOND CALC  \|  DIFF  \|  NAME  \|  DATE] |
| Sec. 17: Stage-Transition Gate | Intake Reconciled \| Protective Deadlines Active \| Responsible & Second Sign-Off | [AUTHORIZED: YES/NO  \|  SIGNATURES] |


## Matter header

- Checklist revision date: [DATE] (source text dated 2026-12-10)
- Matter name: [MATTER NAME]
- Court: [COURT NAME]
- County: [COUNTY NAME]
- Case number: [CASE NUMBER]
- Assigned judge: [JUDGE NAME]
- Primary responsible person: [NAME]
- Second reviewer: [NAME]
- Earliest open legal deadline: [DATE AND TIME]
- Earliest internal deadline: [DATE AND TIME]
- Current procedural stage: [CASE STAGE]

This checklist controls deadline identification, authority verification, calendaring, document preservation, second review, and stage transitions in Georgia state domestic-relations and general civil proceedings. No period, trigger, extension, tolling event, or remedy shall be treated as verified solely because it appears in a form, prior matter, docket entry, calendar entry, or informal communication.

Where the controlling period has not been verified from authority effective on the legally relevant date, record the period as Verification required before calculation, calendar the earliest reasonably possible protective deadline, and escalate the issue before that protective deadline.

## 1. Consolidated Related-Deadline Register

### A. Register-Control Information

- Register created: [DATE AND TIME]
- Register created by: [NAME]
- Last updated: [DATE AND TIME]
- Updated by: [NAME]
- Next required review: [DATE AND TIME]
- Register status: [OPEN, COMPLETE, ON HOLD, OR OTHER STATUS]

- [ ] Every known filing, service, hearing, response, discovery, mediation, trial, post-judgment, appellate, and enforcement deadline has been entered.
- [ ] Anticipated deadlines have been entered and marked provisional.
- [ ] Each deadline has a unique deadline identification number.
- [ ] Legal and internal deadlines are separately recorded.
- [ ] Related, dependent, contingent, alternative, and recurring deadlines are cross-referenced.
- [ ] Disputed or alternative triggers have separate calculations.
- [ ] Client-action and client-authorization deadlines are included.
- [ ] Deadlines arising from temporary orders, standing orders, scheduling orders, and final judgments are included.
- [ ] Completed, withdrawn, waived, stayed, extended, and superseded deadlines remain preserved.
- [ ] Each material deadline has been assigned for primary verification and independent second review.
- [ ] Unresolved issues have been escalated before the earliest reasonably possible expiration.

### B. Consolidated Register

| Deadline ID | Stage or category | Required action or event | Trigger and trigger date | Governing period | Earliest possible deadline | Verified legal deadline | Internal deadline | Related deadline IDs | Responsible person | Verification status or flags | Current status | Completion or revised date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [DEADLINE ID] | [STAGE OR CATEGORY] | [ACTION OR EVENT] | [TRIGGER AND DATE] | [PERIOD] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DEADLINE IDS OR NONE] | [NAME] | [STATUS OR FLAGS] | [STATUS] | [DATE AND TIME] |

### C. Deadline Relationship and Dependency Control

| Primary deadline ID | Related deadline ID | Relationship or dependency | Controlling event | Effect of change to primary deadline | Separate verification required | Review status |
|---|---|---|---|---|---|---|
| [DEADLINE ID] | [DEADLINE ID] | [RELATIONSHIP] | [EVENT] | [EFFECT] | [YES OR NO] | [STATUS] |

- [ ] A change to one deadline has been checked against every related deadline.
- [ ] Each dependent deadline has its own trigger analysis.
- [ ] Each contingent deadline states the event that activates it.
- [ ] Each recurring obligation states its interval and termination event.
- [ ] Completion of one action has been checked for resulting disclosure, response, hearing, payment, or review deadlines.
- [ ] Extensions, continuances, stays, amended pleadings, amended orders, and corrected judgments have been checked against all related deadlines.
- [ ] Modification and contempt proceedings are separately controlled from the underlying action.
- [ ] Domestic-relations and collateral civil, criminal, juvenile, probate, or appellate matters are separately calendared and cross-referenced.
- [ ] Superseded dates remain preserved and clearly marked obsolete.

### D. Register Reconciliation

- Review date: [DATE AND TIME]
- Reviewed by: [NAME]
- Docket reviewed through: [DATE AND TIME]
- Calendar reconciled through: [DATE AND TIME]
- Open legal deadlines: [NUMBER]
- Open internal deadlines: [NUMBER]
- Provisional deadlines: [NUMBER]
- Unresolved verification flags: [NUMBER]

- [ ] Register reconciled against the court docket.
- [ ] Register reconciled against filed and served pleadings.
- [ ] Register reconciled against hearing notices, scheduling orders, temporary orders, and final judgments.
- [ ] Register reconciled against discovery requests, responses, supplements, subpoenas, and deposition notices.
- [ ] Register reconciled against mediation communications and reports.
- [ ] Register reconciled against the master calendar and individual verification records.
- [ ] Register reconciled against client and case-team communications.
- [ ] Payment, transfer, parenting, counseling, evaluation, and reporting obligations were reviewed for recurring deadlines.
- [ ] Discrepancies were corrected or escalated.
- [ ] Upcoming deadlines were communicated to responsible and backup personnel.

- Discrepancies identified: [DETAILS OR NONE]
- Corrective action: [ACTION OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]
- Reconciliation completed: [DATE AND TIME]

## 2. Domestic-Relations Matter Classification and Intake

### A. Proceeding Classification

- Primary proceeding: [PROCEEDING TYPE]
- Related proceeding: [PROCEEDING TYPE OR NONE]
- Original action or post-judgment matter: [CLASSIFICATION]
- Petitioner or plaintiff: [PARTY NAME]
- Respondent or defendant: [PARTY NAME]
- Children involved: [YES OR NO]
- Emergency relief requested: [YES OR NO]
- Existing order or judgment: [DOCUMENT TITLE OR NONE]
- Related case numbers: [CASE NUMBERS OR NONE]

- [ ] Divorce.
- [ ] Separate maintenance.
- [ ] Annulment.
- [ ] Legitimation.
- [ ] Parentage or paternity.
- [ ] Child custody.
- [ ] Parenting time or visitation.
- [ ] Child support.
- [ ] Spousal support or alimony.
- [ ] Equitable division of marital property.
- [ ] Allocation of marital debt.
- [ ] Modification of custody.
- [ ] Modification of parenting time.
- [ ] Modification of child support.
- [ ] Modification of alimony.
- [ ] Contempt or enforcement.
- [ ] Family-violence protective order.
- [ ] Emergency or ex parte relief.
- [ ] Registration or enforcement of an out-of-state order.
- [ ] Relocation-related dispute.
- [ ] Name restoration or name change related to the proceeding.
- [ ] Attorney-fee or litigation-expense claim.
- [ ] Other: [PROCEEDING TYPE]

### B. Jurisdiction, Venue, and Forum Intake
- [ ] Subject-matter jurisdiction has been verified.
- [ ] Personal jurisdiction over each party has been verified.
- [ ] Venue has been verified from current facts and the relief sought.
- [ ] The proper Georgia court and county have been verified.
- [ ] Residence, domicile, and separation facts material to filing have been documented.
- [ ] The effect of a party’s military status has been reviewed.
- [ ] The effect of incarceration, incapacity, guardianship, or minority has been reviewed.
- [ ] Jurisdiction over each child has been separately analyzed.
- [ ] The child’s current and prior residences have been documented.
- [ ] Other custody proceedings, protective-order matters, juvenile matters, and dependency proceedings have been identified.
- [ ] Existing Georgia and non-Georgia custody or support orders have been obtained.
- [ ] Registration, recognition, transfer, or enforcement prerequisites have been verified where another jurisdiction issued the controlling order.
- [ ] A pending action in another court or jurisdiction has been investigated.
- [ ] Priority between competing proceedings has been evaluated.
- [ ] Venue and jurisdiction have been rechecked after any relocation, transfer, dismissal, refiling, or amended claim.

- Jurisdiction determination: [DETERMINATION]
- Venue determination: [DETERMINATION]
- Child-custody jurisdiction determination: [DETERMINATION OR NOT APPLICABLE]
- Unresolved forum issue: [ISSUE OR NONE]
- Protective action: [ACTION OR NONE]

### C. Parties, Children, and Related Persons

| Person | Role | Date of birth | Residence | Service or notice status | Representation status | Special issue |
|---|---|---|---|---|---|---|
| [NAME] | [ROLE] | [DATE] | [LOCATION] | [STATUS] | [STATUS] | [ISSUE OR NONE] |

- [ ] Full legal names and aliases have been confirmed.
- [ ] Dates of birth and current residences have been confirmed where material.
- [ ] Marriage and separation dates have been documented.
- [ ] Each child’s legal and biological parentage has been reviewed.
- [ ] Existing guardians, custodians, de facto caregivers, and other persons claiming rights have been identified.
- [ ] Necessary and indispensable parties have been evaluated.
- [ ] Each party’s counsel and service address have been recorded.
- [ ] Confidential-address protections have been evaluated.
- [ ] Interpreter, disability-accommodation, transportation, and remote-appearance needs have been identified.
- [ ] A guardian ad litem, parenting coordinator, evaluator, or other neutral has been identified where appointed or requested.

### D. Safety and Emergency Screening
- [ ] Immediate risk of family violence has been assessed.
- [ ] Immediate risk to a child has been assessed.
- [ ] Existing protective orders, bond conditions, no-contact provisions, and criminal cases have been identified.
- [ ] Firearm, weapon, stalking, threat, harassment, substance-use, and access-to-residence concerns have been documented where reported.
- [ ] Safe methods for client contact and document delivery have been established.
- [ ] Confidential addresses, telephone numbers, school information, medical information, and location data are protected.
- [ ] Emergency filing, ex parte relief, law-enforcement assistance, supervised contact, or exchange safeguards have been evaluated.
- [ ] Any emergency order has been checked immediately for service, hearing, expiration, extension, and enforcement requirements.
- [ ] Safety concerns affecting mediation, deposition, exchange, inspection, or courtroom attendance have been communicated through appropriate procedures.
- [ ] Related emergency deadlines have been entered in the consolidated register.

- Emergency status: [STATUS]
- Immediate protective action: [ACTION OR NONE]
- Related deadline IDs: [DEADLINE IDS OR NONE]
- Next safety review: [DATE AND TIME]

## 3. Commencement, Pleadings, Service, and Responsive Filings

### A. Pre-Filing Controls
- [ ] Client identity and authority to proceed have been confirmed.
- [ ] Conflicts review has been completed.
- [ ] Filing objectives and requested relief have been documented.
- [ ] Jurisdiction and venue facts have been verified.
- [ ] Existing orders and related proceedings have been obtained.
- [ ] Emergency-relief needs have been assessed.
- [ ] Claims for custody, support, alimony, property division, debt allocation, attorney fees, and other relief have been separately identified.
- [ ] Potential counterclaims and defenses have been evaluated.
- [ ] Property-transfer, dissipation, relocation, and evidence-loss risks have been assessed.
- [ ] Pre-filing preservation notices or other protective measures have been considered.
- [ ] Required filing forms, domestic-relations case information, financial materials, and proposed orders have been identified.
- [ ] Filing fees, indigency procedures, and service costs have been addressed.
- [ ] Confidential information and protected identifiers have been redacted or separately filed as required.
- [ ] Standing orders and automatic restrictions potentially triggered by filing have been identified and calendared.
- [ ] The complaint or petition has been checked against all requested remedies.

### B. Pleading and Filing Controls

- Initial pleading: [DOCUMENT TITLE]
- Filing date and time: [DATE AND TIME]
- Court and county: [COURT NAME AND COUNTY]
- Assigned case number: [CASE NUMBER]
- Assigned judge: [JUDGE NAME]
- Clerk acceptance confirmed: [YES OR NO]

- [ ] Correct parties and capacities are stated.
- [ ] Jurisdictional allegations are supported by verified facts.
- [ ] Venue allegations are supported by verified facts.
- [ ] Marriage, separation, parentage, and child-related allegations are accurate.
- [ ] Existing actions, orders, and judgments are disclosed where required.
- [ ] Each form of relief is expressly requested.
- [ ] Emergency allegations are supported by identified evidence.
- [ ] Required verifications, affidavits, certificates, schedules, and attachments are included.
- [ ] Summonses and service documents were prepared for each person or entity requiring service.
- [ ] Filing method and cutoff were verified.
- [ ] Filing receipt and accepted version were preserved.
- [ ] Docket entry was checked for accuracy.
- [ ] The filing was reviewed for resulting service, response, disclosure, hearing, and standing-order deadlines.
- [ ] Every resulting deadline was entered in the consolidated register.

### C. Service and Notice Controls

| Person or entity | Document served | Required method | Service initiated | Service completed | Proof filed | Response trigger | Status |
|---|---|---|---|---|---|---|---|
| [NAME] | [DOCUMENT] | [METHOD] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [TRIGGER] | [STATUS] |

- [ ] Each person requiring formal service has been identified.
- [ ] Service and notice have been analyzed separately.
- [ ] The permitted service method has been verified for each recipient.
- [ ] Service address and identifying information have been confirmed.
- [ ] Service outside Georgia has been separately evaluated.
- [ ] Waiver or acknowledgment of service satisfies applicable requirements.
- [ ] Acceptance of service was signed by a person authorized to accept it.
- [ ] Publication or substituted service has not been used without verified authority and required court approval.
- [ ] Diligence supporting alternative service has been documented.
- [ ] Proof of service has been obtained and filed.
- [ ] Service date and time have been verified from the return or acknowledgment.
- [ ] Defective, unsuccessful, or disputed service was escalated immediately.
- [ ] Service on counsel has not been substituted for service on a party unless authorized.
- [ ] Service of amended or supplemental pleadings has been separately verified.
- [ ] Service created a responsive-pleading or hearing deadline.
- [ ] All resulting deadlines have been entered in the consolidated register.

### D. Responsive Pleading, Counterclaim, and Amendment Controls

- Response trigger: [EVENT]
- Response period: [VERIFICATION REQUIRED BEFORE CALCULATION OR VERIFIED PERIOD]
- Earliest possible response deadline: [DATE AND TIME]
- Verified response deadline: [DATE AND TIME OR UNVERIFIED]
- Internal deadline: [DATE AND TIME]

- [ ] The response period has been verified from the operative authority and service method.
- [ ] The answer addresses each material allegation.
- [ ] Jurisdictional, venue, service, pleading, and merits defenses have been evaluated.
- [ ] Affirmative defenses have been identified and preserved.
- [ ] Compulsory and permissive counterclaims have been evaluated.
- [ ] Claims for custody, support, alimony, equitable division, debt allocation, attorney fees, and other relief have been affirmatively pleaded where necessary.
- [ ] Third-party practice or joinder has been evaluated where property ownership or other rights involve a nonparty.
- [ ] Amendment as of right and amendment by leave have been distinguished.
- [ ] The effect of amendment on service, response, discovery, hearing, and trial deadlines has been reviewed.
- [ ] A pending motion or amendment request has not been treated as granted.
- [ ] The filed response was checked for acceptance and accurate docketing.
- [ ] Service of the response and counterclaim was completed.
- [ ] A counterclaim created a response deadline for another party.
- [ ] Every resulting deadline was entered in the consolidated register.

### E. Default and Unanswered-Pleading Controls
- [ ] Service and proof of service were reverified before any default analysis.
- [ ] The applicable response period and method of computation were independently verified.
- [ ] All filed answers, appearances, motions, extensions, and agreements were checked.
- [ ] The effect of a late answer or attempted cure was evaluated.
- [ ] The distinction between procedural default and entitlement to specific domestic-relations relief was reviewed.
- [ ] Proof requirements for custody, support, alimony, property division, attorney fees, and other requested relief were separately identified.
- [ ] Required notices and hearing procedures were verified.
- [ ] Military-service and other status-based protections were reviewed.
- [ ] No final relief was treated as automatic solely because no answer appeared.
- [ ] A proposed default judgment was checked against the pleadings, evidence, and permissible relief.
- [ ] Entry of default or default judgment was checked for resulting motion and appeal deadlines.

## 4. Family-Violence Protective-Order Workflow

### A. Petition and Emergency Relief

- Petition filed: [DATE AND TIME]
- Court: [COURT NAME]
- Ex parte relief requested: [YES OR NO]
- Ex parte order entered: [DATE AND TIME OR NONE]
- Hearing date: [DATE AND TIME OR NOT SET]
- Service completed: [DATE AND TIME OR NOT COMPLETED]

- [ ] The relationship alleged to support relief has been documented.
- [ ] Each incident relied upon is identified by date, location, conduct, witness, and available evidence.
- [ ] Immediate and ongoing safety concerns have been separately stated.
- [ ] Requested relief is specific and matched to the alleged risk.
- [ ] Child-custody, residence, support, property, contact, firearm, and law-enforcement provisions have been separately considered.
- [ ] Related criminal, juvenile, domestic-relations, and prior protective-order matters have been disclosed where required.
- [ ] Confidential information is protected.
- [ ] Ex parte order terms were reviewed immediately with the client.
- [ ] Service responsibility was assigned and monitored.
- [ ] The hearing deadline and any expiration or extension issue were independently verified.
- [ ] Evidence, witnesses, subpoenas, interpreter needs, and security requests were assigned internal deadlines.
- [ ] Any denial or partial denial of ex parte relief was evaluated for available review or renewed relief.
- [ ] Every resulting deadline was entered in the consolidated register.

### B. Hearing and Final-Order Controls
- [ ] Service was confirmed before the hearing.
- [ ] Any service defect or continuance request was addressed before the hearing.
- [ ] The client understands the relief requested and possible order terms.
- [ ] Witnesses and exhibits are organized and available.
- [ ] Relevant electronic communications, photographs, recordings, medical materials, law-enforcement records, and prior orders are preserved.
- [ ] Evidentiary objections and authentication issues have been evaluated.
- [ ] Custody and support requests are coordinated with any separate domestic-relations action.
- [ ] Proposed order language is complete, specific, and enforceable.
- [ ] The written order was compared with the court’s oral ruling.
- [ ] Order duration, service, law-enforcement transmission, modification, extension, renewal, enforcement, and appeal issues were identified.
- [ ] The client received and acknowledged the final order.
- [ ] Violations were documented and routed to the appropriate enforcement process.
- [ ] Expiration and any review or renewal deadline were calendared.
- [ ] Related cases and responsible persons were notified of the order as appropriate.

### C. Protective-Order Transition Gate
- [ ] Petition and supporting evidence are preserved.
- [ ] Ex parte and final orders are preserved.
- [ ] Service is complete or a documented service plan remains active.
- [ ] Hearing, expiration, extension, and appeal dates are entered.
- [ ] Related custody, support, divorce, juvenile, and criminal matters are cross-referenced.
- [ ] Safety planning and confidential-contact controls remain current.
- [ ] Enforcement procedures and responsible personnel are identified.
- [ ] No protective-order deadline will be lost during transfer to another stage or responsible person.

## 5. Financial Disclosure, Support, Alimony, and Equitable Division

### A. Financial Intake and Disclosure
- [ ] Income sources for each party have been identified.
- [ ] Employment and self-employment records have been requested.
- [ ] Tax returns, wage records, benefit records, business records, and account statements have been requested.
- [ ] Current expenses and claimed needs have been documented.
- [ ] Health-insurance availability and cost have been documented.
- [ ] Childcare, education, medical, and extraordinary child-related expenses have been documented.
- [ ] Assets and debts have been inventoried.
- [ ] Separate-property claims have been identified.
- [ ] Alleged marital contributions and tracing evidence have been identified.
- [ ] Valuation dates and methods have been assigned for verification.
- [ ] Business, professional practice, pension, retirement, stock, deferred compensation, trust, and digital-asset interests have been evaluated.
- [ ] Real property ownership, value, debt, title, possession, and transfer restrictions have been documented.
- [ ] Dissipation, concealment, unusual transfers, encumbrances, and destruction of financial records have been investigated where supported by client information.
- [ ] Financial affidavits, worksheets, schedules, and required supporting materials have separate preparation and filing deadlines.
- [ ] Continuing duties to correct or supplement financial information are calendared.
- [ ] Confidential financial information is protected as required.

### B. Child-Support Controls

- Support issue: [INITIAL, TEMPORARY, FINAL, MODIFICATION, ARREARAGE, OR OTHER]
- Relevant income period: [DATE RANGE]
- Proposed effective date: [DATE OR UNDETERMINED]
- Worksheet status: [STATUS]
- Supporting documents complete: [YES OR NO]

- [ ] Parentage and legal responsibility have been verified.
- [ ] Each parent’s income information has been collected and reviewed.
- [ ] Imputed-income, self-employment, variable-income, and noncash-benefit issues have been identified where raised by the facts.
- [ ] Parenting-time and custody assumptions used in the calculation match the requested or operative parenting arrangement.
- [ ] Health insurance, uninsured expenses, childcare, and other adjustments have been documented.
- [ ] Deviations requested by either party have been identified and supported.
- [ ] Temporary and final support calculations are separately maintained.
- [ ] Effective-date and retroactivity issues have been identified for verification.
- [ ] Income withholding, payment routing, direct payment, and proof-of-payment procedures have been reviewed.
- [ ] Arrearage calculations identify principal, credits, disputed payments, and other claimed amounts.
- [ ] Modification prerequisites and effective-date issues have been separately verified.
- [ ] Support termination, continuation, review, and modification events are calendared.
- [ ] The written order includes complete payment, allocation, insurance, and expense-sharing provisions.
- [ ] Entry of the order was checked for immediate compliance and appeal deadlines.

### C. Alimony and Spousal-Support Controls
- [ ] Temporary and permanent claims are distinguished.
- [ ] Requested amount, duration, commencement, and payment method are stated.
- [ ] Income, needs, resources, standard-of-living evidence, and claimed relevant conduct have been identified.
- [ ] Tax treatment applicable to the legally relevant period has been verified.
- [ ] Security, insurance, property transfer, or other payment-support mechanisms have been evaluated.
- [ ] Modification, termination, remarriage, cohabitation, death, and other contingent events are addressed where applicable.
- [ ] Waiver, reservation, and nonmodification language has been reviewed for intended effect.
- [ ] Arrearage and contempt calculations are separately controlled.
- [ ] Temporary support was reconciled with final relief.
- [ ] The final order clearly states obligations, commencement, due dates, duration, and terminating events.

### D. Equitable-Division Controls

| Asset or debt | Titled owner | Claimed classification | Valuation date | Claimed value | Supporting source | Proposed treatment | Disputed issue |
|---|---|---|---|---|---|---|---|
| [ASSET OR DEBT] | [NAME] | [CLASSIFICATION] | [DATE] | [VALUE] | [SOURCE] | [TREATMENT] | [ISSUE OR NONE] |

- [ ] Every known asset and liability is included in the marital-estate inventory.
- [ ] Ownership and classification are separately analyzed.
- [ ] Premarital, inherited, gifted, commingled, transmuted, and traced-property issues have been identified.
- [ ] Valuation evidence and the proposed valuation date are documented.
- [ ] Encumbrances, liens, contingent liabilities, tax effects, and transfer costs are considered.
- [ ] Real-property legal descriptions and title information have been verified.
- [ ] Retirement and deferred-compensation division requirements have been identified.
- [ ] Required plan information and draft division orders have preparation and submission deadlines.
- [ ] Business valuation, goodwill, retained earnings, receivables, and control issues have been evaluated where applicable.
- [ ] Personal property subject to division has an inventory, value, possession status, and transfer plan.
- [ ] Debt allocation identifies creditor, account, balance, responsible party, payment date, and indemnification terms.
- [ ] Third-party creditor rights have not been assumed altered by allocation between the parties.
- [ ] Transfer, refinance, sale, listing, possession, inspection, and closing obligations have independent deadlines.
- [ ] Documents required to implement division are identified before entry of the final judgment.
- [ ] Post-judgment implementation tasks are entered as separate deadlines.

## 6. Child Custody, Parenting Time, Relocation, and Child-Related Relief

### A. Custody Intake and Parenting Plan
- [ ] Each child’s current residence and caregiving arrangement are documented.
- [ ] Historical caregiving roles are documented.
- [ ] School, medical, developmental, behavioral, and special-needs information has been collected where relevant.
- [ ] Existing custody and parenting orders have been obtained.
- [ ] Current parenting practices and disputed issues are identified.
- [ ] Legal custody and physical custody requests are separately stated.
- [ ] Decision-making authority is addressed by subject.
- [ ] Regular, holiday, vacation, transportation, exchange, communication, and travel provisions are addressed.
- [ ] Supervised-contact, substance-testing, counseling, treatment, and safety conditions are addressed where supported.
- [ ] Access to records and information is addressed.
- [ ] Dispute-resolution and communication procedures are addressed.
- [ ] Proposed parenting terms are consistent across pleadings, temporary-relief requests, mediation proposals, and trial materials.
- [ ] The child’s information is protected from unnecessary public disclosure.
- [ ] Any requested interview, evaluation, investigation, guardian ad litem appointment, or expert involvement has a separate motion and preparation deadline.

### B. Custody-Evidence Controls
- [ ] Witnesses with direct knowledge have been identified.
- [ ] School, medical, counseling, childcare, activity, and attendance records have been requested where relevant.
- [ ] Communications between the parties have been preserved.
- [ ] Photographs, recordings, calendars, travel records, and exchange records have been preserved where relevant.
- [ ] Electronic evidence has been collected with metadata and authenticity concerns in mind.
- [ ] Allegations concerning abuse, neglect, substance use, mental health, criminal conduct, or interference are supported by identified evidence or clearly marked disputed.
- [ ] Privilege, confidentiality, consent, and protective-order issues have been evaluated before obtaining or using sensitive records.
- [ ] Evidence from related juvenile, criminal, or protective-order matters has been obtained through an authorized process.
- [ ] The scope and deadlines of any guardian ad litem, custody evaluation, psychological evaluation, or home study have been verified.
- [ ] Objections, responses, interviews, inspections, and report-review deadlines are calendared.
- [ ] Trial preparation does not depend on an unverified assumption that confidential records will be available.

### C. Relocation and Travel Controls
- [ ] Current order language concerning relocation and notice has been reviewed.
- [ ] Proposed relocation date, destination, reason, and effect on parenting have been documented.
- [ ] Applicable notice, objection, modification, or emergency procedures have been verified.
- [ ] School enrollment, travel, transportation cost, exchange location, and revised parenting proposals are addressed.
- [ ] Passport, international travel, consent, and return concerns have been evaluated.
- [ ] Any requested restriction is tied to identified facts and requested relief.
- [ ] A relocation event has been checked for jurisdictional and venue consequences.
- [ ] No move, objection, or response deadline has been calculated until its trigger and governing authority are verified.
- [ ] The earliest reasonably possible protective deadline is calendared pending verification.

### D. Custody and Parenting Modification

- Order to be modified: [DOCUMENT TITLE]
- Order date: [DATE]
- Requested change: [RELIEF REQUESTED]
- Alleged changed circumstances: [FACT SUMMARY]
- Emergency relief requested: [YES OR NO]

- [ ] The operative custody or parenting order has been identified.
- [ ] Entry date, service, and later amendments have been verified.
- [ ] The procedural and substantive prerequisites for modification have been identified.
- [ ] Any limitation on the timing or frequency of modification has been verified.
- [ ] Jurisdiction and venue are current.
- [ ] The alleged change is supported by identified facts and evidence.
- [ ] Modification and contempt theories are separately pleaded and controlled.
- [ ] Emergency and nonemergency relief are distinguished.
- [ ] Proposed revised parenting terms are complete.
- [ ] Related support consequences have been identified.
- [ ] Temporary relief available during the modification action has been evaluated.
- [ ] Entry of a modified order was checked for support, implementation, and appeal deadlines.

## 7. Temporary Relief, Hearings, and Interim Orders

### A. Temporary-Relief Request

- Relief requested: [RELIEF]
- Motion filed: [DATE AND TIME]
- Service completed: [DATE AND TIME]
- Hearing date: [DATE AND TIME]
- Response deadline: [DATE AND TIME OR UNVERIFIED]

- [ ] Temporary custody and parenting time.
- [ ] Temporary child support.
- [ ] Temporary alimony.
- [ ] Temporary possession of residence or property.
- [ ] Temporary payment of debts or expenses.
- [ ] Temporary attorney fees or litigation expenses.
- [ ] Restraint against transfer, dissipation, harassment, contact, or removal.
- [ ] Temporary insurance, medical, educational, or childcare provisions.
- [ ] Appointment of a guardian ad litem, evaluator, receiver, or other neutral.
- [ ] Other: [RELIEF]
- [ ] Authority for the requested relief has been verified.
- [ ] Notice and service requirements have been verified.
- [ ] Any shortened-time or emergency-hearing request is supported.
- [ ] Required financial affidavits and supporting documents are complete.
- [ ] Witness and exhibit needs have been assessed.
- [ ] Evidentiary and time limitations for the hearing have been verified.
- [ ] Proposed order language is prepared.
- [ ] The effect of temporary relief on later mediation, discovery, and trial has been considered.
- [ ] Any temporary agreement is documented with sufficient specificity.
- [ ] The hearing outcome was compared with the written order.
- [ ] Compliance obligations and review dates were entered immediately.
- [ ] The temporary order was checked for duration, modification, supersession, and appeal issues.

### B. Interim Compliance Register

| Order provision | Responsible person | Required act | Due date or recurrence | Proof required | Related deadline ID | Status |
|---|---|---|---|---|---|---|
| [PROVISION] | [NAME] | [ACTION] | [DATE OR RECURRENCE] | [PROOF] | [DEADLINE ID] | [STATUS] |

- [ ] Every payment obligation is calendared.
- [ ] Every property-transfer, access, inspection, or possession obligation is calendared.
- [ ] Every parenting exchange and special schedule is recorded.
- [ ] Counseling, evaluation, testing, treatment, and reporting duties are calendared.
- [ ] Insurance and expense-reimbursement duties are calendared.
- [ ] Required proof of compliance is preserved.
- [ ] Noncompliance is documented promptly.
- [ ] Modification, clarification, enforcement, or contempt options are evaluated without assuming a missed obligation automatically establishes a remedy.
- [ ] The temporary order remains under review for amendment or supersession.

## 8. Discovery, Subpoenas, Experts, and Evidence Preservation

### A. Discovery Plan

- Discovery opened: [DATE AND TIME]
- Discovery plan completed: [DATE]
- Presumptive discovery close: [DATE AND TIME OR UNVERIFIED]
- Court-ordered discovery close: [DATE AND TIME OR NONE]
- Internal completion deadline: [DATE AND TIME]

- [ ] Scope of discovery has been matched to pleaded claims and defenses.
- [ ] Interrogatories.
- [ ] Requests for production.
- [ ] Requests for admission.
- [ ] Depositions by oral examination.
- [ ] Depositions upon written questions.
- [ ] Nonparty subpoenas.
- [ ] Inspections or examinations.
- [ ] Expert discovery.
- [ ] Electronically stored information.
- [ ] Business, employment, financial, tax, banking, retirement, real-property, medical, school, and childcare records.
- [ ] Other: [DISCOVERY METHOD]
- [ ] Applicable statewide rules, local rules, standing orders, scheduling orders, and case-specific limitations have been reviewed.
- [ ] Numerical, subject-matter, sequencing, and timing limitations have been verified.
- [ ] Discovery requests have internal drafting and service deadlines.
- [ ] Response periods are calculated from verified service events.
- [ ] Objections, privilege assertions, and withholding statements are reviewed.
- [ ] Incomplete or evasive responses have deficiency and meet-and-confer deadlines.
- [ ] Motions to compel and protective-order requests have separate deadlines.
- [ ] Supplementation obligations are recurring calendar entries.
- [ ] Discovery close has been distinguished from motion, deposition, subpoena-return, and supplementation deadlines.
- [ ] A continuance or amended scheduling order has been checked against every discovery deadline.
- [ ] Discovery obtained in related cases is not used without verifying authorization, confidentiality, and admissibility issues.
- [ ] Every new evidentiary lead is checked for additional discovery and preservation deadlines.

### B. Discovery Response Control

| Request set | Served | Service method | Response period | Earliest response deadline | Verified deadline | Internal deadline | Extension status | Completion status |
|---|---|---|---|---|---|---|---|---|
| [REQUEST SET] | [DATE AND TIME] | [METHOD] | [PERIOD] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [STATUS] | [STATUS] |

- [ ] Client collection instructions were issued promptly.
- [ ] Custodians and repositories were identified.
- [ ] Responsive materials were collected, reviewed, and organized.
- [ ] Objections are specific and timely.
- [ ] Privileged and protected material is separately controlled.
- [ ] Required privilege information has been prepared.
- [ ] Confidential information is redacted or protected.
- [ ] Responses state whether responsive materials are being withheld where required.
- [ ] Production matches the written response.
- [ ] Native files, metadata, images, and other formats are handled consistently with governing requirements and agreements.
- [ ] Signed verifications are complete where required.
- [ ] Service and proof of service are preserved.
- [ ] Follow-up production and supplementation dates are calendared.
- [ ] Any missed or potentially missed response was escalated immediately.

### C. Depositions and Subpoenas
- [ ] Deponent identity, role, location, and representation status are confirmed.
- [ ] Notice period and service method have been verified.
- [ ] Subpoena issuance, service, witness fee, and production requirements have been verified.
- [ ] Geographic, burden, privilege, confidentiality, and enforcement issues have been reviewed.
- [ ] Objection, motion-to-quash, and protective-order deadlines are calendared.
- [ ] Document requests attached to deposition notices or subpoenas have separate response controls.
- [ ] Interpreter, remote-platform, accessibility, security, and exhibit needs are arranged.
- [ ] Deposition preparation and exhibit deadlines are assigned.
- [ ] Transcript ordering, review, correction, confidentiality, and filing issues are calendared.
- [ ] Nonappearance or nonproduction is documented.
- [ ] Enforcement or protective relief is pursued only after verifying the proper court and procedure.
- [ ] Deposition testimony is checked for supplementation, impeachment, motion, expert, and trial-preparation consequences.

### D. Experts, Evaluators, and Neutrals

| Professional | Role | Appointment or retention date | Scope | Report or disclosure deadline | Deposition deadline | Hearing or trial date | Status |
|---|---|---|---|---|---|---|---|
| [NAME] | [ROLE] | [DATE] | [SCOPE] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [STATUS] |

- [ ] Authority for appointment or retention has been identified.
- [ ] Scope, access to information, confidentiality, compensation, and reporting duties are documented.
- [ ] Required disclosures and qualifications are complete.
- [ ] Objections or challenges have separate deadlines.
- [ ] Testing, interviews, inspections, and collateral contacts are scheduled.
- [ ] Raw data, source materials, assumptions, and supporting records are preserved as permitted.
- [ ] Report deadlines are coordinated with discovery, mediation, motion, and trial deadlines.
- [ ] Rebuttal or responsive expert needs are assessed immediately upon disclosure.
- [ ] Trial availability and subpoena requirements are confirmed.
- [ ] No evaluator, guardian ad litem, mediator, or other neutral is treated as an advocate or ordinary fact witness without verifying the applicable role and restrictions.

### E. Evidence Preservation
- [ ] Litigation-hold instructions have been issued where appropriate.
- [ ] Relevant electronic devices, accounts, messages, email, photographs, recordings, social-media content, financial data, and cloud-stored material have been identified.
- [ ] Automatic deletion, overwriting, account closure, device replacement, and application-retention risks have been addressed.
- [ ] Relevant paper records and physical evidence have been secured.
- [ ] Third-party preservation requests have been considered and tracked.
- [ ] Preservation does not rely solely on screenshots where more complete data may be available.
- [ ] Collection methods preserve authenticity and relevant metadata.
- [ ] Alteration, deletion, loss, or inability to access evidence is escalated immediately.
- [ ] Confidential, privileged, medical, counseling, child-related, and sealed information is separately controlled.
- [ ] Preservation obligations are reviewed after amended pleadings, new allegations, temporary orders, expert disclosures, and trial settings.
- [ ] Evidence-transfer records are maintained when responsibility changes.

## 9. Mediation, Settlement, and Agreement Controls

### A. Mediation Preparation

- Mediation ordered or agreed: [DATE]
- Mediator: [NAME]
- Mediation date and time: [DATE AND TIME]
- Submission deadline: [DATE AND TIME OR UNVERIFIED]
- Attendance requirements: [REQUIREMENTS]
- Authority-to-settle requirements: [REQUIREMENTS]

- [ ] Court order, local requirements, and mediator instructions have been reviewed.
- [ ] Attendance, authority, confidentiality, fee, cancellation, and submission requirements are calendared.
- [ ] Discovery needed for informed negotiation has been identified.
- [ ] Financial information and asset schedules are current.
- [ ] Custody and parenting proposals are complete.
- [ ] Support calculations and assumptions are current.
- [ ] Property and debt proposals identify implementation steps.
- [ ] Tax, retirement, title, refinance, sale, insurance, and enforcement consequences requiring verification are identified.
- [ ] Client goals, acceptable ranges, nonnegotiable terms, and authority are documented.
- [ ] Safety accommodations and separate-session procedures are addressed where needed.
- [ ] No mediation communication is filed or disclosed contrary to applicable restrictions.
- [ ] Unresolved issues after mediation are identified immediately and assigned trial-preparation deadlines.

### B. Settlement Agreement Controls
- [ ] Parties and case information are correct.
- [ ] The agreement resolves all intended claims and expressly identifies reserved issues.
- [ ] Custody and parenting provisions are complete and operational.
- [ ] Child-support provisions match the intended calculation and required supporting materials.
- [ ] Alimony terms state amount, commencement, due date, duration, modification status, and termination events.
- [ ] Property division identifies each asset, transfer method, deadline, condition, and required document.
- [ ] Debt allocation identifies creditor, account, balance, payment responsibility, and indemnification terms.
- [ ] Retirement division terms include required implementation procedures.
- [ ] Real-property provisions address possession, listing, sale, valuation, refinance, expenses, default, and closing.
- [ ] Personal-property division has a completion mechanism.
- [ ] Insurance, tax, attorney-fee, and reimbursement provisions are specific.
- [ ] Enforcement, contempt, fee-shifting, dispute-resolution, and notice provisions reflect the intended agreement.
- [ ] No provision depends on an undefined date, event, value, or third-party action without a fallback procedure.
- [ ] Exhibits, schedules, parenting plans, worksheets, and division orders are consistent with the agreement.
- [ ] Voluntariness and informed client authorization are documented.
- [ ] Signatures, notarization, filing, approval, and incorporation requirements have been verified.
- [ ] Settlement has not been treated as effective or enforceable solely because material terms were discussed.
- [ ] Filing or approval of the agreement has been checked for resulting compliance and appeal deadlines.

### C. Settlement Implementation Register

| Agreement provision | Responsible person | Required act | Trigger | Deadline | Supporting document | Verification status |
|---|---|---|---|---|---|---|
| [PROVISION] | [NAME] | [ACTION] | [TRIGGER] | [DATE AND TIME] | [DOCUMENT] | [STATUS] |

- [ ] Every transfer, payment, refinance, sale, deed, title change, account division, and insurance obligation is entered.
- [ ] Third-party approvals and processing periods have protective follow-up dates.
- [ ] Required documents are drafted before the implementation deadline.
- [ ] Rejected or deficient transfer documents are escalated promptly.
- [ ] Completion proof is preserved.
- [ ] Nonperformance is checked for notice, cure, enforcement, contempt, and limitation issues.
- [ ] Completion of one obligation is checked for resulting tax, filing, payment, or release obligations.

## 10. Final Trial, Evidence, and Judgment Controls

### A. Trial-Setting Intake

- Trial notice or order entered: [DATE AND TIME]
- Trial date and time: [DATE AND TIME]
- Calendar call: [DATE AND TIME OR NOT APPLICABLE]
- Pretrial conference: [DATE AND TIME OR NOT APPLICABLE]
- Trial type: [BENCH, JURY, OR UNDETERMINED]
- Estimated trial length: [TIME]
- Final pretrial submission deadline: [DATE AND TIME OR UNVERIFIED]

- [ ] Trial notice, scheduling order, local rules, standing orders, and judge-specific procedures have been reviewed.
- [ ] Bench-trial and jury-trial procedures have been distinguished.
- [ ] The availability and scope of any jury-trial right have been verified by issue.
- [ ] Jury demand, withdrawal, waiver, and consent issues have been reviewed.
- [ ] Calendar-call, pretrial-conference, trial-calendar, and trial-date obligations are separately calendared.
- [ ] Discovery, mediation, motion, expert, subpoena, exhibit, and pretrial-submission deadlines have been reconciled with the trial setting.
- [ ] Continuance procedures, supporting grounds, notice requirements, and hearing requirements have been verified.
- [ ] A continuance request has not been treated as granted before entry of an effective order.
- [ ] Witness availability, travel, accommodations, interpreters, security, childcare, and remote-appearance issues have been addressed.
- [ ] Temporary orders and standing restrictions remain in effect unless superseded or terminated by verified authority or order.
- [ ] Client attendance requirements and consequences of nonappearance have been communicated.
- [ ] Trial-setting changes have been checked against every dependent deadline.
- [ ] Every resulting deadline has been entered in the consolidated register.

### B. Final Pretrial Preparation
- [ ] Pleadings identify every claim, defense, counterclaim, and form of relief to be tried.
- [ ] Unresolved jurisdiction, venue, service, party-capacity, and joinder issues have been identified.
- [ ] Pending motions and reserved evidentiary issues are listed.
- [ ] Required pretrial orders, statements, proposed findings, proposed conclusions, jury materials, witness lists, exhibit lists, financial materials, parenting plans, and support worksheets have been identified.
- [ ] Filing, exchange, service, and objection deadlines for each pretrial submission have been separately verified.
- [ ] Stipulations and uncontested facts have been documented.
- [ ] Witness order and examination outlines are complete.
- [ ] Subpoenas were issued and served sufficiently before trial.
- [ ] Witness fees, attendance confirmations, and proof of service are preserved.
- [ ] Expert qualifications, opinions, supporting materials, disclosure compliance, and trial availability are confirmed.
- [ ] Exhibits are indexed, numbered, redacted, authenticated, and organized.
- [ ] Originals, certified copies, demonstratives, electronic displays, and playback equipment are available where required.
- [ ] Confidential, sealed, child-related, medical, counseling, tax, and financial exhibits are separately controlled.
- [ ] Evidentiary objections and responses have been prepared.
- [ ] Deposition designations, objections, counter-designations, and transcript materials are complete where applicable.
- [ ] Judicial-notice requests and supporting materials are prepared where appropriate.
- [ ] Proposed relief is consistent with the pleadings and evidence.
- [ ] Attorney-fee and litigation-expense claims have supporting evidence and a presentation plan.
- [ ] The client has reviewed expected testimony, courtroom procedures, settlement authority, and possible outcomes.
- [ ] A final deadline and docket reconciliation has been completed before trial.

### C. Domestic-Relations Trial Issue Matrix

| Issue for adjudication | Pleading asserting issue | Burden or proof issue requiring verification | Principal evidence | Requested finding or relief | Proposed-order provision | Status |
|---|---|---|---|---|---|---|
| [ISSUE] | [PLEADING] | [ISSUE] | [EVIDENCE] | [RELIEF] | [PROVISION] | [STATUS] |

- [ ] Grounds for divorce or other status relief.
- [ ] Child-custody and legal-decision authority.
- [ ] Parenting time, transportation, communication, and travel.
- [ ] Child support, deviations, insurance, and expense allocation.
- [ ] Temporary or final alimony.
- [ ] Classification, valuation, and division of assets.
- [ ] Allocation of debts and contingent liabilities.
- [ ] Separate-property and tracing claims.
- [ ] Real-property possession, sale, transfer, or refinance.
- [ ] Retirement, pension, deferred-compensation, and benefit division.
- [ ] Business interests and valuation.
- [ ] Dissipation, concealment, or disputed transfers.
- [ ] Attorney fees and litigation expenses.
- [ ] Contempt, arrearage, sanctions, or enforcement relief joined for adjudication.
- [ ] Other requested relief: [RELIEF]

### D. Trial-Day Controls
- [ ] Appearance, check-in, and courtroom location are confirmed.
- [ ] Client, witnesses, experts, interpreters, and support personnel are present or available.
- [ ] Subpoena and service records are accessible.
- [ ] Trial materials match the filed and exchanged versions.
- [ ] Preliminary matters and pending motions are identified for disposition.
- [ ] The record reflects any stipulations, waivers, objections, proffers, and reserved rulings.
- [ ] Exhibits offered, admitted, excluded, withdrawn, or admitted for limited purposes are tracked.
- [ ] Any excluded evidence requiring preservation is addressed through an authorized procedure.
- [ ] Oral rulings and instructions are recorded accurately.
- [ ] Any recess, continuation, supplemental submission, or deferred ruling creates a separately verified deadline.
- [ ] Any settlement reached during trial is reduced to an enforceable form through verified procedures.
- [ ] No unresolved issue is treated as adjudicated unless reflected in the written judgment or other controlling disposition.
- [ ] Court-reporter and transcript information are preserved.
- [ ] All post-trial submission and proposed-order deadlines are entered before responsibility transfers.

### E. Final Judgment and Decree Review

- Oral ruling date: [DATE AND TIME OR NONE]
- Proposed order due: [DATE AND TIME OR UNVERIFIED]
- Judgment signed: [DATE AND TIME]
- Judgment filed or entered: [DATE AND TIME]
- Notice or service completed: [DATE AND TIME]
- Finality status: [FINAL, INTERLOCUTORY, PARTIAL, OR UNVERIFIED]

- [ ] The written judgment identifies the correct court, case number, parties, and proceeding.
- [ ] The written judgment has been compared with the oral ruling, verdict, settlement, and incorporated documents.
- [ ] Every pleaded and tried claim has been resolved, reserved, severed, dismissed, or otherwise addressed.
- [ ] Custody and parenting provisions are complete and consistent with any incorporated parenting plan.
- [ ] Child-support provisions are consistent with the final worksheet, schedules, findings, and intended effective date.
- [ ] Alimony provisions state amount, commencement, due dates, duration, method, modification status, and termination events.
- [ ] Equitable-division provisions identify each asset and debt with sufficient implementation detail.
- [ ] Real-property provisions address possession, carrying costs, sale, transfer, refinance, default, and closing.
- [ ] Retirement and benefit provisions identify required implementation documents and deadlines.
- [ ] Attorney-fee, arrearage, credit, reimbursement, and interest provisions are mathematically checked.
- [ ] Injunctive, protective, confidentiality, and communication provisions are specific and operational.
- [ ] Prior temporary orders are expressly continued, modified, merged, superseded, or terminated as intended.
- [ ] Incorporated agreements, plans, worksheets, schedules, and exhibits are attached or clearly identified.
- [ ] Clerical, mathematical, identification, and legal-description errors have been checked.
- [ ] Entry, filing, service, notice, and receipt have been distinguished.
- [ ] Finality and appealability have been independently evaluated.
- [ ] Immediate compliance obligations and post-judgment deadlines have been entered in the consolidated register.
- [ ] The client received the entered judgment and written compliance instructions.

### F. Trial-to-Judgment Transition Gate
- [ ] All trial rulings, exhibits, transcripts, and submissions are preserved.
- [ ] Every reserved issue has an assigned follow-up deadline.
- [ ] The written judgment has been obtained and reviewed.
- [ ] Judgment-entry information has been verified from the docket.
- [ ] Finality and appealability remain flagged until independently confirmed.
- [ ] Immediate custody, parenting, payment, possession, transfer, and restraint obligations are calendared.
- [ ] Superseded temporary obligations are marked without deleting their history.
- [ ] Post-judgment motion and appellate procedures have been evaluated.
- [ ] The earliest possible protective post-judgment deadline is active.
- [ ] Required second review has been completed or assigned.

## 11. Post-Judgment Motions, Appeals, and Remand

### A. Judgment-Entry and Finality Intake

- Judgment or order: [DOCUMENT TITLE]
- Docket-entry date and time: [DATE AND TIME]
- Service or notice date and time: [DATE AND TIME]
- Disposition: [DISPOSITION]
- Finality determination: [DETERMINATION OR UNVERIFIED]
- Earliest possible post-judgment deadline: [DATE AND TIME]
- Earliest possible appellate deadline: [DATE AND TIME]
- Internal protective deadline: [DATE AND TIME]

- [ ] The entered, file-stamped judgment or order has been obtained.
- [ ] The docket has been reviewed for the actual entry event.
- [ ] Signature, filing, entry, service, notice, and receipt dates are separately recorded.
- [ ] The order has been evaluated for final, interlocutory, partial, or nonfinal status.
- [ ] Unresolved claims, parties, attorney-fee requests, implementation issues, and reserved matters have been identified.
- [ ] Any certification or permission required for immediate review has been separately evaluated.
- [ ] The correct appellate court and review procedure have been identified.
- [ ] Direct-appeal, discretionary-application, interlocutory-review, and cross-appeal procedures have been distinguished.
- [ ] No post-judgment filing has been assumed to suspend or extend appellate time without verified authority.
- [ ] Multiple possible triggers have separate protective calculations.
- [ ] The earliest reasonably possible appellate deadline remains calendared until tolling and finality are confirmed.
- [ ] Client instructions concerning review have been obtained and documented.
- [ ] Any disagreement concerning finality, tolling, or appellate route has been escalated before the earliest possible expiration.

### B. Post-Judgment Motion Controls

| Motion or requested relief | Trigger | Governing period | Earliest possible deadline | Verified deadline | Effect on appeal timing verified | Status |
|---|---|---|---|---|---|---|
| [MOTION OR RELIEF] | [TRIGGER] | [PERIOD] | [DATE AND TIME] | [DATE AND TIME] | [YES, NO, OR UNRESOLVED] | [STATUS] |

- [ ] Motion for new trial.
- [ ] Motion to alter, amend, vacate, reconsider, or set aside.
- [ ] Motion addressing findings, conclusions, or judgment language.
- [ ] Motion addressing clerical or mathematical error.
- [ ] Motion addressing newly discovered evidence.
- [ ] Motion for stay, supersedeas, or other relief pending review.
- [ ] Motion concerning attorney fees, expenses, costs, or sanctions.
- [ ] Motion to enforce, clarify, or implement judgment.
- [ ] Other: [MOTION OR RELIEF]
- [ ] The selected motion is procedurally available for the challenged ruling.
- [ ] The filing deadline and trigger have been independently verified.
- [ ] Filing, service, verification, affidavit, transcript, and evidentiary requirements have been identified.
- [ ] Grounds and requested relief are stated with required specificity.
- [ ] The motion’s actual effect on finality and appellate timing has been verified.
- [ ] A motion not verified to affect appellate timing has not been relied upon to do so.
- [ ] Hearing, response, reply, transcript, and proposed-order deadlines have been entered.
- [ ] The written disposition of the motion has been obtained and docket-checked.
- [ ] Disposition of the motion has been evaluated for a new or revised appellate trigger.
- [ ] Corrected, amended, or reentered judgments have been compared with the original and checked for deadline effects.

### C. Appeal and Application Controls

- Appellate procedure: [PROCEDURE]
- Filing court: [COURT NAME]
- Appellate court: [COURT NAME]
- Notice, application, or certificate deadline: [DATE AND TIME OR UNVERIFIED]
- Filing completed: [DATE AND TIME OR NOT FILED]
- Acceptance confirmed: [DATE AND TIME OR NOT CONFIRMED]

- [ ] The order to be reviewed has been identified precisely.
- [ ] The correct review procedure has been independently confirmed.
- [ ] The filing forum and appellate forum are correct.
- [ ] Required certificates, permissions, applications, notices, or other prerequisites have separate deadlines.
- [ ] The filing identifies the parties, case, challenged ruling, appellate forum, record treatment, and transcript treatment as required.
- [ ] All required parties and counsel were served by the verified method.
- [ ] Filing fee, indigency, bond, security, or cost requirements were addressed.
- [ ] Clerk acceptance and docketing were confirmed.
- [ ] Any rejection, deficiency, transfer, or appellate-jurisdiction issue was escalated immediately.
- [ ] Cross-appeal and responsive-review deadlines were identified from the verified trigger.
- [ ] The client’s authorization to pursue or decline review is preserved.
- [ ] Trial-court and appellate responsibilities are clearly assigned.

Georgia civil appellate timing can depend on entry of the appealable judgment, the filing and disposition of specified post-judgment motions, or service of another party’s notice of appeal. Each potentially applicable trigger shall be separately verified and calculated. O.C.G.A. § 5-6-38.

A notice of appeal is filed with the clerk of the court in which the case was determined and must include the information required for the particular appeal, including the challenged judgment or ruling, appellate court, record designation, jurisdictional statement, and transcript election; lower-court parties must be served. O.C.G.A. § 5-6-37.

### D. Record, Transcript, and Appellate Docket Controls
- [ ] The trial-court docket and record have been inventoried.
- [ ] All pleadings, motions, orders, exhibits, parenting plans, worksheets, financial schedules, verdict materials, and judgments necessary for review are identified.
- [ ] Transcript requests identify every necessary hearing, deposition used as evidence, and trial date.
- [ ] Court-reporter acknowledgments, payment arrangements, and expected completion dates are preserved.
- [ ] Sealed, confidential, child-related, medical, counseling, and financial materials are separately identified.
- [ ] Record omissions, inaccuracies, and supplementation issues have assigned deadlines.
- [ ] The appellate case number and docketing notice have been recorded.
- [ ] Briefing, enumeration, response, oral-argument, record-correction, and extension deadlines are entered from the controlling notice or order.
- [ ] An extension request has not been treated as granted before effective approval.
- [ ] Every appellate order has been checked for resulting deadlines.
- [ ] Decision, reconsideration, further-review, remittitur, and mandate events are separately tracked.
- [ ] Trial-court receipt of remittitur or mandate has been verified.
- [ ] A remand has been reviewed for new hearing, evidence, judgment, implementation, and renewed-review deadlines.

### E. Stay and Interim-Compliance Controls
- [ ] The judgment’s enforceability during post-judgment proceedings has been verified.
- [ ] Stay, supersedeas, bond, security, and emergency-relief procedures have been evaluated.
- [ ] No stay has been assumed solely because a motion, notice, or application was filed.
- [ ] Custody, parenting, support, alimony, possession, transfer, restraint, and protective-order provisions have been separately evaluated for interim effect.
- [ ] Any stay order has been reviewed for scope, conditions, duration, and termination.
- [ ] Ongoing obligations remain calendared unless effectively stayed or superseded.
- [ ] Violations during review are documented and evaluated for enforcement consequences.
- [ ] Appellate and trial-court jurisdiction over requested relief has been separately verified.

### F. Post-Judgment Transition Gate
- [ ] The operative judgment and entry date are verified.
- [ ] Finality and appealability have been independently reviewed.
- [ ] Every contemplated post-judgment motion has a verified trigger and deadline.
- [ ] The actual effect of each motion on appellate timing has been determined.
- [ ] The earliest protective appellate deadline remains active.
- [ ] The client’s review decision is documented.
- [ ] The correct appellate procedure and forum are identified.
- [ ] Filing, service, acceptance, record, and transcript responsibilities are assigned.
- [ ] Stay and interim-compliance issues are controlled.
- [ ] Remittitur, mandate, and remand events are provisionally calendared.
- [ ] Required second review has been completed.

## 12. Modification, Contempt, and Enforcement Workflows

### A. Post-Judgment Proceeding Classification

- Operative order or judgment: [DOCUMENT TITLE]
- Entry date: [DATE AND TIME]
- Relief sought: [RELIEF]
- Proceeding type: [MODIFICATION, CONTEMPT, ENFORCEMENT, CLARIFICATION, OR OTHER]
- Alleged violation or changed circumstance: [FACT SUMMARY]
- Emergency relief requested: [YES OR NO]

- [ ] Custody modification.
- [ ] Parenting-time modification.
- [ ] Child-support modification.
- [ ] Alimony modification.
- [ ] Contempt for nonpayment.
- [ ] Contempt concerning custody or parenting obligations.
- [ ] Enforcement of property division.
- [ ] Enforcement of transfer, sale, refinance, or title obligations.
- [ ] Enforcement of retirement or benefit division.
- [ ] Enforcement of insurance, medical, educational, or expense-sharing obligations.
- [ ] Registration or enforcement of another jurisdiction’s order.
- [ ] Clarification or implementation.
- [ ] Other: [PROCEEDING TYPE]
- [ ] Modification, contempt, enforcement, and clarification theories have been distinguished.
- [ ] The requested remedy is matched to the pleaded theory.
- [ ] The operative order is sufficiently specific for the requested enforcement relief.
- [ ] Jurisdiction, continuing jurisdiction, personal jurisdiction, and venue have been independently verified.
- [ ] The effect of relocation or another jurisdiction’s proceeding has been evaluated.
- [ ] Service requirements for the selected proceeding have been verified.
- [ ] Emergency and nonemergency relief are separately controlled.
- [ ] Related appellate, protective-order, criminal, juvenile, and interstate proceedings have been identified.
- [ ] Any limitation, waiting period, notice prerequisite, or effective-date rule remains marked verification-required until confirmed.
- [ ] The earliest possible filing or response deadline has been protectively calendared.

### B. Modification Controls
- [ ] The exact provision to be modified has been identified.
- [ ] The order’s entry date and subsequent amendments have been verified.
- [ ] The required factual and procedural predicate for modification has been identified.
- [ ] Alleged changed circumstances are separated by date, source, witness, and supporting evidence.
- [ ] Temporary modification relief has been separately evaluated.
- [ ] Custody, parenting, support, alimony, and expense consequences are coordinated.
- [ ] Any requested effective date or retroactive treatment has been identified for authority verification.
- [ ] Current financial disclosures, support calculations, parenting proposals, and child-related evidence are complete.
- [ ] Restrictions on modification by agreement or prior judgment have been reviewed.
- [ ] Pending appeal or remand has been checked for jurisdictional effects.
- [ ] The modified order states its effective date and identifies every superseded provision.
- [ ] Entry of the modified order has been checked for compliance and appellate deadlines.

### C. Contempt Intake and Proof Controls

| Alleged violation | Order provision | Required act | Due date | Actual conduct | Supporting proof | Claimed defense | Status |
|---|---|---|---|---|---|---|---|
| [VIOLATION] | [PROVISION] | [ACT] | [DATE] | [CONDUCT] | [PROOF] | [DEFENSE OR NONE] | [STATUS] |

- [ ] The controlling order is entered, effective, and authenticated.
- [ ] The provision allegedly violated is quoted or identified precisely.
- [ ] The obligated person had legally sufficient notice of the order.
- [ ] Each alleged violation is identified separately.
- [ ] Payment histories distinguish ordered amounts, due dates, receipts, credits, direct payments, and disputed items.
- [ ] Parenting violations identify the date, required exchange or contact, actual conduct, communications, and resulting effect.
- [ ] Ability, inability, impossibility, ambiguity, compliance, waiver, and other asserted defenses are investigated where raised.
- [ ] Requested coercive, compensatory, remedial, fee, or other relief has been separately identified and verified.
- [ ] Purge or compliance terms requested are specific and capable of performance.
- [ ] Civil and criminal contempt characteristics have been identified and the applicable procedure independently verified.
- [ ] Notice, service, hearing, evidence, counsel, and due-process issues have been reviewed for the relief sought.
- [ ] Any incarceration or other liberty-restricting remedy triggers heightened review and immediate second-review controls.
- [ ] The written disposition contains specific obligations, deadlines, credits, arrearages, and compliance terms.
- [ ] Review and appeal procedures for the contempt disposition have been verified.

### D. Enforcement and Implementation Controls
- [ ] Money judgment, arrearage, reimbursement, and interest amounts have been independently calculated.
- [ ] Credits, offsets, partial performance, and prior enforcement recoveries are documented.
- [ ] Available collection and enforcement methods have been classified before use.
- [ ] Garnishment, execution, levy, lien, turnover, receiver, sale, attachment, income withholding, or other procedures are separately verified where considered.
- [ ] Exemptions, priority, notice, service, filing, and renewal requirements have been identified.
- [ ] Third-party rights and creditor interests have been evaluated.
- [ ] Transfer instruments, deeds, titles, releases, division orders, account forms, and authorizations are complete.
- [ ] The court’s authority to execute, compel, substitute, or otherwise implement documents has been verified before relief is requested.
- [ ] Out-of-state registration and enforcement procedures are separately controlled.
- [ ] Satisfaction, cancellation, release, or acknowledgment requirements are calendared after performance.
- [ ] Enforcement costs and attorney-fee claims are supported and timely presented.
- [ ] Each enforcement event is checked for resulting objection, hearing, renewal, distribution, or appeal deadlines.

### E. Post-Judgment Compliance Register

| Obligation | Responsible person | Trigger | Due date or recurrence | Required proof | Noncompliance response | Deadline ID | Status |
|---|---|---|---|---|---|---|---|
| [OBLIGATION] | [NAME] | [TRIGGER] | [DATE OR RECURRENCE] | [PROOF] | [RESPONSE] | [DEADLINE ID] | [STATUS] |

- [ ] Recurring payment obligations have beginning, recurrence, and termination events.
- [ ] Parenting obligations identify ordinary and special schedules.
- [ ] Reimbursement obligations identify documentation, request, objection, and payment procedures.
- [ ] Property implementation obligations identify all third-party processing steps.
- [ ] Compliance proof is preserved.
- [ ] Anticipatory follow-up dates precede third-party or contractual expiration events.
- [ ] Noncompliance is escalated without deleting the original obligation.
- [ ] Satisfaction of an obligation is independently confirmed before closure.

## 13. Domestic-Relations Authority, Trigger, and Time-Computation Verification

Complete this section for each material deadline or required action that is not fully documented elsewhere.

### A. Deadline or Required Action

- Deadline ID: [DEADLINE ID]
- Event or required action: [EVENT OR ACTION]
- Procedural stage: [CASE STAGE]
- Court or forum: [COURT OR FORUM]
- Responsible party: [RESPONSIBLE PARTY]
- Potential consequence of noncompliance: [CONSEQUENCE]
- Related deadline IDs: [DEADLINE IDS OR NONE]

Deadline classification:

- [ ] Statutory.
- [ ] Rule-based.
- [ ] Court-ordered.
- [ ] Local-rule or standing-order based.
- [ ] Judge-specific.
- [ ] Service-based.
- [ ] Discovery-related.
- [ ] Temporary-order related.
- [ ] Trial-related.
- [ ] Post-judgment.
- [ ] Appellate.
- [ ] Modification, contempt, or enforcement.
- [ ] Recurring.
- [ ] Contingent or alternative.
- [ ] Internal only.
- [ ] Other: [DEADLINE TYPE]

### B. Governing Authority and Currentness

- Authority reviewed: [AUTHORITY REVIEWED]
- Authority type: [STATUTE, RULE, ORDER, OR OTHER AUTHORITY]
- Authority version or effective date: [DATE]
- Legally relevant date: [DATE]
- Verification date: [DATE AND TIME]
- Currentness status: [STATUS]

- [ ] Georgia state jurisdiction confirmed.
- [ ] Correct court and county confirmed.
- [ ] Subject-matter jurisdiction verified.
- [ ] Personal jurisdiction and venue reviewed where material.
- [ ] Operative authority text reviewed directly.
- [ ] Version effective on the legally relevant date confirmed.
- [ ] Amendment and effective-date history reviewed.
- [ ] Statewide rules reviewed.
- [ ] Local rules and standing orders reviewed.
- [ ] Judge-specific and case-specific orders reviewed.
- [ ] Electronic-filing procedures reviewed.
- [ ] Governing period verified.
- [ ] Trigger verified.
- [ ] Exceptions and qualifications verified.
- [ ] Consequence and available remedy verified.
- [ ] Authority review remains incomplete.

### C. Trigger Verification

- Primary trigger: [TRIGGERING EVENT]
- Trigger date and time: [DATE AND TIME]
- Source establishing trigger: [DOCUMENT OR EVENT]
- Alternative trigger: [ALTERNATIVE TRIGGER OR NONE]
- Alternative trigger date and time: [DATE AND TIME OR NOT APPLICABLE]
- Trigger determination: [DETERMINATION]

- [ ] Filing.
- [ ] Service.
- [ ] Receipt.
- [ ] Entry of order or judgment.
- [ ] Notice.
- [ ] Hearing or trial setting.
- [ ] Completion of hearing or trial.
- [ ] Discovery service or production.
- [ ] Mediation order or event.
- [ ] Expiration of another period.
- [ ] Noncompliance or missed payment.
- [ ] Change in residence, income, custody, or other circumstance.
- [ ] Appellate disposition or remittitur.
- [ ] Other event: [EVENT]
- [ ] Trigger is disputed or uncertain.
- [ ] Multiple triggers have separate calculations.
- [ ] Earliest reasonably possible trigger is protectively calendared.
- [ ] Resulting deadlines have been entered in the consolidated register.

### D. Time Computation

- Governing period: [VERIFIED PERIOD OR VERIFICATION REQUIRED BEFORE CALCULATION]
- Period begins: [DATE AND TIME]
- Unadjusted expiration: [DATE AND TIME]
- Adjusted legal deadline: [DATE AND TIME]
- Internal deadline: [DATE AND TIME]

- [ ] Trigger day treatment verified.
- [ ] Last-day treatment verified.
- [ ] Calendar-day, business-day, court-day, month, year, hour, or event-based measure verified.
- [ ] Weekend and legal-holiday effects reviewed.
- [ ] Court-closure and clerk-hours effects reviewed.
- [ ] Electronic-filing cutoff reviewed.
- [ ] Service-method effects reviewed.
- [ ] Exact time of expiration verified.
- [ ] Extension, continuance, stay, tolling, waiver, consent, and amended-order effects reviewed.
- [ ] A pending request has not been treated as granted.
- [ ] Original and revised calculations are preserved.
- [ ] Related deadlines were recalculated after any change.

### E. Filing, Service, and Acceptance
- [ ] Filing and service requirements were separately analyzed.
- [ ] Required filing method and recipients were verified.
- [ ] Required attachments, verifications, affidavits, certificates, and proposed orders were included.
- [ ] Confidentiality, redaction, and sealing requirements were reviewed.
- [ ] Filing occurred before the verified cutoff.
- [ ] Clerk acceptance and accurate docketing were confirmed.
- [ ] Required service was completed by the proper method.
- [ ] Filing and service proof were preserved.
- [ ] Rejection, deficiency, correction, or service failure was escalated.
- [ ] Every resulting deadline was entered in the consolidated register.

## 14. Domestic-Relations Verification Flags

A flag remains open until the resolution, responsible person, supporting source, and resolution date are recorded. An unresolved flag does not authorize removal of the earliest protective deadline.

*Converted table. For each flag that applies, record its affected deadline IDs and its resolution or escalation.*

- [ ] CURRENTNESS NOT ESTABLISHED
- [ ] AUTHORITY REVIEW INCOMPLETE
- [ ] SECOND REVIEW REQUIRED
- [ ] STATUTORY OR RULE VERSION CHECK REQUIRED
- [ ] EFFECTIVE-DATE CHECK REQUIRED
- [ ] JURISDICTION OR VENUE CHECK REQUIRED
- [ ] CHILD-CUSTODY JURISDICTION CHECK REQUIRED
- [ ] INTERSTATE ORDER CHECK REQUIRED
- [ ] TRIGGER CHECK REQUIRED
- [ ] TIME-COMPUTATION CHECK REQUIRED
- [ ] SERVICE OR NOTICE CHECK REQUIRED
- [ ] ELECTRONIC-FILING CHECK REQUIRED
- [ ] LOCAL-RULE OR STANDING-ORDER CHECK REQUIRED
- [ ] JUDGE-SPECIFIC PROCEDURE CHECK REQUIRED
- [ ] EMERGENCY OR EX PARTE PROCEDURE CHECK REQUIRED
- [ ] FAMILY-VIOLENCE HEARING OR EXPIRATION CHECK REQUIRED
- [ ] FINANCIAL-DISCLOSURE CHECK REQUIRED
- [ ] CHILD-SUPPORT CALCULATION CHECK REQUIRED
- [ ] CUSTODY OR PARENTING-PLAN CHECK REQUIRED
- [ ] EQUITABLE-DIVISION OR VALUATION CHECK REQUIRED
- [ ] RETIREMENT-DIVISION IMPLEMENTATION CHECK REQUIRED
- [ ] DISCOVERY OR SUPPLEMENTATION CHECK REQUIRED
- [ ] SUBPOENA OR NONPARTY-PRODUCTION CHECK REQUIRED
- [ ] EXPERT, EVALUATOR, OR GUARDIAN AD LITEM CHECK REQUIRED
- [ ] MEDIATION OR SETTLEMENT-AUTHORITY CHECK REQUIRED
- [ ] TRIAL OR PRETRIAL-SUBMISSION CHECK REQUIRED
- [ ] FINALITY OR APPEALABILITY CHECK REQUIRED
- [ ] POST-JUDGMENT TOLLING CHECK REQUIRED
- [ ] APPELLATE-PROCEDURE OR FORUM CHECK REQUIRED
- [ ] STAY OR SUPERSEDEAS CHECK REQUIRED
- [ ] MODIFICATION PREREQUISITE CHECK REQUIRED
- [ ] CONTEMPT-PROCEDURE CHECK REQUIRED
- [ ] ENFORCEMENT OR COLLECTION CHECK REQUIRED
- [ ] RELATED-DEADLINE OR DEPENDENCY CHECK REQUIRED
- [ ] EVIDENCE-PRESERVATION CHECK REQUIRED
- [ ] REGISTER RECONCILIATION REQUIRED
- [ ] CLIENT AUTHORIZATION REQUIRED

- Unresolved flags: [FLAGS OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]
- Escalation date and time: [DATE AND TIME]
- Resolution deadline: [DATE AND TIME]
- Protective action: [ACTION]
- Resolution: [DETAILS OR PENDING]

- [ ] Every flag has a responsible person.
- [ ] Every resolution deadline precedes the earliest affected legal deadline.
- [ ] Every affected deadline retains a protective calendar entry.
- [ ] The primary and second reviewers received notice of every unresolved flag.
- [ ] A deadline has not been marked verified based solely on local custom, a prior file, or an informal statement.
- [ ] Closure of each flag is supported by preserved authority or documentation.
- [ ] A missed or potentially missed deadline was escalated immediately.

## 15. Primary Verification, Second Review, and Final Status

### A. Primary Verification

I certify that I identified the operative Georgia forum, governing authority, applicable version, triggering event, computation method, and case-specific modifiers; calculated the legal and internal deadlines; reviewed related and dependent deadlines; updated the consolidated register and calendar; and preserved the supporting materials.

- [ ] Court, county, jurisdiction, and venue verified.
- [ ] Authority and applicable version verified.
- [ ] Trigger verified.
- [ ] Governing period verified.
- [ ] Computation completed.
- [ ] Filing, service, notice, receipt, and entry distinguished.
- [ ] Extensions, stays, continuances, waivers, and amended orders reviewed.
- [ ] Related and dependent deadlines reviewed.
- [ ] Stage-specific intake completed.
- [ ] Register and calendar entries confirmed.
- [ ] Supporting documents preserved.
- [ ] Verified without unresolved issue.
- [ ] Verified subject to the flags in Section 14.
- [ ] Not verified; escalation required.
- [ ] Governing period remains Verification required before calculation.
- [ ] Earliest protective deadline remains active.

- Primary verifier: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Verification date and time: [DATE AND TIME]
- Primary calculated deadline: [DATE AND TIME]
- Primary internal deadline: [DATE AND TIME]

### B. Independent Second Review

The second reviewer shall independently reproduce the authority, trigger, and deadline analysis rather than merely approve the primary verifier’s result.

- [ ] Georgia authority and applicable version independently confirmed.
- [ ] Court, county, jurisdiction, and venue independently confirmed.
- [ ] Trigger and alternative triggers independently confirmed.
- [ ] Governing period independently confirmed.
- [ ] Computation independently reproduced.
- [ ] Weekend, holiday, closure, service, and filing-cutoff effects independently reviewed.
- [ ] Local, standing, judge-specific, and case-specific requirements independently reviewed.
- [ ] Extension, stay, continuance, waiver, tolling, and superseding-event issues independently reviewed.
- [ ] Earliest protective deadline confirmed.
- [ ] Legal and internal deadlines confirmed.
- [ ] Related and dependent deadlines confirmed.
- [ ] Register and calendar entries confirmed.
- [ ] Supporting materials confirmed.
- [ ] Verification flags resolved or properly escalated.
- [ ] Correction required.
- [ ] No correction required.

- Second reviewer’s trigger determination: [DETERMINATION]
- Second reviewer’s calculated deadline: [DATE AND TIME]
- Difference from primary calculation: [DIFFERENCE OR NONE]
- Correction or resolution: [DETAILS]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Second reviewer: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Review date and time: [DATE AND TIME]

### C. Final Deadline Status

- Deadline ID: [DEADLINE ID]
- Final legal deadline: [DATE AND TIME]
- Final internal deadline: [DATE AND TIME]
- Final status: [OPEN, COMPLETED, EXTENDED, STAYED, WAIVED, MISSED, SUPERSEDED, OR OTHER STATUS]
- Compliance date and time: [DATE AND TIME]
- Proof of compliance: [DOCUMENT DESCRIPTION]
- Proof location: [FILE LOCATION]

- [ ] Required action completed timely.
- [ ] Filing or submission accepted.
- [ ] Required service completed.
- [ ] Deadline extended or recalculated.
- [ ] Deadline stayed or suspended.
- [ ] Deadline superseded.
- [ ] Deadline missed or potentially missed and immediately escalated.
- [ ] Follow-up deadline created.
- [ ] Related deadlines reviewed.
- [ ] Consolidated register and master calendar reconciled.
- [ ] Supporting materials preserved.
- [ ] Primary verification complete.
- [ ] Second review complete.
- [ ] Closure independently confirmed.

- Follow-up action: [ACTION OR NONE]
- Follow-up deadline: [DATE AND TIME OR NOT APPLICABLE]
- Follow-up deadline ID: [DEADLINE ID OR NOT APPLICABLE]
- Responsible person: [NAME]
- Next status review: [DATE AND TIME OR NOT APPLICABLE]

## 16. Domestic-Relations Stage-Specific Intake Summary

| Stage or proceeding | Potential deadlines | Deadline IDs assigned | Earliest possible deadline | Unresolved issue | Responsible person | Second review required |
|---|---|---|---|---|---|---|
| Initial filing, service, and response | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Family-violence protective order | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Financial disclosure and support | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Custody and parenting relief | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Temporary hearing and interim orders | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Discovery, subpoenas, and experts | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Mediation and settlement | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Final trial and judgment | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Post-judgment motions and appeal | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Modification, contempt, and enforcement | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |

- [ ] Every deadline identified during intake is in the consolidated register.
- [ ] Each entry is marked verified, provisional, disputed, contingent, recurring, completed, waived, or superseded.
- [ ] Each legal deadline has an earlier internal deadline.
- [ ] Dependencies among domestic-relations, protective-order, juvenile, criminal, appellate, and enforcement matters are recorded.
- [ ] The earliest possible expiration controls pending final verification.
- [ ] Every unresolved issue has a verification flag.
- [ ] Immediate protective action was taken where verification could not be completed.
- [ ] Responsible and backup personnel acknowledged each assigned deadline.
- [ ] Required second review was initiated.
- [ ] The stage-transition gate was scheduled before responsibility transfer.

- Intake completed by: [NAME]
- Completion date and time: [DATE AND TIME]
- Register updated by: [NAME]
- Earliest open deadline: [DATE AND TIME]
- Unresolved flags: [FLAGS OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]

## 17. Domestic-Relations Stage-Transition Deadline Gate

- Current stage: [CASE STAGE]
- Next stage: [CASE STAGE]
- Proposed transition date: [DATE]
- Register last reconciled: [DATE AND TIME]
- Docket reviewed through: [DATE AND TIME]
- Earliest open legal deadline: [DATE AND TIME]
- Earliest open internal deadline: [DATE AND TIME]

Before the matter advances:

- [ ] Every applicable stage-specific intake prompt has been completed.
- [ ] Every known triggering event has been recorded.
- [ ] Every current and anticipated deadline has been entered in the consolidated register.
- [ ] Every deadline has a unique deadline ID.
- [ ] Every legal deadline has an earlier internal deadline.
- [ ] Every related, dependent, contingent, alternative, and recurring deadline has been identified.
- [ ] Georgia jurisdiction, court, county, and venue have been verified where material.
- [ ] Governing authority and applicable version have been verified for the legally relevant date.
- [ ] Every verification flag has been resolved or formally escalated.
- [ ] Every extension, continuance, stay, waiver, consent, amended order, and superseding event has been entered.
- [ ] The effect of each modifying event on related deadlines has been reviewed.
- [ ] Statewide rules, local rules, standing orders, judge-specific procedures, case orders, and filing procedures have been reviewed.
- [ ] Required client decisions and authorizations are documented.
- [ ] Required second review is complete.
- [ ] Supporting documents and evidence are preserved.
- [ ] Register, master calendar, docket, and case-control materials are reconciled.
- [ ] Completed, waived, stayed, and superseded deadlines remain preserved and properly marked.
- [ ] No unresolved issue prevents transition.

### A. Commencement to Temporary-Relief or Discovery Stage
- [ ] Claims, defenses, counterclaims, and requested relief are identified.
- [ ] Jurisdiction, venue, parties, service, and response status are verified.
- [ ] Standing-order and automatic-restriction obligations are calendared.
- [ ] Emergency and family-violence issues are controlled.
- [ ] Temporary-hearing filings, financial submissions, witnesses, and exhibits have deadlines.
- [ ] Discovery plan and preservation duties are active.

### B. Discovery to Mediation or Trial Preparation
- [ ] Written discovery, depositions, subpoenas, and expert work are complete or assigned.
- [ ] Deficiencies, motions to compel, protective orders, and supplementation duties are controlled.
- [ ] Financial, custody, support, and property evidence is current.
- [ ] Mediation attendance, submissions, authority, and safety requirements are calendared.
- [ ] Unresolved issues have been transferred to the trial issue matrix.
- [ ] Pretrial and trial deadlines are entered.

### C. Temporary or Final Hearing to Written Order
- [ ] Oral rulings and reserved issues are documented.
- [ ] Proposed-order responsibilities and deadlines are assigned.
- [ ] The entered written order has been obtained and reviewed.
- [ ] Immediate compliance duties are calendared.
- [ ] Prior orders are marked continued, modified, superseded, or terminated as appropriate.
- [ ] Finality, post-judgment, and appellate issues are protectively controlled.

### D. Judgment to Post-Judgment Review or Enforcement
- [ ] Judgment entry and finality are verified.
- [ ] Post-judgment motion and appellate routes are identified.
- [ ] The earliest protective review deadline remains active.
- [ ] Stay and interim-compliance issues are controlled.
- [ ] Property, payment, parenting, and transfer obligations are in the compliance register.
- [ ] Modification, contempt, and enforcement matters are separately classified.
- [ ] Remittitur, mandate, and remand events are monitored where applicable.

### E. Unresolved-Issue and Responsibility-Transfer Control

- Unresolved issues: [ISSUES OR NONE]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Open flags: [FLAGS OR NONE]
- Required protective action: [ACTION OR NONE]
- Protective-action deadline: [DATE AND TIME OR NOT APPLICABLE]
- Incoming responsible person: [NAME]
- Incoming backup responsible person: [NAME]
- Transition authorized: [YES, NO, OR CONDITIONALLY]

- [ ] The earliest protective deadline remains active.
- [ ] Required protective filings or actions were completed.
- [ ] Conditional transition will not impair any right or remedy.
- [ ] Successor personnel received the register, calendar, flags, and supporting materials.
- [ ] Successor personnel confirmed docket and file access.
- [ ] Responsibility transfer was acknowledged in writing.
- [ ] No deadline was removed or deferred solely because responsibility changed.

### F. Certifications

I certify that the domestic-relations stage-transition gate has been completed, the consolidated register has been reconciled, and all unresolved time-sensitive issues have been resolved or escalated before the earliest reasonably possible expiration.

- Responsible person: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Certification date and time: [DATE AND TIME]

- [ ] Transition approved.
- [ ] Transition conditionally approved subject to: [CONDITIONS]
- [ ] Transition denied pending resolution of: [ISSUES]
- [ ] Stage-specific intake independently reviewed.
- [ ] Consolidated register independently reviewed.
- [ ] All open and anticipated deadlines accounted for.
- [ ] Dependencies and protective dates confirmed.
- [ ] Verification flags resolved or properly escalated.
- [ ] Responsibility transfer confirmed.

- Second reviewer: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Approval date and time: [DATE AND TIME]
