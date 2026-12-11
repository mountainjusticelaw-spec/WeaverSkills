# General civil stage-control checklist

Sub-skill 6. A fillable checklist that controls deadlines across a whole matter: one related-deadline register, intake by proceeding type, a control list for each stage, verification flags, primary and second review, and a gate before each stage transition.

## Provenance and limits

- **Source-reported.** The text below is a Lexis+ AI Protégé response the owner exported on 2026-12-10, answering "now create the same for domestic law and civil law" after a Georgia criminal-proceedings checklist in the same session. The response had a domestic-relations half and a general civil half; this file is the general civil half, and the other half is the stage checklist in `ga-domestic-relations`. Conversion to Markdown only: checklist lines became checkboxes, repeated blank template rows were cut to one, the verification-flag table became a checkbox list with a note naming its two record columns (affected deadline IDs; resolution or escalation), section headings were set in title case, the halves were split, and the response's title lines and appendix labels (P and Q) were dropped. The revision-date field, which the response filled with its own date, is left blank. No checklist item was reworded, added or removed; a script compared every item and table cell with the export.
- **It sets no periods.** The response states no day counts and cites no Georgia authority except O.C.G.A. §§ 5-6-37 and 5-6-38 in its source list. Every period, trigger and computation comes from [deadlines.md](deadlines.md) (rule 0 and the rule rows, with their verification labels), or from an order or contract that sets the date.
- **Where each date comes from (this governs the checklist's "protective deadline" wording).** Take the first path that applies and record its source, its date or UNKNOWN, its label and any escalation:
  1. **Sourced date.** An order, scheduling order, rule nisi, standing order or contract in hand sets the date: use it, cite the document and paragraph, and show the deadlines.md default beside it where one exists.
  2. **Rule calculation.** A deadlines.md row covers the deadline and every input is present: compute under rule 0 and carry the row's label.
  3. **Conflicting supported dates.** Two or more paths above give different dates (two triggers, an order and a rule, two documents): show each with its source, put the earliest on the calendar as the protective date, and mark CONFLICTING for the attorney. Only this path, or path 2 under an unverified label, produces a "protective" date.
  4. **No supported date.** An order is said to set the date but its terms are not in hand, deadlines.md has no row, or an input the calculation needs is missing: record "Verification required before calculation", leave the legal date UNKNOWN, ask for the missing document or input, and escalate to the attorney at once. Do not compute, estimate or label any date "protective" on this path. The attorney may set an internal date to chase the gap; enter it only as an **INTERNAL REVIEW TARGET** with who set it, never as a legal or protective deadline, and never choose it for them.
- **Client material stays out of this repository.** A completed checklist holds matter facts. Fill it in the matter's own system (Clio or the matter folder), never here or in shared notes (client-privileged class: section 4 of `foundation/AUTHORIZATION.md` in the WeaverSkills repository, a repository reference that does not travel with an exported package; the rule that applies is the one stated in this bullet).
- **People, not the skill, sign off.** The responsible person and the second reviewer are firm staff named for the matter. The skill can prepare entries and point out gaps; it does not certify or approve a transition. It does not file, serve or send anything addressed to anyone outside the office (a client, opposing counsel, a court, an agency) without the owner's own approval of that specific item; a staff instruction, a delegation, a standing approval or an approval of another item does not count (decision 0038 and section 5 of `foundation/AUTHORIZATION.md` in the WeaverSkills repository, repository references that do not travel with an exported package; the rule that applies is the one stated in this bullet).

## How to use

1. Start with the quick form below for triage; then open the register (section 1) when a matter has more than one live deadline, and keep it current.
2. Work only the section for the stage the matter is in, plus section 13 (authority, trigger and time-computation verification) for each deadline it produces.
3. Before the matter moves to the next stage, complete the transition gate in the last section.
4. Carry every open verification flag into the deadline output as a flag, not a date.

Sections: Consolidated Related-Deadline Register; General Civil Matter Classification and Intake; Complaint, Filing, Summons, and Service Workflow; Responsive Pleadings, Defenses, Counterclaims, and Default; Case Management, Scheduling, and Early Disposition; Discovery, Subpoenas, Experts, and Evidence Preservation; Motions, Summary Judgment, and Hearing Controls; Mediation, Settlement, and Dismissal Controls; Pretrial, Jury, Trial, and Verdict Controls; Judgment, Costs, Fees, and Immediate Compliance Controls; Post-Judgment Motions, Appeals, and Remand; Judgment Enforcement, Collection, and Satisfaction; General Civil Authority, Trigger, and Time-Computation Verification; General Civil Verification Flags; Document and Evidence Preservation; Primary Verification, Second Review, and Final Deadline Status; General Civil Stage-Specific Intake Summary; General Civil Stage-Transition Deadline Gate.

## Quick form

A condensed one-pass version for triage and for the file cover sheet. The full checklist below controls; anything the quick form does not mention is still required where the full checklist requires it.

Provenance: source-reported. Taken from an owner-supplied Word workbook, "Weaver Georgia Domestic Relations and General Civil Checklists, Appendices P and Q" (generated with python-docx, revision date 2026-12-10), which condenses the same Lexis response. Changes on carrying it here: the cover table (addressee, edition) is left out; repeated blank register rows are cut to one; one case citation in the control rules is left out; and one Federal Rules label is flagged. Some workbook items go beyond the Lexis text (for example SCRA and Rule 56(f) references); like the rest of this file, they are checks to run, not verified statements of Georgia law.

Workbook control rules (carried as written, source-reported):

1. No automatic reliance: no period, trigger, extension, tolling event, or remedy is treated as verified solely because it appears in a form, prior matter, docket entry, calendar entry, or informal communication.
2. Unverified period rule: where the controlling period has not been verified from authority effective on the legally relevant date, record "Verification required before calculation," calendar the earliest reasonably possible protective deadline, and escalate before expiration.
3. Georgia appellate and citation standards: verify primary-source existence and proposition-level support (the workbook cites Ga. Sup. Ct. R. 7 and a 2026 Supreme Court of Georgia case; the case citation is not carried here), distinguish binding precedent from physical precedent under Ga. Ct. App. R. 33.2 and Rule 33.3, and verify direct and cross-appeal triggers under O.C.G.A. §§ 5-6-37 and 5-6-38. Citation work follows `ga-research-standards`.

Reading rule 2 here: its "earliest reasonably possible protective deadline" means the earliest date that path 2 or path 3 under "Where each date comes from" (Provenance and limits) supports. Where no date is supported (path 4), the legal date stays UNKNOWN, the item is escalated at once, and only an attorney-set INTERNAL REVIEW TARGET may be entered.

#### Q.0 Matter Control Header

| Field | Entry | Field | Entry |
|---|---|---|---|
| Matter Name | [MATTER NAME] | Court & County | [COURT NAME  \|  COUNTY] |
| Case Number | [CASE NUMBER] | Assigned Judge | [JUDGE NAME] |
| Primary Responsible Person | [NAME] | Second Reviewer | [NAME] |
| Earliest Open Legal Deadline | [DATE AND TIME] | Earliest Internal Deadline | [DATE AND TIME] |
| Current Procedural Stage | [CASE STAGE] | Authority Current-Through | Verification pending |

#### Q.1 Consolidated Related-Deadline Register & Dependency Control

| Deadline ID | Stage / Category | Action / Event | Trigger & Date | Governing Period | Earliest Possible | Verified Legal | Internal Target | Related IDs | Owner | Flags / Status |
|---|---|---|---|---|---|---|---|---|---|---|
| CV-001 | [Stage] | [Action] | [Trigger + Date] | Verification required | [Date/Time] | [Date/Time] | [Date/Time] | [IDs/None] | [Name] | [Flags/Status] |

#### Q.2 – Q.12 General Civil Stage-Specific Workflow Controls

**Sec. 2: Classification, Capacity, Forum, Limitations, Repose & Pre-Suit Notices**

- [ ] Classify action (contract/commercial, tort/PI, property/title, construction, employment/restrictive covenant, fiduciary/business, insurance/bad faith, professional liability, declaratory/injunctive relief, garnishment/collection, Magistrate/State/Superior Court).
- [ ] Verify legal capacity, real party in interest, registered agents, and subject-matter/personal/venue jurisdiction (including contractual forum-selection or arbitration clauses).
- [ ] Audit accrual dates, statutes of limitation vs. statutes of repose, tolling/renewal rules, governmental ante-litem notices, exhaustion, professional affidavits, and insurance notice deadlines.

**Sec. 3 – 4: Complaint, Summons, Service Diligence, Responsive Pleadings & Default**

- [ ] Control summons issuance, authorized service methods (individual, entity, registered agent, nonresident, publication), and continuous service diligence where limitation/repose is implicated.
- [ ] Calculate pre-answer motion and answer deadlines from verified service; preserve waivable defenses, affirmative defenses, compulsory counterclaims, crossclaims, third-party impleader, and jury demands.
- [ ] Audit default posture: distinguish procedural default from default judgment, verify cure/opening windows, SCRA affidavits, and unliquidated damages proof hearings.

**Sec. 5 – 6: Case Management, Scheduling Orders, Discovery, ESI Holds & Experts**

- [ ] Decompose scheduling orders into individual deadlines (amendments, joinder, initial disclosures, written discovery, depositions, subpoenas, expert disclosures/rebuttals/challenges, dispositive motions, mediation, trial).
- [ ] Issue litigation holds across custodians, email, messaging, mobile devices, cloud repositories, and third parties; maintain privilege logs, confidentiality redactions, and RFA response controls.

**Sec. 7 – 8: Motions, Summary Judgment, TROs, Mediation & Settlement Offers**

- [ ] Verify summary-judgment filing/response/hearing windows, authenticated record citations, statements of material fact, and Rule 56(f)/continuance affidavits. *(Open question: the workbook says "Rule 56(f)", a Federal Rules label; the attorney confirms the Georgia provision before relying on it.)*
- [ ] Control TRO/interlocutory injunction bonds, service, and expiration dates; track formal statutory/rule settlement offers, mediation authority, general releases, and Settlement Implementation Registers.

**Sec. 9 – 10: Pretrial Order, Trial Controls, Verdict, Judgment, Costs, Fees & Interest**

- [ ] Control consolidated Pretrial Order deadlines, witness/exhibit lists, deposition designations, motions in limine, jury charges, verdict forms, directed verdict motions, and record proffers.
- [ ] Audit entered judgment against verdict/decision; track post-trial motions for costs, attorney fees, sanctions, prejudgment/post-judgment interest, and immediate stay/supersedeas requirements.

**Sec. 11 – 12: Post-Judgment Motions, Appeals (O.C.G.A. §§ 5-6-37, 5-6-38) & Enforcement**

- [ ] Verify finality/certification for partial judgments; track direct appeals, discretionary/interlocutory applications, cross-appeals, transcript/record transmission, stays/supersedeas bonds, and remittitur/remand actions.
- [ ] Control post-judgment discovery, garnishments, levies, property sales, exemptions, foreign-judgment domestication, judgment dormancy/renewal deadlines, and satisfaction/lien releases.

#### Q.13 – Q.18 General Civil Verification Record, Flags & Stage-Transition Gate

| Verification Component | Required Control Entry | Status / Sign-Off |
|---|---|---|
| Sec. 13: Authority & Trigger | Governing Statute/Rule/Contract \| Version Date \| Primary & Alt Triggers \| Computation | [AUTHORITY  \|  TRIGGER  \|  CALCULATION] |
| Sec. 14: Active Flags | Unresolved Flags (Limitation/Repose / Service Diligence / Default / Finality / Appeal / Lien) | [FLAGS OR NONE  \|  ESCALATION] |
| Sec. 15: Preservation & Hold | Litigation Hold Issued \| Custodian Acknowledgments \| ESI/Physical Repository Index | [HOLD DATE  \|  REPOSITORY  \|  VERIFIER] |
| Sec. 16.A & C: Dual Review | Primary Verifier & Independent Second-Reviewer Reproduction Signatures & Dates | [PRIMARY  \|  SECOND REVIEWER  \|  DATES] |
| Sec. 18: Stage-Transition Gate | Intake Reconciled \| Protective Deadlines Active \| Responsible & Second Sign-Off | [AUTHORIZED: YES/NO  \|  SIGNATURES] |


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

- [ ] Every known limitation, filing, service, response, default, discovery, motion, mediation, trial, judgment, post-judgment, appellate, and enforcement deadline has been entered.
- [ ] Anticipated deadlines have been entered and marked provisional.
- [ ] Each deadline has a unique deadline identification number.
- [ ] Legal and internal deadlines are separately recorded.
- [ ] Related, dependent, contingent, alternative, and recurring deadlines are cross-referenced.
- [ ] Disputed or alternative triggers have separate calculations.
- [ ] Client-action and client-authorization deadlines are included.
- [ ] Deadlines arising from summonses, scheduling orders, standing orders, discovery requests, hearing notices, and judgments are included.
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
- [ ] Completion of one action has been checked for resulting response, disclosure, motion, hearing, payment, renewal, or review deadlines.
- [ ] Extensions, stays, amended pleadings, party substitutions, continuances, scheduling-order amendments, and corrected judgments have been checked against all related deadlines.
- [ ] Claims, counterclaims, crossclaims, third-party claims, and separate proceedings are independently controlled.
- [ ] Trial-level, appellate, administrative, bankruptcy, probate, and enforcement matters are separately calendared and cross-referenced where related.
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
- [ ] Register reconciled against summonses, returns of service, notices, and acknowledgments.
- [ ] Register reconciled against scheduling orders, standing orders, hearing notices, and judgments.
- [ ] Register reconciled against discovery requests, responses, supplements, subpoenas, and deposition notices.
- [ ] Register reconciled against motion, mediation, pretrial, and trial materials.
- [ ] Register reconciled against the master calendar and individual verification records.
- [ ] Register reconciled against client, opposing-counsel, insurer, expert, vendor, and case-team communications.
- [ ] Judgment-enforcement, renewal, lien, payment, and satisfaction obligations were reviewed for recurring or contingent deadlines.
- [ ] Discrepancies were corrected or escalated.
- [ ] Upcoming deadlines were communicated to responsible and backup personnel.

- Discrepancies identified: [DETAILS OR NONE]
- Corrective action: [ACTION OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]
- Reconciliation completed: [DATE AND TIME]

## 2. General Civil Matter Classification and Intake

### A. Matter Classification

- Primary claim or proceeding: [CLAIM OR PROCEEDING]
- Secondary claims: [CLAIMS OR NONE]
- Plaintiff or petitioner: [PARTY NAME]
- Defendant or respondent: [PARTY NAME]
- Requested relief: [RELIEF]
- Estimated amount in controversy: [AMOUNT OR UNDETERMINED]
- Jury trial requested: [YES, NO, OR UNDETERMINED]
- Emergency relief requested: [YES OR NO]
- Related proceedings: [PROCEEDINGS OR NONE]

- [ ] Contract or commercial dispute.
- [ ] Tort or personal-injury claim.
- [ ] Property, title, boundary, possession, or nuisance dispute.
- [ ] Construction dispute.
- [ ] Employment or restrictive-covenant dispute.
- [ ] Business-ownership, fiduciary-duty, or dissolution dispute.
- [ ] Insurance-coverage or bad-faith dispute.
- [ ] Professional-liability claim.
- [ ] Fraud, negligent-misrepresentation, or statutory claim.
- [ ] Declaratory-judgment action.
- [ ] Injunction or other equitable relief.
- [ ] Extraordinary-writ proceeding.
- [ ] Administrative or judicial-review proceeding.
- [ ] Garnishment, attachment, foreclosure, execution, or collection matter.
- [ ] Judgment domestication, registration, renewal, or enforcement.
- [ ] Landlord-tenant, dispossessory, or premises matter.
- [ ] Probate-related or trust-related civil dispute.
- [ ] Magistrate-court civil claim.
- [ ] State-court civil action.
- [ ] Superior-court civil action.
- [ ] Other: [CLAIM OR PROCEEDING]

### B. Parties, Capacity, and Representation

| Party or entity | Role | Legal status or capacity | Principal address | Registered agent or service contact | Counsel | Status issue |
|---|---|---|---|---|---|---|
| [NAME] | [ROLE] | [STATUS OR CAPACITY] | [ADDRESS] | [NAME AND ADDRESS] | [NAME OR NONE] | [ISSUE OR NONE] |

- [ ] Full legal names, trade names, aliases, and former names are confirmed.
- [ ] Entity formation, existence, registration, merger, dissolution, and principal-office information are confirmed where material.
- [ ] Individual, representative, fiduciary, official, corporate, partnership, trust, estate, governmental, and insurer capacities are distinguished.
- [ ] Minors, incapacitated persons, estates, trusts, receiverships, and bankruptcy estates have been identified.
- [ ] Authority of a representative, officer, member, partner, trustee, executor, administrator, guardian, or agent has been verified.
- [ ] Necessary, indispensable, nominal, unknown, and fictitious parties have been evaluated.
- [ ] Real-party-in-interest issues have been reviewed.
- [ ] Misnomer and mistaken-party risks have been identified.
- [ ] Indemnity, insurance, subrogation, assignment, lien, and contribution interests have been identified.
- [ ] Each represented party’s counsel and service information are current.
- [ ] Interpreter, accommodation, accessibility, and remote-participation needs are documented.

### C. Jurisdiction, Venue, and Forum
- [ ] Subject-matter jurisdiction has been verified.
- [ ] Personal jurisdiction over each defendant or respondent has been analyzed.
- [ ] Venue has been verified separately for each claim and party.
- [ ] The proper Georgia court and county have been identified.
- [ ] Amount-in-controversy or other forum limits have been evaluated where applicable.
- [ ] Exclusive and concurrent jurisdiction have been distinguished.
- [ ] Contractual forum-selection, venue, arbitration, mediation, notice, and choice-of-law provisions have been obtained and reviewed.
- [ ] Governmental, administrative, probate, bankruptcy, or other specialized jurisdiction has been evaluated.
- [ ] Removal, remand, transfer, consolidation, and forum-non-conveniens issues have been identified where implicated.
- [ ] A pending action involving the same transaction, property, or parties has been investigated.
- [ ] Prior judgments, settlements, releases, and adjudications have been obtained.
- [ ] Claim-preclusion, issue-preclusion, abatement, and election-of-remedies issues have been identified for verification.
- [ ] Jurisdiction and venue will be rechecked after amendment, substitution, transfer, dismissal, or addition of a party or claim.

- Jurisdiction determination: [DETERMINATION]
- Venue determination: [DETERMINATION]
- Forum-selection or arbitration issue: [ISSUE OR NONE]
- Related-action issue: [ISSUE OR NONE]
- Protective action: [ACTION OR NONE]

### D. Limitation, Repose, Notice, and Pre-Suit Requirements

| Claim or defense | Accrual or trigger event | Potential limitation or repose period | Pre-suit notice or demand | Earliest possible expiration | Verification status | Deadline ID |
|---|---|---|---|---|---|---|
| [CLAIM OR DEFENSE] | [EVENT AND DATE] | [PERIOD OR VERIFICATION REQUIRED] | [REQUIREMENT OR NONE] | [DATE AND TIME] | [STATUS] | [DEADLINE ID] |

- [ ] Each potential cause of action has a separate accrual analysis.
- [ ] Statutes of limitation and statutes of repose have been distinguished.
- [ ] Discovery, continuing-conduct, renewal, tolling, minority, incapacity, fraud, absence, and other asserted modifiers have been separately verified.
- [ ] Contractual limitation, notice, claim-presentation, cure, audit, and dispute-resolution provisions have been reviewed.
- [ ] Governmental or administrative ante-litem, exhaustion, claim, appeal, or notice requirements have been evaluated where applicable.
- [ ] Professional-affidavit, certificate, verification, demand, or other pre-suit requirements have been identified.
- [ ] The effect of dismissal, voluntary dismissal, prior filing, renewal, transfer, or defective service has been separately analyzed.
- [ ] Counterclaim, recoupment, setoff, contribution, indemnity, and third-party-claim timing has been evaluated.
- [ ] Every disputed accrual or tolling theory has a separate protective calculation.
- [ ] The earliest reasonably possible expiration controls pending verification.
- [ ] Pre-suit compliance documents and proof of transmission or receipt are preserved.
- [ ] Filing and service are not treated as interchangeable for limitation purposes without verified authority.

### E. Insurance, Indemnity, and Third-Party Interests
- [ ] Potential liability, property, professional, employment, excess, umbrella, or other insurance coverage has been identified.
- [ ] Notice-of-claim, notice-of-suit, cooperation, consent, proof-of-loss, and coverage-litigation deadlines have been identified.
- [ ] Policies, endorsements, reservations of rights, coverage positions, and claim correspondence have been preserved.
- [ ] Defense, indemnity, additional-insured, subrogation, and allocation issues have been evaluated.
- [ ] Contractual indemnity, defense, hold-harmless, and additional-insured provisions have been obtained.
- [ ] Insurer, lienholder, subrogee, assignee, creditor, and other third-party rights are reflected in settlement and judgment planning.
- [ ] No insurer or indemnitor deadline has been assumed to replace a court deadline.
- [ ] Coverage and merits communications remain separately controlled where appropriate.

### F. Preservation and Immediate-Relief Screening
- [ ] Evidence at risk of destruction, alteration, overwrite, transfer, dissipation, or loss has been identified.
- [ ] Litigation-hold instructions have been issued where appropriate.
- [ ] Third-party preservation requests have been considered.
- [ ] Property inspection, scene inspection, testing, sampling, or expert access has been evaluated.
- [ ] Emergency temporary restraining, injunctive, receivership, attachment, possession, or preservation relief has been evaluated.
- [ ] Bond, security, notice, service, evidentiary, and hearing requirements for emergency relief remain verification-required until confirmed.
- [ ] Potential asset transfer, fraudulent conveyance, concealment, waste, or insolvency concerns have been documented.
- [ ] Confidentiality, trade-secret, privacy, privilege, and protective-order needs have been identified.
- [ ] Immediate protective deadlines are entered in the consolidated register.

## 3. Complaint, Filing, Summons, and Service Workflow

### A. Pre-Filing Complaint Controls
- [ ] Client identity, capacity, and authority to proceed have been confirmed.
- [ ] Conflicts review has been completed.
- [ ] Factual chronology and requested relief have been documented.
- [ ] Each claim and remedy has been separately identified.
- [ ] Each defendant’s correct legal identity and capacity have been verified.
- [ ] Jurisdiction and venue facts have been confirmed.
- [ ] Limitation, repose, pre-suit notice, demand, exhaustion, and affidavit requirements have been reviewed.
- [ ] Conditions precedent and contractual dispute-resolution procedures have been evaluated.
- [ ] Compulsory arbitration, appraisal, mediation, or administrative-review provisions have been identified.
- [ ] Necessary and indispensable parties have been evaluated.
- [ ] Standing and real-party-in-interest issues have been reviewed.
- [ ] Damages categories, equitable relief, declaratory relief, attorney fees, expenses, interest, costs, punitive relief, and other requested remedies have been separately evaluated.
- [ ] Jury-demand requirements and strategy have been evaluated.
- [ ] Emergency and provisional relief has been evaluated.
- [ ] Confidential information and protected identifiers have been redacted or separately handled.
- [ ] Preservation measures and immediate third-party notices have been completed or assigned.
- [ ] Filing fees, service costs, and indigency procedures have been addressed.

### B. Complaint and Filing Controls

- Complaint or petition: [DOCUMENT TITLE]
- Filing date and time: [DATE AND TIME]
- Court and county: [COURT NAME AND COUNTY]
- Case number: [CASE NUMBER]
- Assigned judge: [JUDGE NAME]
- Clerk acceptance confirmed: [YES OR NO]

- [ ] The caption identifies the correct court, county, parties, and capacities.
- [ ] Jurisdictional allegations are supported by verified facts.
- [ ] Venue allegations are supported by verified facts.
- [ ] Each count identifies the party asserting it and the party against whom it is asserted.
- [ ] The factual allegations support each requested claim without incorporating inconsistent allegations unintentionally.
- [ ] Conditions precedent are addressed as required.
- [ ] Each requested remedy appears in the appropriate count and demand for relief.
- [ ] Jury demand is included or separately filed where authorized and intended.
- [ ] Required verifications, affidavits, exhibits, certificates, civil cover materials, and proposed orders are included.
- [ ] Summonses and service copies are prepared for each defendant.
- [ ] Filing method, clerk cutoff, and electronic-filing requirements have been verified.
- [ ] Filing receipt and the accepted version have been preserved.
- [ ] The docket entry, case number, assigned judge, and summons issuance have been checked.
- [ ] The filing was reviewed for resulting service, response, disclosure, scheduling, and hearing deadlines.
- [ ] Every resulting deadline was entered in the consolidated register.

### C. Summons and Service-Control Register

| Defendant or recipient | Documents to be served | Authorized method | Service address | Service initiated | Service completed | Proof filed | Response trigger | Status |
|---|---|---|---|---|---|---|---|---|
| [NAME] | [DOCUMENTS] | [METHOD] | [ADDRESS] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [TRIGGER] | [STATUS] |

- [ ] Each defendant and other person requiring formal service has been identified.
- [ ] Summons issuance and validity have been confirmed.
- [ ] Service and notice have been analyzed separately.
- [ ] The authorized service method has been verified for each recipient and capacity.
- [ ] Individual, entity, partnership, governmental, minor, incapacitated-person, estate, trust, nonresident, and substituted-service requirements are distinguished.
- [ ] Registered-agent and business-address information is current.
- [ ] The process server or serving official is authorized.
- [ ] Service instructions identify the correct person, documents, address, and deadline sensitivity.
- [ ] Service attempts are monitored and documented.
- [ ] Diligence is documented where service is delayed, unsuccessful, avoided, or disputed.
- [ ] Waiver, acknowledgment, or acceptance of service satisfies verified requirements and is signed by an authorized person.
- [ ] Publication, substituted service, or alternative service has not been used without verified authority and required approval.
- [ ] Service outside Georgia has been separately evaluated.
- [ ] Proof of service has been obtained, reviewed, and filed.
- [ ] Service date, time, method, recipient, and return are consistent.
- [ ] Defective or disputed service was escalated immediately.
- [ ] Service on counsel has not been substituted for service on a party unless authorized.
- [ ] Amended pleadings, supplemental pleadings, injunction materials, subpoenas, and post-judgment process have separate service controls.
- [ ] Every service event has been checked for resulting response, removal, default, hearing, or other deadlines.

### D. Service-Diligence and Limitation Controls

- Filing date: [DATE AND TIME]
- First service attempt: [DATE AND TIME]
- Successful service: [DATE AND TIME OR PENDING]
- Limitation or repose concern: [YES OR NO]
- Next service review: [DATE AND TIME]

- [ ] The relationship among filing, service, limitation, repose, renewal, and diligence has been identified for authority verification.
- [ ] Service was initiated promptly.
- [ ] Failed attempts generated immediate follow-up instructions.
- [ ] Address searches and alternative locations are documented.
- [ ] Delays attributable to the client, counsel, clerk, process server, defendant, or third party are recorded.
- [ ] Corrective service, alias process, amendment, extension, or other relief has been evaluated without assuming availability.
- [ ] Service diligence is reviewed at recurring intervals until completion.
- [ ] The earliest protective limitation-related deadline remains active.
- [ ] A second reviewer has independently checked any service delay that could affect claim viability.
- [ ] Proof supporting diligence is preserved.

### E. Amendment, Joinder, Substitution, and Relation-Back Controls
- [ ] Amendment as of right and amendment by leave have been distinguished.
- [ ] Addition, dismissal, substitution, correction, or redesignation of a party has been evaluated.
- [ ] Misnomer and mistaken-party issues have been separately analyzed.
- [ ] Capacity, death, incompetency, transfer of interest, assignment, merger, or succession events have been identified.
- [ ] Joinder of claims, parties, crossclaims, counterclaims, and third-party claims has been evaluated.
- [ ] Relation-back requirements and limitation consequences remain verification-required until confirmed.
- [ ] Required motions, notices, consents, orders, summonses, and service are separately calendared.
- [ ] The amended pleading is compared with the operative pleading for changed claims, parties, damages, and relief.
- [ ] Every amendment is checked for new response, discovery, motion, scheduling, and trial deadlines.
- [ ] A proposed amendment has not been treated as operative before filing and any required approval.
- [ ] Superseded pleadings remain preserved and clearly identified.

## 4. Responsive Pleadings, Defenses, Counterclaims, and Default

### A. Response-Deadline Intake

- Defendant or responding party: [PARTY NAME]
- Document served: [DOCUMENT TITLE]
- Service date and time: [DATE AND TIME]
- Service method: [METHOD]
- Governing response period: [VERIFICATION REQUIRED BEFORE CALCULATION OR VERIFIED PERIOD]
- Earliest possible response deadline: [DATE AND TIME]
- Verified response deadline: [DATE AND TIME OR UNVERIFIED]
- Internal deadline: [DATE AND TIME]

- [ ] The operative pleading and all attachments have been obtained.
- [ ] Service date, method, recipient, and proof have been independently verified.
- [ ] The response period has been verified from authority effective on the relevant date.
- [ ] Different response periods potentially applicable to particular parties, methods, amendments, or proceedings have been evaluated.
- [ ] Removal, transfer, arbitration, administrative, or other forum deadlines have been separately identified.
- [ ] Pre-answer motion and answer deadlines have been separately controlled.
- [ ] The effect of any pre-answer motion on the answer deadline has been verified.
- [ ] Extension requests, stipulations, and orders have not been treated as effective without verified authority.
- [ ] The earliest reasonably possible deadline remains calendared until the trigger and period are confirmed.
- [ ] Client and insurer reporting deadlines are entered separately.

### B. Answer and Defense Controls
- [ ] Each allegation is admitted, denied, or addressed as permitted.
- [ ] Jurisdiction, venue, process, service, capacity, standing, and real-party-in-interest defenses have been evaluated.
- [ ] Failure-to-state-a-claim and other pleading defenses have been evaluated.
- [ ] Arbitration, forum-selection, limitation, repose, waiver, release, settlement, payment, accord and satisfaction, estoppel, laches, preclusion, immunity, and other defenses have been evaluated where supported.
- [ ] Affirmative defenses are pleaded with appropriate factual and legal specificity.
- [ ] Defenses subject to waiver or forfeiture are identified and preserved.
- [ ] Partial defenses and claim-specific defenses are matched to the appropriate counts.
- [ ] Damages, causation, mitigation, apportionment, setoff, recoupment, contribution, and indemnity issues have been evaluated.
- [ ] Jury demand has been evaluated and timely asserted where intended.
- [ ] Required verifications, affidavits, exhibits, and certificates are included.
- [ ] The answer was filed before the verified cutoff.
- [ ] Filing acceptance and accurate docketing were confirmed.
- [ ] Required service was completed.
- [ ] The answer was checked for resulting discovery, scheduling, and other deadlines.

### C. Counterclaim, Crossclaim, and Third-Party Practice
- [ ] Compulsory and permissive counterclaims have been separately evaluated.
- [ ] Counterclaim accrual, limitation, repose, recoupment, setoff, and relation-back issues have been reviewed.
- [ ] Crossclaims among existing parties have been evaluated.
- [ ] Third-party claims for indemnity, contribution, subrogation, or other derivative liability have been evaluated.
- [ ] The required procedure and timing for impleader or joinder have been verified.
- [ ] Personal jurisdiction, venue, process, and service over added parties have been evaluated.
- [ ] Summonses and service documents are prepared for newly added parties.
- [ ] Responsive deadlines created by counterclaims, crossclaims, or third-party claims are entered.
- [ ] Addition of claims or parties has been checked for removal, transfer, discovery, scheduling, mediation, and trial consequences.
- [ ] Claims against governmental, foreign, dissolved, bankrupt, or protected parties have been separately reviewed.
- [ ] The effect of settlement or dismissal of the primary claim on derivative claims has been considered.

### D. Default-Control Register

| Defendant | Service completed | Response deadline | Appearance or filing status | Default status | Cure or opening issue | Hearing or proof required | Deadline ID |
|---|---|---|---|---|---|---|---|
| [NAME] | [DATE AND TIME] | [DATE AND TIME] | [STATUS] | [STATUS] | [ISSUE] | [REQUIREMENT] | [DEADLINE ID] |

- [ ] Service and proof of service were independently reverified before default analysis.
- [ ] The response period and time-computation method were independently reproduced.
- [ ] All answers, appearances, motions, extensions, stipulations, removals, transfers, stays, and bankruptcy filings were checked.
- [ ] The distinction among failure to answer, procedural default, entry of default, default judgment, and final judgment has been maintained.
- [ ] Any cure, opening, or relief-from-default procedure and deadline has been separately verified.
- [ ] The effect of a late answer, payment, appearance, or attempted cure has been evaluated.
- [ ] Required notices, hearings, affidavits, military-status materials, and evidentiary submissions have been identified.
- [ ] Liquidated and unliquidated damages have been distinguished for proof planning.
- [ ] Entitlement to equitable, punitive, declaratory, injunctive, fee, interest, and other relief is not treated as automatic.
- [ ] Requested default relief does not exceed or materially differ from the operative pleading without verified authority.
- [ ] Claims involving multiple defendants or derivative liability have been checked for inconsistent-judgment risks.
- [ ] A proposed default judgment has been reviewed for finality, enforceability, and appellate consequences.
- [ ] Entry or denial of default relief has been checked for resulting motion and appeal deadlines.

### E. Responsive-Pleading Transition Gate
- [ ] Service and response triggers are verified.
- [ ] Answers and threshold motions have been filed, served, and accepted.
- [ ] Waivable defenses are preserved.
- [ ] Counterclaims, crossclaims, third-party claims, and jury demands are controlled.
- [ ] Default status has been independently reviewed for each defendant.
- [ ] Newly added claims and parties have summons and service controls.
- [ ] Pleadings define the current claims, defenses, parties, and relief.
- [ ] Discovery, scheduling, mediation, and motion deadlines resulting from joinder of issue are entered.
- [ ] Unresolved jurisdiction, venue, arbitration, service, and default issues remain flagged.
- [ ] Required second review has been completed or assigned.

## 5. Case Management, Scheduling, and Early Disposition

### A. Case-Management Intake

- Case-management order entered: [DATE AND TIME OR NONE]
- Scheduling conference: [DATE AND TIME OR NOT SET]
- Discovery close: [DATE AND TIME OR UNVERIFIED]
- Mediation deadline: [DATE AND TIME OR UNVERIFIED]
- Motion deadline: [DATE AND TIME OR UNVERIFIED]
- Pretrial conference: [DATE AND TIME OR NOT SET]
- Trial period or date: [DATE AND TIME OR NOT SET]

- [ ] Statewide rules, local rules, standing orders, assigned-judge procedures, and case-specific orders have been reviewed.
- [ ] Initial conference, status report, case-management statement, and proposed-order obligations have been identified.
- [ ] Parties, claims, defenses, damages, insurance, discovery, electronically stored information, experts, mediation, motions, and trial estimates have been addressed.
- [ ] Dates in the scheduling order are entered individually rather than as a single calendar event.
- [ ] Discovery completion is distinguished from service, response, deposition, subpoena-return, expert, and motion deadlines.
- [ ] Amendment and joinder deadlines are separately entered.
- [ ] Expert disclosure, rebuttal, deposition, and challenge deadlines are separately entered.
- [ ] Mediation, settlement-conference, pretrial, exhibit, witness, jury-material, and trial deadlines are separately entered.
- [ ] Any conflict among rules, standing orders, notices, and the scheduling order has been escalated.
- [ ] A proposed schedule has not been treated as effective before entry of an order.
- [ ] Modification requests are filed before the affected deadline where required.
- [ ] An extension or continuance request has not been treated as granted before effective approval.
- [ ] Every scheduling change is checked against all dependent deadlines.

### B. Initial Disclosures and Early Information Exchange
- [ ] Any required initial disclosure, damages computation, document identification, insurance disclosure, witness identification, or case-specific exchange has been identified.
- [ ] The trigger and governing period for each disclosure have been verified.
- [ ] Disclosure obligations are distinguished from formal discovery.
- [ ] Required supporting documents and damage computations have been collected.
- [ ] Privilege, confidentiality, privacy, trade-secret, and protective-order issues are addressed before exchange.
- [ ] Incomplete information is identified and supplemented promptly.
- [ ] Disclosure service and proof are preserved.
- [ ] Reciprocal disclosure and objection deadlines are entered.
- [ ] Failure to disclose is evaluated for motion, evidence, sanction, and trial consequences.
- [ ] Amendments to pleadings or damages theories are checked for disclosure and discovery consequences.

### C. Early Motions and Threshold Issues
- [ ] Motion to dismiss.
- [ ] Motion for more definite statement.
- [ ] Motion to strike.
- [ ] Motion concerning jurisdiction, venue, process, or service.
- [ ] Motion to transfer or stay.
- [ ] Motion to compel arbitration or enforce a forum provision.
- [ ] Motion concerning standing, capacity, or real party in interest.
- [ ] Motion for temporary restraining order or interlocutory relief.
- [ ] Motion for appointment of a receiver or other provisional remedy.
- [ ] Motion to add, substitute, sever, consolidate, or dismiss parties or claims.
- [ ] Motion concerning security, bond, attachment, garnishment, or possession.
- [ ] Other: [MOTION]
- [ ] The motion’s procedural availability and timing have been verified.
- [ ] The effect of filing the motion on responsive-pleading, discovery, hearing, and trial deadlines has been verified.
- [ ] Notice, service, evidentiary, affidavit, transcript, bond, and proposed-order requirements have been identified.
- [ ] Response, reply, hearing, and supplemental-briefing deadlines are entered.
- [ ] The motion is matched to the relief requested and the evidentiary record.
- [ ] Any requested stay is separately sought and has not been assumed.
- [ ] Oral rulings are compared with written orders.
- [ ] Disposition of the motion is checked for amendment, repleading, transfer, dismissal, finality, and appellate consequences.

### D. Temporary Restraining and Interlocutory-Relief Controls

- Relief requested: [RELIEF]
- Application or motion filed: [DATE AND TIME]
- Ex parte relief requested: [YES OR NO]
- Order entered: [DATE AND TIME OR NONE]
- Hearing date: [DATE AND TIME OR NOT SET]
- Expiration or review date: [DATE AND TIME OR UNVERIFIED]

- [ ] The precise property, conduct, right, or status to be protected is identified.
- [ ] Emergency facts and threatened harm are supported by identified evidence.
- [ ] Notice and any basis for proceeding without notice have been separately evaluated.
- [ ] Verification, affidavit, certification, bond, security, and proposed-order requirements are identified.
- [ ] The requested order is specific as to prohibited or required conduct, persons bound, commencement, duration, and service.
- [ ] Service responsibility is assigned and monitored.
- [ ] Hearing, response, discovery, bond, expiration, extension, dissolution, and modification dates are entered.
- [ ] The order is reviewed immediately for scope, duration, enforceability, and compliance.
- [ ] A temporary order is not treated as extended or converted without verified authority and an effective order.
- [ ] Violations are documented and routed to the appropriate enforcement process.
- [ ] Entry, denial, modification, or dissolution is checked for appellate or interlocutory-review consequences.

### E. Case-Management Transition Gate
- [ ] The operative pleadings and parties are identified.
- [ ] Threshold motions and jurisdictional issues are resolved or controlled.
- [ ] The scheduling order has been entered and decomposed into individual deadlines.
- [ ] Disclosure, amendment, joinder, discovery, expert, mediation, motion, pretrial, and trial deadlines are entered.
- [ ] Emergency and provisional orders are calendared for service, hearing, expiration, compliance, and review.
- [ ] The case budget, staffing plan, vendor needs, and client reporting schedule are current.
- [ ] Changes to the schedule have been reconciled across the register and master calendar.
- [ ] Required second review has been completed or assigned.

## 6. Discovery, Subpoenas, Experts, and Evidence Preservation

### A. Discovery Plan and Scope

- Discovery commenced: [DATE AND TIME]
- Discovery plan completed: [DATE]
- Court-ordered discovery close: [DATE AND TIME OR NONE]
- Other potentially applicable close: [DATE AND TIME OR UNVERIFIED]
- Internal substantial-completion deadline: [DATE AND TIME]

- [ ] Claims, defenses, damages, and dispositive issues have been mapped to discovery needs.
- [ ] Interrogatories.
- [ ] Requests for production.
- [ ] Requests for admission.
- [ ] Depositions by oral examination.
- [ ] Depositions upon written questions.
- [ ] Nonparty subpoenas.
- [ ] Entry upon land, inspection, testing, or sampling.
- [ ] Physical or mental examination.
- [ ] Expert discovery.
- [ ] Electronically stored information.
- [ ] Business, financial, employment, medical, governmental, property, insurance, technical, and other third-party records.
- [ ] Other: [DISCOVERY METHOD]
- [ ] Statewide rules, local rules, standing orders, scheduling orders, and case-specific discovery limitations have been reviewed.
- [ ] Scope, proportionality, privilege, work-product, privacy, trade-secret, confidentiality, and burden issues are identified.
- [ ] Numerical, sequencing, timing, and subject-matter limits have been verified.
- [ ] Discovery requests have drafting, review, service, response, and follow-up deadlines.
- [ ] Discovery close is distinguished from the last date to serve discovery and obtain responses.
- [ ] Depositions and subpoena returns are scheduled to permit follow-up discovery.
- [ ] Discovery needed for mediation, summary judgment, expert work, and trial is prioritized.
- [ ] Informal exchange does not replace formal discovery where enforceability or admissibility requires a formal process.
- [ ] Discovery obtained in another matter is used only after confidentiality, protective-order, authorization, and admissibility issues are resolved.
- [ ] New claims, defenses, parties, experts, and documents are checked for additional discovery needs.

### B. Discovery-Request and Response Register

| Discovery set or event | Serving party | Service date and method | Governing response period | Earliest deadline | Verified deadline | Internal deadline | Extension status | Completion status |
|---|---|---|---|---|---|---|---|---|
| [DISCOVERY SET OR EVENT] | [PARTY] | [DATE AND METHOD] | [PERIOD] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [STATUS] | [STATUS] |

- [ ] Service date and method are verified before calculation.
- [ ] Response periods are independently calculated.
- [ ] Requests are reviewed for duplication, ambiguity, scope, privilege, confidentiality, burden, and proportionality.
- [ ] Client collection instructions and preservation reminders were issued promptly.
- [ ] Custodians, devices, systems, accounts, locations, and third-party repositories were identified.
- [ ] Responsive material was collected through documented methods.
- [ ] Objections are specific, timely, and consistent with the production.
- [ ] Privileged and protected materials are separately controlled.
- [ ] Required privilege information has been prepared.
- [ ] Confidential information is redacted or protected as required.
- [ ] Responses identify whether responsive material is being withheld where required.
- [ ] Production matches the written responses and agreed format.
- [ ] Native files, metadata, images, databases, audio, video, and other formats are handled consistently with governing requirements and agreements.
- [ ] Signed verifications are complete where required.
- [ ] Service and proof of service are preserved.
- [ ] Continuing production and supplementation obligations are calendared.
- [ ] Any missed or potentially missed response was escalated immediately.

### C. Discovery Deficiency, Conference, and Motion Controls

- Deficiency identified: [DATE AND TIME]
- Deficiency summary: [SUMMARY]
- Conference or demand sent: [DATE AND TIME]
- Response requested: [DATE AND TIME]
- Motion deadline: [DATE AND TIME OR UNVERIFIED]

- [ ] Each incomplete, evasive, inconsistent, or unsupported response is identified by request.
- [ ] The requested cure is stated specifically.
- [ ] Required consultation, conference, certification, or good-faith effort has been completed and documented.
- [ ] Any court-imposed discovery-dispute procedure has been followed.
- [ ] Motion-to-compel, protective-order, sanctions, and expense procedures have been separately evaluated.
- [ ] The motion is filed sufficiently before discovery close and trial under the verified procedure.
- [ ] Response, reply, hearing, supplemental production, and compliance deadlines are entered.
- [ ] A pending motion has not been assumed to stay discovery or excuse compliance.
- [ ] The written order is reviewed for production scope, privilege treatment, cost allocation, sanctions, and compliance dates.
- [ ] Noncompliance with a discovery order is documented and escalated.
- [ ] Cure or production is verified before the issue is closed.

### D. Requests for Admission
- [ ] Service, response period, and method of computation are independently verified.
- [ ] Each request is separately reviewed for admission, denial, qualification, objection, or inability to respond.
- [ ] The client understands the potential effect of an unanswered or inadequately answered request.
- [ ] Supporting documents and witnesses are checked before response.
- [ ] Signed verification or other execution requirement is completed where applicable.
- [ ] Any deemed-admission risk is escalated immediately.
- [ ] Withdrawal, amendment, or relief procedures are evaluated without assuming availability.
- [ ] Admissions are incorporated into motion, pretrial, and trial planning.
- [ ] Opposing-party admissions are checked for completeness, enforceability, and evidentiary use.

### E. Depositions

| Deponent | Role | Notice served | Deposition date | Document request deadline | Objection or protection deadline | Transcript status | Follow-up deadline |
|---|---|---|---|---|---|---|---|
| [NAME] | [ROLE] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [STATUS] | [DATE AND TIME] |

- [ ] Deponent identity, capacity, location, and representation status are confirmed.
- [ ] Notice period, place, method, remote procedure, and recording method have been verified.
- [ ] Organizational testimony topics are clear, supportable, and timely served where applicable.
- [ ] Document requests accompanying the notice have separate response controls.
- [ ] Subpoena issuance, service, witness fee, and geographic limitations are verified where required.
- [ ] Interpreter, accessibility, security, confidentiality, and technology needs are arranged.
- [ ] Preparation materials, outlines, exhibits, prior statements, and key documents are complete.
- [ ] Privilege and instruction-not-to-answer issues have been evaluated.
- [ ] Nonappearance, incomplete testimony, suspension, continuation, and motion practice are documented.
- [ ] Transcript ordering, review, correction, signature, certification, confidentiality, and filing issues are calendared.
- [ ] Testimony is checked for admissions, impeachment, supplementation, expert, dispositive-motion, and trial consequences.

### F. Nonparty Subpoenas
- [ ] The issuing court and authorized signer have been verified.
- [ ] The subpoena is directed to the correct person or entity.
- [ ] Service method, witness fee, production date, and place of compliance have been verified.
- [ ] Notice to other parties and any pre-service procedure have been verified.
- [ ] Geographic, burden, confidentiality, privilege, privacy, trade-secret, and protected-record issues have been evaluated.
- [ ] Objection, motion-to-quash, protective-order, and compliance deadlines are calendared.
- [ ] Medical, educational, banking, employment, governmental, telecommunications, or other protected records receive separate review.
- [ ] Production authenticity and custodian certification needs are identified.
- [ ] Deficient, incomplete, or noncompliant production is followed promptly.
- [ ] Enforcement is pursued only in the proper forum and through verified procedure.
- [ ] Produced records are reviewed for follow-up discovery and preservation needs.

### G. Experts and Specialized Evidence

| Expert | Field | Retention date | Disclosure or report deadline | Rebuttal deadline | Deposition deadline | Challenge deadline | Trial availability |
|---|---|---|---|---|---|---|---|
| [NAME] | [FIELD] | [DATE] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [STATUS] |

- [ ] The need for consulting, testifying, rebuttal, valuation, medical, technical, damages, or other experts has been evaluated.
- [ ] Retention terms, conflicts, confidentiality, scope, compensation, and communication protocol are documented.
- [ ] Qualifications, opinions, factual bases, methods, assumptions, reliance materials, publications, testimony history, and other required disclosures are collected.
- [ ] Inspection, testing, sampling, examination, and preservation procedures are scheduled.
- [ ] Destructive testing or alteration of evidence is not undertaken without appropriate notice, agreement, or authorization.
- [ ] Expert disclosure, report, supplementation, rebuttal, deposition, motion, hearing, and trial deadlines are separately entered.
- [ ] Opposing expert disclosures are reviewed immediately for rebuttal and challenge needs.
- [ ] Expert challenges are supported by the required record and filed under the verified schedule.
- [ ] Trial availability, subpoena needs, demonstratives, and examination outlines are confirmed.
- [ ] Consulting-expert confidentiality and work-product issues are maintained.

### H. Electronically Stored Information and Preservation
- [ ] Relevant custodians, systems, devices, applications, accounts, databases, cloud repositories, backup sources, and third parties have been identified.
- [ ] Litigation holds identify subject matter, custodians, date ranges, data sources, suspension of deletion, and reporting obligations.
- [ ] Automatic deletion, overwrite, retention limits, device replacement, employee departure, system migration, and account closure risks are addressed.
- [ ] Collection preserves authenticity, metadata, context, attachments, families, and other material information.
- [ ] Search terms, filters, technology-assisted methods, deduplication, date ranges, and sampling procedures are documented where used.
- [ ] Production format, metadata fields, load files, redactions, confidentiality designations, and inaccessible-source issues are addressed.
- [ ] Privilege screening, quality control, clawback, and inadvertent-production procedures are documented.
- [ ] Relevant physical evidence, paper records, photographs, recordings, and inspection conditions are also preserved.
- [ ] Third-party preservation requests and renewals are tracked.
- [ ] Loss, deletion, alteration, corruption, or inability to access evidence is escalated immediately.
- [ ] Preservation obligations are reviewed after amendments, new claims, new defenses, expert work, discovery responses, and trial settings.
- [ ] Responsibility transfers include a preservation index and acknowledgment.

### I. Discovery-to-Motion or Trial Transition Gate
- [ ] All material written discovery has been served with sufficient time for response and follow-up.
- [ ] Responses, productions, verifications, and privilege materials are complete or deficiencies are controlled.
- [ ] Depositions, subpoenas, inspections, examinations, and expert discovery are complete or assigned.
- [ ] Supplementation duties remain calendared.
- [ ] Discovery disputes and compliance orders have assigned deadlines.
- [ ] Evidence needed for summary judgment, mediation, pretrial, and trial is identified and admissibility issues are evaluated.
- [ ] Preservation obligations remain active.
- [ ] Discovery close and all dependent deadlines have been reconciled.
- [ ] Required second review has been completed or assigned.

## 7. Motions, Summary Judgment, and Hearing Controls

### A. Motion-Control Register

| Motion | Filing party | Filing deadline | Filing date | Response deadline | Reply deadline | Hearing date | Disposition date | Related deadline IDs |
|---|---|---|---|---|---|---|---|---|
| [MOTION] | [PARTY] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DATE AND TIME] | [DEADLINE IDS] |

- [ ] Motion classification and procedural basis are verified.
- [ ] Filing, service, response, reply, hearing, and proposed-order requirements are separately entered.
- [ ] Supporting affidavit, declaration, deposition, exhibit, authentication, transcript, certification, and statement requirements are identified.
- [ ] Page limits, formatting, courtesy-copy, chamber-copy, and electronic-submission procedures are verified.
- [ ] A hearing request or notice is filed where required.
- [ ] Oral argument has not been assumed.
- [ ] A pending motion has not been assumed to stay another deadline.
- [ ] Extensions are requested before expiration and are not treated as granted before approval.
- [ ] Every motion disposition is checked for amendment, discovery, trial, finality, and appellate effects.
- [ ] Reserved or deferred rulings have follow-up deadlines.

### B. Summary-Judgment Intake and Timing

- Motion contemplated by: [PARTY]
- Scheduling-order deadline: [DATE AND TIME OR NONE]
- Other potentially applicable deadline: [DATE AND TIME OR UNVERIFIED]
- Response deadline: [DATE AND TIME OR UNVERIFIED]
- Hearing date: [DATE AND TIME OR NOT SET]

- [ ] The motion deadline has been verified under all potentially controlling authorities and orders.
- [ ] The relationship between filing, service, response, hearing, discovery close, and trial has been analyzed.
- [ ] The claims, defenses, elements, and burdens addressed by the motion are charted separately.
- [ ] Each asserted material fact has identified supporting evidence.
- [ ] Record materials are authenticated and cited accurately within the filing.
- [ ] Affidavit or declaration testimony is based on an adequate foundation.
- [ ] Deposition excerpts are complete enough to avoid distortion.
- [ ] Admissions, stipulations, interrogatory answers, business records, expert evidence, and other materials are organized.
- [ ] Evidentiary objections and motions to strike or exclude have separate deadlines.
- [ ] Additional discovery needed to oppose or support the motion is identified before the response deadline.
- [ ] Partial summary judgment and complete disposition are distinguished.
- [ ] The proposed order identifies the precise claims, defenses, parties, or issues to be adjudicated.
- [ ] The disposition is checked for finality, certification, remaining issues, and appellate consequences.

### C. Motion Response and Opposition Controls
- [ ] Service and trigger dates are verified.
- [ ] The governing response period and computation method are independently reproduced.
- [ ] The motion, supporting brief, exhibits, affidavits, and cited record are complete.
- [ ] Threshold defects in jurisdiction, service, timing, format, evidence, or requested relief are identified.
- [ ] Each argument is assigned to responsible personnel.
- [ ] Factual disputes and evidentiary support are charted.
- [ ] Counter-affidavits, depositions, declarations, expert materials, and authenticated exhibits are obtained.
- [ ] Additional discovery, continuance, extension, or protective relief is sought through verified procedures where necessary.
- [ ] A response has not been delayed based on an ungranted extension request.
- [ ] Filing acceptance and service are confirmed.
- [ ] Reply, surreply, hearing, and supplemental-authority procedures are separately controlled.

### D. Evidentiary, Exclusion, and Pretrial Motions
- [ ] Motions concerning admissibility, privilege, experts, spoliation, sanctions, prior acts, impeachment, demonstratives, or other evidentiary issues have been identified.
- [ ] Motion-in-limine and dispositive-motion procedures are distinguished.
- [ ] Filing deadlines arising from scheduling orders, pretrial orders, local procedures, or trial notices are verified.
- [ ] Required evidentiary foundations, proffers, transcripts, expert materials, and exhibits are assembled.
- [ ] Response, hearing, and ruling deadlines are entered.
- [ ] A preliminary ruling is not treated as final without reviewing the written order and trial record.
- [ ] Excluded evidence requiring preservation is addressed through an authorized procedure.
- [ ] Evidentiary rulings are incorporated into witness, exhibit, and trial plans.

### E. Hearing Preparation and Disposition

- Hearing: [HEARING TYPE]
- Date and time: [DATE AND TIME]
- Location or appearance method: [LOCATION OR METHOD]
- Estimated duration: [TIME]
- Proposed order due: [DATE AND TIME OR UNVERIFIED]

- [ ] Notice is sufficient and service is complete.
- [ ] Client and witness attendance requirements are confirmed.
- [ ] Interpreter, accommodation, security, technology, and remote-appearance needs are arranged.
- [ ] Witnesses, exhibits, authorities, demonstratives, and examination outlines are complete.
- [ ] Court-reporter arrangements and transcript needs are addressed.
- [ ] Pending procedural objections are prepared.
- [ ] The hearing record reflects objections, proffers, stipulations, waivers, and reserved issues.
- [ ] Oral rulings are documented and compared with the written order.
- [ ] Supplemental briefing, proposed findings, proposed orders, compliance, and review deadlines are entered.
- [ ] The order is checked for finality, appealability, stay, enforcement, and effects on the remaining schedule.

### F. Motion-to-Trial Transition Gate
- [ ] All dispositive and evidentiary motions are filed, resolved, or controlled.
- [ ] Remaining claims, defenses, parties, and issues are identified.
- [ ] Orders narrowing the case are reflected in the trial issue matrix.
- [ ] Discovery and expert consequences of motion rulings are addressed.
- [ ] Reconsideration, certification, interlocutory-review, and stay issues are evaluated.
- [ ] Pretrial, mediation, and trial deadlines are reconciled.
- [ ] Required second review has been completed or assigned.

## 8. Mediation, Settlement, and Dismissal Controls

### A. Mediation and Settlement-Conference Preparation

- Mediation or conference ordered: [DATE]
- Neutral: [NAME]
- Date and time: [DATE AND TIME]
- Submission deadline: [DATE AND TIME OR UNVERIFIED]
- Attendance requirements: [REQUIREMENTS]
- Settlement-authority requirements: [REQUIREMENTS]

- [ ] Court order, local requirements, neutral instructions, and confidentiality provisions have been reviewed.
- [ ] Attendance, authority, fee, cancellation, submission, exchange, and reporting obligations are calendared.
- [ ] Parties, insurers, lienholders, indemnitors, representatives, and other necessary decision-makers are identified.
- [ ] Discovery needed for informed negotiation has been completed or prioritized.
- [ ] Liability, damages, defenses, fees, costs, interest, collectability, insurance, liens, and nonmonetary relief are evaluated.
- [ ] Settlement positions, ranges, authority, alternatives, and client objectives are documented.
- [ ] Tax, regulatory, licensing, confidentiality, publicity, employment, property, and third-party consequences requiring verification are identified.
- [ ] Accessibility, interpreter, security, and remote-participation needs are addressed.
- [ ] Mediation communications are not filed or disclosed contrary to governing restrictions.
- [ ] Unresolved issues after mediation are assigned motion or trial-preparation deadlines.

### B. Settlement Agreement Controls
- [ ] Correct parties, capacities, case numbers, and related matters are identified.
- [ ] The agreement identifies all claims, defenses, counterclaims, liens, and proceedings intended to be resolved.
- [ ] Released persons, entities, claims, periods, and conduct are defined with precision.
- [ ] Claims and rights not intended to be released are expressly reserved.
- [ ] Payment amount, method, recipient, due date, conditions, allocation, and proof are specified.
- [ ] Installment, escrow, security, guaranty, confession, consent-judgment, or other performance protections are evaluated where intended.
- [ ] Nonmonetary obligations identify responsible persons, acts, standards, locations, and deadlines.
- [ ] Confidentiality, nondisparagement, publicity, return or destruction of information, and permitted-disclosure provisions are complete where included.
- [ ] Tax characterization and reporting language has been reviewed for the intended effect.
- [ ] Liens, subrogation, reimbursement, indemnity, and third-party approval issues are addressed.
- [ ] Attorney fees, costs, interest, enforcement, cure, default, and dispute-resolution provisions are specific.
- [ ] Dismissal, consent judgment, satisfaction, release, and filing obligations are assigned.
- [ ] No obligation depends on an undefined date, event, amount, approval, or third-party action without a fallback procedure.
- [ ] Voluntariness, capacity, authority, and informed client approval are documented.
- [ ] Signatures, notarization, court approval, confidentiality, sealing, and filing requirements are verified.
- [ ] Settlement is not treated as complete solely because material terms were discussed.
- [ ] The agreement is checked against all prior offers, term sheets, oral statements, and court announcements for inconsistency.

### C. Offer, Acceptance, and Statutory or Rule-Based Settlement Procedures
- [ ] Formal and informal settlement communications are distinguished.
- [ ] Any offer carrying fee, cost, interest, sanction, judgment, or other procedural consequences is separately classified.
- [ ] The authority, content, service, acceptance, withdrawal, rejection, expiration, and filing requirements are verified.
- [ ] The offer period is independently calculated from the verified service event.
- [ ] Settlement negotiations do not suspend another deadline unless verified.
- [ ] Client authority to make, reject, accept, withdraw, or counter the offer is documented.
- [ ] The effect of partial acceptance, multiple parties, multiple claims, allocation, or nonmonetary terms is evaluated.
- [ ] Expired, withdrawn, rejected, and superseded offers remain preserved.
- [ ] Any later judgment is compared with the operative offer under the verified procedure.
- [ ] Fee, cost, sanction, or enforcement applications resulting from the offer have separate deadlines.

### D. Dismissal and Case-Closure Controls

- Dismissal type: [VOLUNTARY, STIPULATED, COURT-ORDERED, OR OTHER]
- Claims or parties affected: [CLAIMS OR PARTIES]
- Prejudice status: [WITH PREJUDICE, WITHOUT PREJUDICE, OR UNDETERMINED]
- Filing date: [DATE AND TIME]
- Court approval required: [YES, NO, OR UNVERIFIED]

- [ ] The authority and procedural availability of dismissal have been verified.
- [ ] The effect of an answer, summary-judgment motion, counterclaim, crossclaim, third-party claim, prior dismissal, or other event has been evaluated.
- [ ] The dismissal identifies the precise claims and parties affected.
- [ ] With-prejudice and without-prejudice consequences are understood and authorized.
- [ ] Limitation, repose, renewal, refiling, service, venue, costs, and fee consequences are separately evaluated.
- [ ] Counterclaims and derivative claims are not assumed dismissed without confirmation.
- [ ] Required consent, stipulation, court approval, or proposed order is complete.
- [ ] Settlement performance conditions are satisfied before dismissal where intended.
- [ ] The filed dismissal and docket entry are reviewed.
- [ ] Costs, fees, bonds, liens, sanctions, confidentiality, and enforcement jurisdiction are addressed.
- [ ] A dismissal or closure event is checked for appeal, enforcement, renewal, and document-retention deadlines.

### E. Settlement Implementation Register

| Settlement obligation | Responsible person | Trigger | Deadline | Condition or dependency | Proof required | Deadline ID | Status |
|---|---|---|---|---|---|---|---|
| [OBLIGATION] | [NAME] | [TRIGGER] | [DATE AND TIME] | [CONDITION OR NONE] | [PROOF] | [DEADLINE ID] | [STATUS] |

- [ ] Every payment, transfer, release, dismissal, filing, return, destruction, correction, and nonmonetary obligation is entered.
- [ ] Third-party approvals and processing periods have protective follow-up dates.
- [ ] Required settlement documents are drafted before implementation deadlines.
- [ ] Rejected, incomplete, or deficient performance is escalated promptly.
- [ ] Completion proof is preserved.
- [ ] Cure, default, enforcement, fee, and limitation issues are evaluated upon nonperformance.
- [ ] Completion of one obligation is checked for resulting payment, filing, tax, satisfaction, release, or closure obligations.
- [ ] Matter closure is not authorized until settlement performance and resulting deadlines are reconciled.

## 9. Pretrial, Jury, Trial, and Verdict Controls

### A. Trial-Setting Intake

- Trial notice or order entered: [DATE AND TIME]
- Trial date or term: [DATE AND TIME OR TERM]
- Calendar call: [DATE AND TIME OR NOT APPLICABLE]
- Pretrial conference: [DATE AND TIME OR NOT APPLICABLE]
- Trial type: [BENCH, JURY, OR UNDETERMINED]
- Estimated trial length: [TIME]
- Final pretrial submission deadline: [DATE AND TIME OR UNVERIFIED]

- [ ] Trial notice, scheduling order, local rules, standing orders, and judge-specific procedures have been reviewed.
- [ ] Bench-trial and jury-trial procedures have been distinguished.
- [ ] Jury-demand filing, service, withdrawal, waiver, and consent issues have been verified.
- [ ] Calendar-call, pretrial-conference, trial-calendar, and trial-date obligations are separately calendared.
- [ ] Discovery, mediation, motion, expert, subpoena, exhibit, witness, jury-material, and pretrial-submission deadlines are reconciled.
- [ ] Continuance procedures, supporting grounds, notice, consent, and hearing requirements have been verified.
- [ ] A continuance request has not been treated as granted before entry of an effective order.
- [ ] Witness availability, travel, accommodations, interpreters, security, technology, and remote-appearance issues are addressed.
- [ ] Client attendance requirements and consequences of nonappearance have been communicated.
- [ ] Trial-setting changes have been checked against every dependent deadline.
- [ ] Every resulting deadline has been entered in the consolidated register.

### B. Pretrial Order and Conference Controls
- [ ] The required form, content, filing, exchange, and submission method for the pretrial order have been verified.
- [ ] Parties, counsel, jurisdiction, venue, pleadings, claims, defenses, stipulations, contested issues, damages, witnesses, exhibits, experts, and estimated length are current.
- [ ] Claims and defenses omitted from the pretrial order have been escalated before submission.
- [ ] Objections to witnesses, exhibits, deposition designations, demonstratives, and experts are stated as required.
- [ ] Pending motions and unresolved discovery disputes are identified.
- [ ] Proposed amendments and additions are sought through the verified procedure.
- [ ] The pretrial order is consistent with the operative pleadings and prior rulings.
- [ ] The client has reviewed trial issues, witnesses, damages, risks, and settlement authority.
- [ ] Conference attendance and authority requirements are confirmed.
- [ ] The entered pretrial order has been reviewed for changes and controlling deadlines.
- [ ] Modification of the pretrial order has not been assumed without authorization.

### C. Civil Trial Issue Matrix

| Claim, defense, or issue | Pleading or order preserving issue | Elements or burden requiring verification | Principal evidence | Opposing evidence or defense | Requested disposition | Status |
|---|---|---|---|---|---|---|
| [ISSUE] | [PLEADING OR ORDER] | [ELEMENTS OR BURDEN] | [EVIDENCE] | [EVIDENCE OR DEFENSE] | [DISPOSITION] | [STATUS] |

- [ ] Each claim is mapped to its elements and requested relief.
- [ ] Each affirmative defense is mapped to its required proof.
- [ ] Liability, causation, damages, mitigation, apportionment, setoff, fees, expenses, interest, and equitable issues are separately identified.
- [ ] Stipulated, admitted, judicially noticed, and genuinely disputed facts are distinguished.
- [ ] Burden-of-proof and burden-shifting issues are assigned for verification.
- [ ] Evidentiary gaps and required foundations have corrective deadlines.
- [ ] The matrix reflects dispositive and evidentiary rulings.
- [ ] Proposed findings, verdict forms, and judgment provisions correspond to the issues preserved for trial.

### D. Witness and Exhibit Controls

| Witness or exhibit | Category | Subpoena or exchange required | Foundation or authentication | Objection status | Trial availability or location | Status |
|---|---|---|---|---|---|---|
| [WITNESS OR EXHIBIT] | [CATEGORY] | [REQUIREMENT] | [FOUNDATION] | [STATUS] | [AVAILABILITY OR LOCATION] | [STATUS] |

- [ ] Witness lists and exhibit lists comply with the controlling order and procedures.
- [ ] Fact, expert, custodian, impeachment, rebuttal, and records witnesses are distinguished.
- [ ] Subpoenas are issued and served sufficiently before trial.
- [ ] Witness fees, attendance confirmations, and service proof are preserved.
- [ ] Expert qualifications, opinions, disclosures, supporting materials, and trial availability are confirmed.
- [ ] Exhibits are indexed, numbered, redacted, authenticated, and organized.
- [ ] Originals, certified copies, business-record materials, demonstratives, electronic displays, and playback equipment are available where required.
- [ ] Confidential, sealed, privileged, trade-secret, medical, financial, and personal information is separately controlled.
- [ ] Evidentiary objections and responses are prepared.
- [ ] Deposition designations, counter-designations, objections, excerpts, video edits, and transcript materials are complete.
- [ ] Exhibits admitted or excluded before trial are accurately reflected in the trial set.
- [ ] A backup presentation and equipment plan is available.

### E. Jury Selection, Instructions, and Verdict Materials
- [ ] Jury eligibility, demand, waiver, number, and selection procedures have been verified.
- [ ] Voir dire topics and proposed questions comply with the assigned court’s procedures.
- [ ] Juror questionnaire, hardship, cause, peremptory, rehabilitation, and preservation issues are prepared.
- [ ] Proposed preliminary and final instructions correspond to the pleaded and tried issues.
- [ ] Requested instructions have filing, exchange, conference, objection, and revision deadlines.
- [ ] Proposed verdict forms address each claim, defense, party, damage category, apportionment issue, and other required finding.
- [ ] Inconsistent, incomplete, or ambiguous verdict risks have been reviewed.
- [ ] Objections to instructions and verdict forms are made and preserved through the authorized procedure.
- [ ] Jury communications, questions, notes, and supplemental instructions are documented.
- [ ] Polling, sealing, publication, and discharge procedures are evaluated where applicable.

### F. Bench-Trial Materials
- [ ] Proposed findings of fact and conclusions of law are prepared where required or useful.
- [ ] Stipulations, chronologies, damages schedules, exhibit indexes, and witness summaries are complete.
- [ ] The requested relief is stated with operational detail.
- [ ] Evidentiary objections, proffers, and preservation issues are prepared.
- [ ] Post-trial proposed findings, briefing, or submissions have protective deadlines.
- [ ] The court’s oral findings and rulings are documented and compared with the written judgment.

### G. Trial-Day Controls
- [ ] Appearance, check-in, courtroom location, and daily schedule are confirmed.
- [ ] Client, witnesses, experts, interpreters, vendors, and support personnel are present or available.
- [ ] Subpoena, service, and attendance records are accessible.
- [ ] Trial materials match filed and exchanged versions.
- [ ] Preliminary matters and pending motions are identified for disposition.
- [ ] The record reflects stipulations, waivers, objections, offers of proof, and reserved rulings.
- [ ] Exhibits offered, admitted, excluded, withdrawn, or admitted for limited purposes are tracked.
- [ ] Excluded evidence requiring preservation is addressed through an authorized procedure.
- [ ] Oral rulings and instructions are documented accurately.
- [ ] Any recess, continuation, supplemental submission, or deferred ruling creates a separately verified deadline.
- [ ] Any settlement reached during trial is reduced to an enforceable form through verified procedures.
- [ ] Court-reporter, transcript, exhibit-custody, and record information are preserved.
- [ ] All post-trial submission and proposed-judgment deadlines are entered before responsibility transfers.

### H. Verdict and Immediate Post-Trial Controls

- Verdict or decision date: [DATE AND TIME]
- Verdict type: [GENERAL, SPECIAL, ADVISORY, BENCH DECISION, OR OTHER]
- Disposition: [DISPOSITION]
- Judgment-entry status: [STATUS]
- Post-trial submission due: [DATE AND TIME OR UNVERIFIED]

- [ ] The verdict or decision addresses every submitted claim, defense, party, and required finding.
- [ ] Damage awards, allocations, offsets, fees, interest, costs, and equitable relief are mathematically and legally reviewed.
- [ ] Any inconsistency, ambiguity, omission, or irregularity is identified before jury discharge where procedurally available.
- [ ] Polling, objection, mistrial, renewed-motion, or corrective procedures are evaluated immediately.
- [ ] Oral rulings are not treated as the entered judgment.
- [ ] Proposed judgment responsibilities and deadlines are assigned.
- [ ] Trial exhibits, juror materials, transcripts, and court-reporter information are preserved.
- [ ] Finality, post-trial motion, stay, and appellate issues are protectively calendared.
- [ ] The client receives a prompt report concerning the disposition and immediate obligations.

### I. Trial-to-Judgment Transition Gate
- [ ] All verdicts, decisions, rulings, exhibits, transcripts, and submissions are preserved.
- [ ] Every reserved issue has an assigned follow-up deadline.
- [ ] Proposed judgment and findings responsibilities are assigned.
- [ ] The entered judgment will be obtained and compared with the verdict or decision.
- [ ] Finality and appealability remain flagged until independently confirmed.
- [ ] Immediate payment, possession, transfer, injunction, bond, or other compliance duties are provisionally calendared.
- [ ] Post-trial motion and appellate procedures have been evaluated.
- [ ] The earliest possible protective post-judgment deadline is active.
- [ ] Required second review has been completed or assigned.

## 10. Judgment, Costs, Fees, and Immediate Compliance Controls

### A. Judgment-Entry Intake

- Judgment or order: [DOCUMENT TITLE]
- Decision or verdict date: [DATE AND TIME]
- Judgment signed: [DATE AND TIME]
- Judgment filed or entered: [DATE AND TIME]
- Notice or service completed: [DATE AND TIME]
- Disposition: [DISPOSITION]
- Finality status: [FINAL, PARTIAL, INTERLOCUTORY, OR UNVERIFIED]
- Immediate compliance required: [YES OR NO]

- [ ] The entered, file-stamped judgment or order has been obtained.
- [ ] The docket has been reviewed to verify the entry event and date.
- [ ] Rendition, signature, filing, entry, service, notice, and receipt have been separately recorded.
- [ ] The written judgment has been compared with the verdict, bench decision, oral ruling, settlement, and incorporated materials.
- [ ] The judgment identifies the correct court, county, case number, parties, and capacities.
- [ ] Every claim, counterclaim, crossclaim, third-party claim, defense, and requested remedy has been resolved, reserved, severed, dismissed, or otherwise addressed.
- [ ] All parties have been disposed of or any remaining party has been identified.
- [ ] Partial, interlocutory, and final dispositions have been distinguished.
- [ ] Any required certification, direction, or permission affecting immediate review has been identified for verification.
- [ ] The judgment does not award relief beyond the operative pleadings, verdict, decision, or authorized agreement.
- [ ] Damage amounts, allocations, offsets, credits, interest, costs, fees, and sanctions have been independently checked.
- [ ] Declaratory, injunctive, possession, transfer, accounting, specific-performance, and other equitable provisions are complete and operational.
- [ ] Incorporated exhibits, schedules, legal descriptions, agreements, findings, and verdict forms are attached or clearly identified.
- [ ] Clerical, mathematical, party-identification, property-description, and internal-consistency errors have been checked.
- [ ] Immediate performance obligations have been entered in the consolidated register.
- [ ] Finality, post-judgment, appellate, stay, and enforcement issues remain flagged until independently reviewed.
- [ ] The client received the entered judgment and written instructions concerning compliance and review options.

### B. Judgment-Relief Matrix

| Judgment provision | Benefited party | Obligated party | Required act or restraint | Trigger | Due date or recurrence | Stay status | Deadline ID |
|---|---|---|---|---|---|---|---|
| [PROVISION] | [PARTY] | [PARTY] | [ACT OR RESTRAINT] | [TRIGGER] | [DATE OR RECURRENCE] | [STATUS] | [DEADLINE ID] |

- [ ] Money awards identify principal, credits, offsets, interest treatment, and responsible parties.
- [ ] Joint, several, allocated, derivative, or other liability treatment is stated as intended.
- [ ] Possession and delivery obligations identify the property, location, condition, and transfer procedure.
- [ ] Real-property relief includes an accurate legal description and implementation steps.
- [ ] Injunctive provisions identify persons bound, prohibited or required conduct, commencement, duration, and conditions.
- [ ] Declaratory relief identifies the rights and obligations actually adjudicated.
- [ ] Specific-performance provisions identify documents, approvals, conditions, and completion procedures.
- [ ] Accounting, inspection, reporting, and disclosure obligations identify content, format, recipients, and recurrence.
- [ ] Bond, security, escrow, receivership, or custodial provisions identify control and release conditions.
- [ ] Recurring duties identify the interval and termination event.
- [ ] Third-party processing, approval, transfer, or payment requirements have protective follow-up dates.
- [ ] Each provision has been checked for resulting post-judgment, enforcement, and appellate deadlines.

### C. Costs, Attorney Fees, Expenses, and Sanctions

- Costs requested by: [PARTY]
- Attorney fees or expenses requested by: [PARTY]
- Sanctions requested by: [PARTY]
- Application or motion deadline: [DATE AND TIME OR UNVERIFIED]
- Opposition deadline: [DATE AND TIME OR UNVERIFIED]
- Hearing date: [DATE AND TIME OR NOT SET]

- [ ] The legal and procedural basis for each request has been identified.
- [ ] Entitlement and amount have been separately analyzed.
- [ ] The request was preserved in the pleadings, pretrial order, motion, trial presentation, or other required procedure.
- [ ] The applicable trigger, filing period, and service requirements have been verified.
- [ ] The effect of the request on judgment finality and appellate timing has been independently evaluated.
- [ ] Billing records, invoices, payment records, affidavits, expert evidence, and allocation materials are complete.
- [ ] Recoverable and nonrecoverable work or expenses are distinguished.
- [ ] Work attributable to successful, unsuccessful, related, unrelated, defensive, appellate, or enforcement matters is identified where material.
- [ ] Duplication, block billing, redactions, privilege, confidentiality, staffing, rates, and reasonableness issues have been reviewed.
- [ ] Costs are categorized and supported by appropriate documentation.
- [ ] Sanctions requests identify the conduct, authority, notice, opportunity to respond, requested relief, and supporting record.
- [ ] Response, reply, objection, hearing, evidentiary, and proposed-order deadlines are entered.
- [ ] The written disposition has been obtained and checked against the request and supporting evidence.
- [ ] Any fee, cost, expense, or sanction award has been incorporated into the judgment and enforcement register as appropriate.
- [ ] Disposition has been checked for post-judgment and appellate consequences.

### D. Interest and Monetary-Judgment Controls

- Principal amount: [AMOUNT]
- Prejudgment interest: [AMOUNT, METHOD, OR UNDETERMINED]
- Post-judgment interest: [METHOD OR UNDETERMINED]
- Costs and fees: [AMOUNT OR UNDETERMINED]
- Credits or offsets: [AMOUNT OR NONE]
- Calculation date: [DATE]

- [ ] Principal is consistent with the verdict, decision, settlement, or judgment.
- [ ] Prejudgment and post-judgment interest have been distinguished.
- [ ] Rate, commencement, compounding, adjustment, and termination issues have been identified for verification.
- [ ] Contractual and statutory interest theories have been distinguished.
- [ ] Partial payments, tenders, deposits, offsets, and credits are documented.
- [ ] Interest is recalculated through each material enforcement or payment date.
- [ ] The calculation has been independently reproduced.
- [ ] No unverified interest rate or commencement date has been used.
- [ ] The current payoff or satisfaction amount has a calculation date and responsible preparer.
- [ ] Mathematical workpapers are preserved.

### E. Immediate Compliance and Stay Screening
- [ ] The effective date and enforceability of each judgment provision have been verified.
- [ ] Any automatic, discretionary, agreed, or court-ordered stay has been identified.
- [ ] No stay has been assumed solely because a post-judgment motion or appeal is contemplated or filed.
- [ ] Supersedeas, bond, security, escrow, and other stay conditions have been evaluated.
- [ ] The scope of any stay is matched to the particular judgment provisions affected.
- [ ] Injunctive, possession, payment, transfer, disclosure, and nonmonetary obligations have been evaluated separately.
- [ ] Any stay request has filing, notice, service, response, hearing, bond, and appellate-review deadlines.
- [ ] A pending stay request has not been treated as granted.
- [ ] The entered stay order has been reviewed for commencement, scope, conditions, duration, modification, and termination.
- [ ] Ongoing obligations remain calendared unless effectively stayed or superseded.
- [ ] Compliance and noncompliance evidence is preserved.
- [ ] Violations are escalated promptly for enforcement or protective action.

### F. Judgment-to-Post-Judgment Transition Gate
- [ ] The entered judgment and docket-entry information are verified.
- [ ] The judgment has been compared with the verdict, decision, or settlement.
- [ ] All claims, parties, and requested forms of relief have been accounted for.
- [ ] Finality and appealability have been independently evaluated.
- [ ] Costs, fees, sanctions, and interest issues are resolved or separately controlled.
- [ ] Immediate compliance obligations are in the consolidated register.
- [ ] Stay, supersedeas, bond, and security issues are controlled.
- [ ] Post-judgment motion and appellate triggers have protective calculations.
- [ ] Enforcement and satisfaction tasks are provisionally entered.
- [ ] Required second review has been completed or assigned.

## 11. Post-Judgment Motions, Appeals, and Remand

### A. Finality and Review-Route Intake

- Judgment or order reviewed: [DOCUMENT TITLE]
- Docket-entry date and time: [DATE AND TIME]
- Service or notice date and time: [DATE AND TIME]
- Remaining claims or parties: [DETAILS OR NONE]
- Finality determination: [DETERMINATION OR UNVERIFIED]
- Potential review route: [DIRECT APPEAL, DISCRETIONARY APPLICATION, INTERLOCUTORY REVIEW, OR OTHER]
- Earliest possible post-judgment deadline: [DATE AND TIME]
- Earliest possible appellate deadline: [DATE AND TIME]
- Internal protective deadline: [DATE AND TIME]

- [ ] The operative judgment or order has been obtained from the docket.
- [ ] Entry has been distinguished from signature, filing, issuance, service, notice, and receipt.
- [ ] The disposition of every claim and party has been verified.
- [ ] Pending fee, cost, sanction, accounting, implementation, or other collateral matters have been identified.
- [ ] Final, partial, interlocutory, and nonfinal dispositions have been distinguished.
- [ ] The correct appellate court and review route have been independently evaluated.
- [ ] Direct appeal, discretionary application, interlocutory application, cross-appeal, and other review procedures have been distinguished.
- [ ] Any required certificate, permission, application, bond, or other prerequisite has a separate deadline.
- [ ] Multiple potential triggers have separate protective calculations.
- [ ] No motion has been assumed to alter finality or appellate timing without verified authority.
- [ ] The earliest reasonably possible appellate deadline remains active until finality, tolling, and review route are confirmed.
- [ ] Client instructions concerning review have been obtained and documented.
- [ ] Any unresolved finality or review-route issue has been escalated before the earliest possible expiration.

### B. Post-Judgment Motion Register

| Motion or relief | Challenged ruling | Trigger | Governing period | Earliest possible deadline | Verified deadline | Appeal-timing effect verified | Status |
|---|---|---|---|---|---|---|---|
| [MOTION OR RELIEF] | [RULING] | [TRIGGER] | [PERIOD] | [DATE AND TIME] | [DATE AND TIME] | [YES, NO, OR UNRESOLVED] | [STATUS] |

- [ ] Motion for new trial.
- [ ] Motion for judgment notwithstanding the verdict.
- [ ] Motion to set aside or vacate judgment.
- [ ] Motion to alter, amend, reconsider, or clarify.
- [ ] Motion concerning findings or conclusions.
- [ ] Motion to correct a clerical or mathematical error.
- [ ] Motion based on newly discovered evidence.
- [ ] Motion concerning costs, attorney fees, expenses, or sanctions.
- [ ] Motion for stay, supersedeas, bond, or security.
- [ ] Motion to enforce or implement the judgment.
- [ ] Other: [MOTION OR RELIEF]
- [ ] The selected motion is procedurally available for the challenged ruling.
- [ ] The motion’s trigger and filing period have been independently verified.
- [ ] Filing, service, affidavit, verification, transcript, evidentiary, and hearing requirements are identified.
- [ ] The requested relief and grounds are stated with required specificity.
- [ ] The motion preserves every issue intended for review.
- [ ] The motion’s actual effect on finality and appellate timing has been independently verified.
- [ ] A motion not verified to affect appellate timing has not been relied upon to do so.
- [ ] The earliest protective appeal deadline remains calendared pending resolution of any tolling question.
- [ ] Response, reply, hearing, transcript, supplemental-submission, and proposed-order deadlines are entered.
- [ ] The entered disposition has been obtained and docket-checked.
- [ ] Disposition of the motion has been reviewed for a new appellate trigger.
- [ ] Corrected, amended, vacated, or reentered judgments have been compared with the prior judgment and checked for deadline effects.

Georgia civil appellate timing may run from entry of the appealable decision or judgment or, when a qualifying post-judgment motion has been filed, from entry of the order finally disposing of that motion. A cross-appeal may instead be triggered by service of the appellant’s notice. Each potentially applicable trigger shall be independently verified and calculated. O.C.G.A. § 5-6-38.

### C. Notice, Application, and Cross-Appeal Controls

- Appellant or applicant: [PARTY NAME]
- Appellate procedure: [PROCEDURE]
- Filing court: [COURT NAME]
- Appellate court: [COURT NAME]
- Filing deadline: [DATE AND TIME OR UNVERIFIED]
- Filing completed: [DATE AND TIME OR NOT FILED]
- Acceptance confirmed: [DATE AND TIME OR NOT CONFIRMED]

- [ ] The challenged judgment, ruling, or order is identified precisely.
- [ ] The correct appellate procedure and forum have been independently confirmed.
- [ ] The filing court and appellate court are correctly identified.
- [ ] Any certificate, permission, application, notice, or other prerequisite is complete.
- [ ] The notice or application contains all required identifying, jurisdictional, record, and transcript information.
- [ ] All parties and counsel requiring service have been identified.
- [ ] Filing and service methods have been verified.
- [ ] Filing fee, indigency, bond, security, and cost requirements have been addressed.
- [ ] Filing receipt, clerk acceptance, and docketing are confirmed.
- [ ] Rejection, deficiency, transfer, or jurisdictional issue was escalated immediately.
- [ ] Cross-appeal, response, opposition, or independent-appeal deadlines have been identified from the verified trigger.
- [ ] Client authorization to pursue or decline review is preserved.
- [ ] Trial-court and appellate responsibilities are assigned.

A notice of appeal is filed with the clerk of the court in which the case was determined and must contain the information required for the appeal, including identification of the challenged ruling, the appellate court, record omissions, jurisdictional basis, and transcript election; lower-court parties must be served. O.C.G.A. § 5-6-37.

### D. Record and Transcript Controls
- [ ] The complete trial-court docket has been inventoried.
- [ ] Pleadings, motions, responses, affidavits, exhibits, discovery used in court, pretrial materials, trial materials, verdict forms, findings, orders, and judgments necessary for review are identified.
- [ ] Transcript requests identify every necessary hearing, conference, deposition admitted into evidence, and trial date.
- [ ] Court-reporter acknowledgments, deposits, payments, and expected completion dates are preserved.
- [ ] Audio, video, demonstratives, physical exhibits, sealed materials, and confidential materials are identified.
- [ ] Record designations and omissions are reviewed against the intended appellate issues.
- [ ] Record inaccuracies, omissions, and supplementation procedures have assigned deadlines.
- [ ] The clerk’s record-preparation and transmission status is monitored.
- [ ] The appellate case number and docketing notice are recorded.
- [ ] Any deficiency in the record or transcript is escalated before the affected briefing deadline.
- [ ] Trial exhibits and original materials remain preserved until lawful disposition is confirmed.

### E. Appellate Docket and Briefing Controls

| Appellate event | Trigger | Governing notice or order | Deadline | Internal deadline | Responsible person | Status |
|---|---|---|---|---|---|---|
| [EVENT] | [TRIGGER] | [DOCUMENT] | [DATE AND TIME] | [DATE AND TIME] | [NAME] | [STATUS] |

- [ ] Docketing notice and appellate case information have been reviewed.
- [ ] Enumeration, brief, response, reply, record-correction, oral-argument, and supplemental-submission deadlines are entered from the controlling authority, notice, or order.
- [ ] Word, page, formatting, certificate, service, and filing requirements have been verified.
- [ ] Sealed, confidential, proprietary, medical, and personal information is properly handled.
- [ ] Every issue is matched to preservation, standard-of-review, record, and requested-relief requirements.
- [ ] Transcript and exhibit citations are checked against the transmitted record.
- [ ] Extensions are requested before expiration and are not treated as granted before effective approval.
- [ ] Every appellate order is reviewed for resulting deadlines.
- [ ] Oral-argument scheduling and preparation obligations are separately entered.
- [ ] Decision, reconsideration, further review, remittitur, mandate, and costs are separately tracked.
- [ ] Client reporting and decision deadlines are entered.

### F. Stay and Supersedeas During Review
- [ ] The judgment’s enforceability during post-judgment and appellate proceedings has been independently verified.
- [ ] The availability and scope of any automatic stay have been identified.
- [ ] Discretionary stay, supersedeas, bond, security, escrow, and emergency relief have been evaluated.
- [ ] Different judgment provisions have been separately analyzed for stay treatment.
- [ ] A notice of appeal, application, or post-judgment motion has not been assumed to stay enforcement.
- [ ] Stay requests have filing, service, response, hearing, bond, and review deadlines.
- [ ] The trial court’s and appellate court’s respective authority over requested relief has been verified.
- [ ] Any stay order is reviewed for scope, conditions, amount, duration, modification, release, and termination.
- [ ] Ongoing obligations remain calendared unless effectively stayed.
- [ ] Bond or security renewal, replacement, reduction, increase, and release events are tracked.
- [ ] Violations during review are documented and evaluated for enforcement or emergency relief.

### G. Appellate Decision, Remittitur, and Remand

- Decision entered: [DATE AND TIME]
- Disposition: [DISPOSITION]
- Reconsideration or further-review deadline: [DATE AND TIME OR UNVERIFIED]
- Remittitur or mandate issued: [DATE AND TIME OR UNVERIFIED]
- Trial-court receipt: [DATE AND TIME OR UNVERIFIED]
- Remand action required: [ACTION OR NONE]

- [ ] The appellate decision has been obtained and reviewed in full.
- [ ] Affirmed, reversed, vacated, dismissed, transferred, and remanded portions are distinguished.
- [ ] Costs, fees, sanctions, interest, and bond consequences are identified.
- [ ] Reconsideration and further-review procedures and deadlines are independently verified.
- [ ] A filing not verified to suspend remittitur or mandate has not been relied upon to do so.
- [ ] Issuance and trial-court receipt of remittitur or mandate are separately tracked.
- [ ] The scope of remand is translated into specific trial-court actions.
- [ ] New pleading, discovery, hearing, trial, judgment, implementation, and enforcement deadlines are entered.
- [ ] Prior stays, bonds, injunctions, and judgments are reviewed for continuing effect.
- [ ] The client received written instructions concerning the appellate disposition and next steps.
- [ ] Any renewed review right arising from remand is provisionally calendared.

### H. Post-Judgment and Appeal Transition Gate
- [ ] The operative judgment and entry date are verified.
- [ ] Finality, appealability, and review route have been independently confirmed.
- [ ] Each post-judgment motion has a verified trigger, deadline, and appeal-timing effect.
- [ ] The earliest protective appellate deadline remains active.
- [ ] Client instructions are documented.
- [ ] Notice, application, certificate, service, and acceptance obligations are controlled.
- [ ] Record and transcript responsibilities are assigned.
- [ ] Appellate docket and briefing deadlines are entered.
- [ ] Stay, bond, security, and interim-compliance issues are controlled.
- [ ] Reconsideration, further-review, remittitur, mandate, and remand events are tracked.
- [ ] Required second review has been completed.

## 12. Judgment Enforcement, Collection, and Satisfaction

### A. Enforcement Intake

- Judgment creditor: [PARTY NAME]
- Judgment debtor: [PARTY NAME]
- Judgment entry date: [DATE AND TIME]
- Original judgment amount: [AMOUNT]
- Current claimed balance: [AMOUNT]
- Stay status: [STATUS]
- Enforcement forum: [COURT OR FORUM]
- Foreign judgment involved: [YES OR NO]

- [ ] The entered judgment and any amendments have been obtained.
- [ ] Finality and enforceability have been verified.
- [ ] Stay, supersedeas, bond, bankruptcy, injunction, or other enforcement restraint has been checked.
- [ ] The correct creditor, debtor, liable parties, and capacities are identified.
- [ ] Principal, interest, costs, fees, sanctions, credits, and offsets are separately calculated.
- [ ] Joint, several, allocated, derivative, guaranty, or other liability treatment is verified.
- [ ] Debtor names, aliases, entity status, addresses, assets, employers, financial institutions, and property interests are documented from authorized sources.
- [ ] Insurance, indemnity, guaranty, lien, subrogation, and third-party payment interests are identified.
- [ ] Enforcement in another county or jurisdiction has separate registration, domestication, notice, and service controls.
- [ ] Judgment duration, dormancy, renewal, revival, lien, recording, and expiration issues remain verification-required until confirmed.
- [ ] The earliest possible renewal or preservation deadline is protectively calendared.
- [ ] Bankruptcy filing and automatic-restraint screening remains active throughout enforcement.

### B. Enforcement-Method Classification
- [ ] Voluntary payment demand or negotiated payment plan.
- [ ] Post-judgment discovery.
- [ ] Execution or levy.
- [ ] Garnishment.
- [ ] Judgment lien or recording.
- [ ] Attachment or seizure.
- [ ] Turnover or delivery order.
- [ ] Receivership.
- [ ] Charging order or comparable entity-interest remedy.
- [ ] Sale of property.
- [ ] Enforcement of possession or ejectment relief.
- [ ] Enforcement of injunction or specific performance.
- [ ] Contempt or sanctions for violation of an order.
- [ ] Domestication or registration of a foreign judgment.
- [ ] Fraudulent-transfer or related proceeding.
- [ ] Other: [ENFORCEMENT METHOD]
- [ ] The selected procedure is legally available for the judgment and property involved.
- [ ] The proper court, county, clerk, sheriff, marshal, garnishee, registry, or other recipient is identified.
- [ ] Required application, affidavit, verification, bond, summons, writ, notice, and service materials are complete.
- [ ] Exemption, priority, ownership, due-process, third-party, and competing-lien issues are evaluated.
- [ ] Statutory, rule-based, and court-ordered response and hearing periods remain verification-required until confirmed.
- [ ] No enforcement method has been used while stayed or prohibited.
- [ ] Every enforcement event is checked for objection, claim, answer, hearing, distribution, renewal, and appeal deadlines.
- [ ] Duplicative recovery is prevented through current credit and balance controls.

### C. Post-Judgment Discovery
- [ ] The authority, scope, timing, and available methods of post-judgment discovery have been verified.
- [ ] Requests target assets, income, transfers, liabilities, ownership interests, accounts, receivables, insurance, and property relevant to lawful enforcement.
- [ ] Confidentiality, privacy, privilege, trade-secret, and protective-order issues are addressed.
- [ ] Service and response periods are independently calculated.
- [ ] Subpoenas and nonparty requests have separate notice, service, objection, and enforcement controls.
- [ ] Depositions have notice, attendance, document-production, and transcript deadlines.
- [ ] Deficient responses are addressed through verified conference and motion procedures.
- [ ] A pending discovery dispute has not been assumed to stay another enforcement step.
- [ ] Newly identified assets and transfers create separately assigned investigation and enforcement deadlines.
- [ ] Discovery responses and financial information are securely preserved.

### D. Garnishment and Third-Party Process

| Garnishee or third party | Process issued | Service completed | Answer or response trigger | Objection or claim deadline | Hearing date | Funds or property held | Status |
|---|---|---|---|---|---|---|---|
| [NAME] | [DATE AND TIME] | [DATE AND TIME] | [TRIGGER] | [DATE AND TIME] | [DATE AND TIME] | [DESCRIPTION] | [STATUS] |

- [ ] The garnishee or stakeholder is correctly identified.
- [ ] The process is issued from the proper court and case.
- [ ] Affidavit, summons, notice, service, and answer requirements have been verified.
- [ ] Debtor notice and exemption procedures are controlled.
- [ ] Garnishee answer, traverse, objection, claim, hearing, condemnation, distribution, and discharge events have separate deadlines.
- [ ] Wages, accounts, benefits, trust interests, insurance proceeds, and other property types are separately analyzed.
- [ ] Protected or exempt funds are identified and handled through the verified procedure.
- [ ] Competing claims, liens, ownership interests, and priorities are evaluated.
- [ ] Funds or property are not distributed without verified authority or order.
- [ ] Recoveries are credited promptly against the judgment balance.

### E. Levy, Sale, and Property Controls
- [ ] The writ or enforcement process is valid, current, and directed to the proper official.
- [ ] Property ownership, title, location, value, encumbrances, exemptions, and priority interests are documented.
- [ ] Real, personal, tangible, intangible, jointly owned, and third-party property interests are distinguished.
- [ ] Notice, appraisal, advertisement, levy, claim, hearing, sale, confirmation, distribution, and deed procedures are separately controlled.
- [ ] Homestead, household, wage, benefit, retirement, business, and other claimed exemptions are evaluated.
- [ ] Third-party ownership claims and secured-creditor interests are identified.
- [ ] Custody, storage, preservation, insurance, and disposition of seized property are addressed.
- [ ] Sale costs and expected net recovery are evaluated before proceeding.
- [ ] Sale proceeds are accounted for and credited against the judgment.
- [ ] Unsold, released, returned, or substituted property remains documented.
- [ ] Any deficiency or surplus is calculated and handled through the verified procedure.

### F. Nonmonetary Judgment Enforcement
- [ ] The exact provision to be enforced is identified.
- [ ] The obligated party had legally sufficient notice of the judgment or order.
- [ ] Required conduct, prohibited conduct, conditions, and deadlines are sufficiently specific.
- [ ] Noncompliance is documented by date, act, omission, witness, communication, and supporting evidence.
- [ ] Clarification, implementation, specific performance, possession, injunction, contempt, sanctions, receiver, or substitute-execution remedies are separately evaluated.
- [ ] Civil and criminal contempt characteristics are distinguished where implicated.
- [ ] Notice, service, hearing, evidence, counsel, and due-process requirements are identified.
- [ ] Any coercive or liberty-restricting remedy triggers heightened review.
- [ ] Requested compliance or purge terms are specific and capable of performance.
- [ ] The written enforcement order is reviewed for obligations, deadlines, conditions, fees, sanctions, and review rights.
- [ ] Compliance with the enforcement order is monitored and documented.

### G. Foreign Judgment, Interstate Enforcement, and Registration
- [ ] The originating court, case, judgment date, parties, and current balance are verified.
- [ ] The judgment is authenticated as required.
- [ ] Finality, enforceability, stay status, satisfaction status, and pending review have been checked.
- [ ] Registration, domestication, filing, affidavit, notice, service, and waiting requirements are identified.
- [ ] Personal jurisdiction and due-process challenges are evaluated.
- [ ] The distinction between recognition and enforcement is maintained.
- [ ] The effect of renewal, dormancy, revival, limitation, and interest rules in each relevant jurisdiction is separately analyzed.
- [ ] Enforcement does not begin before completion of any required notice or waiting procedure.
- [ ] Challenges, motions to stay, bond requests, and hearings are calendared.
- [ ] The registered judgment and all enforcement recoveries are reconciled with the originating judgment.
- [ ] Satisfaction or release is recorded in each required jurisdiction.

### H. Payment, Credit, and Satisfaction Register

| Payment or credit | Source | Date received or effective | Amount | Allocation | Remaining balance | Supporting proof | Status |
|---|---|---|---|---|---|---|---|
| [PAYMENT OR CREDIT] | [SOURCE] | [DATE] | [AMOUNT] | [ALLOCATION] | [AMOUNT] | [PROOF] | [STATUS] |

- [ ] Every payment, credit, offset, recovery, levy, garnishment, insurance payment, and settlement amount is recorded.
- [ ] Allocation among principal, interest, costs, fees, and sanctions has been verified.
- [ ] Duplicate credits and duplicate recoveries are prevented.
- [ ] Conditional, reversed, dishonored, disputed, and escrowed payments are separately identified.
- [ ] Current payoff calculations state the calculation date and preparer.
- [ ] Full satisfaction has been independently verified before filing any release or cancellation.
- [ ] Partial satisfaction is distinguished from full satisfaction.
- [ ] Required satisfaction, cancellation, release, discharge, and registry filings are calendared.
- [ ] Liens, writs, garnishments, bonds, and security instruments are released only after authorized satisfaction.
- [ ] The client received a final accounting.
- [ ] Proof of satisfaction and release is preserved.

### I. Enforcement Transition and Closure Gate
- [ ] The judgment remains enforceable and is not stayed.
- [ ] The current balance has been independently calculated.
- [ ] Renewal, dormancy, revival, lien, and expiration issues are controlled.
- [ ] Selected enforcement procedures are available and properly initiated.
- [ ] Exemptions, priorities, third-party claims, and bankruptcy issues are controlled.
- [ ] All recoveries are credited.
- [ ] Nonmonetary compliance is documented.
- [ ] Foreign registration and satisfaction obligations are complete where applicable.
- [ ] Full or partial satisfaction status is verified.
- [ ] All resulting objection, hearing, appeal, distribution, and release deadlines are entered.
- [ ] Closure is not authorized while any writ, lien, garnishment, bond, security, or enforcement obligation remains unresolved.
- [ ] Required second review has been completed.

## 13. General Civil Authority, Trigger, and Time-Computation Verification

Complete this section for each material deadline or required action not fully documented elsewhere.

### A. Deadline or Required Action

- Deadline ID: [DEADLINE ID]
- Event or required action: [EVENT OR ACTION]
- Procedural stage: [CASE STAGE]
- Court or forum: [COURT OR FORUM]
- Responsible party: [RESPONSIBLE PARTY]
- Potential consequence of noncompliance: [CONSEQUENCE]
- Supporting-document location: [FILE LOCATION]
- Related deadline IDs: [DEADLINE IDS OR NONE]

Deadline classification:

- [ ] Limitation or repose.
- [ ] Pre-suit notice, demand, affidavit, or exhaustion.
- [ ] Statutory.
- [ ] Rule-based.
- [ ] Court-ordered.
- [ ] Local-rule or standing-order based.
- [ ] Judge-specific.
- [ ] Contractual.
- [ ] Service-based.
- [ ] Responsive-pleading or default-related.
- [ ] Discovery-related.
- [ ] Motion or hearing-related.
- [ ] Mediation or settlement-related.
- [ ] Pretrial or trial-related.
- [ ] Post-judgment.
- [ ] Appellate.
- [ ] Enforcement or renewal-related.
- [ ] Recurring.
- [ ] Contingent or alternative.
- [ ] Internal only.
- [ ] Other: [DEADLINE TYPE]

### B. Governing Authority and Currentness

- Authority reviewed: [AUTHORITY REVIEWED]
- Authority type: [STATUTE, RULE, ORDER, CONTRACT, OR OTHER AUTHORITY]
- Authority version or effective date: [DATE]
- Legally relevant date: [DATE]
- Verification date and time: [DATE AND TIME]
- Currentness status: [STATUS]

- [ ] Georgia state jurisdiction confirmed.
- [ ] Correct court, county, and forum confirmed.
- [ ] Subject-matter jurisdiction verified.
- [ ] Personal jurisdiction and venue reviewed where material.
- [ ] Operative authority text reviewed directly.
- [ ] Version effective on the legally relevant date confirmed.
- [ ] Amendment and effective-date history reviewed.
- [ ] Prior law considered where potentially applicable.
- [ ] Statewide rules reviewed.
- [ ] Local rules and standing orders reviewed.
- [ ] Judge-specific and case-specific orders reviewed.
- [ ] Contractual provisions reviewed where applicable.
- [ ] Electronic-filing and clerk procedures reviewed.
- [ ] Governing period verified.
- [ ] Trigger verified.
- [ ] Exceptions, qualifications, and prerequisites verified.
- [ ] Consequence and available remedy verified.
- [ ] Authority review remains incomplete.

### C. Additional Controlling Materials

| Required review | Status | Material reviewed | Review date |
|---|---|---|---|
| Georgia statutes | [STATUS] | [MATERIAL] | [DATE] |
| Applicable statewide court rules | [STATUS] | [MATERIAL] | [DATE] |
| Georgia appellate rules | [STATUS] | [MATERIAL] | [DATE] |
| Local rules and standing orders | [STATUS] | [MATERIAL] | [DATE] |
| Judge-specific procedures | [STATUS] | [MATERIAL] | [DATE] |
| Case-specific orders | [STATUS] | [MATERIAL] | [DATE] |
| Electronic-filing procedures | [STATUS] | [MATERIAL] | [DATE] |
| Contractual provisions | [STATUS] | [MATERIAL] | [DATE] |
| Administrative or specialized procedures | [STATUS] | [MATERIAL] | [DATE] |
| Other controlling material | [STATUS] | [MATERIAL] | [DATE] |

- [ ] Any conflict among potentially controlling authorities has been identified.
- [ ] Authority hierarchy, scope, effective dates, and applicability have been analyzed.
- [ ] Local practice has not been treated as overriding controlling authority.
- [ ] A case-specific order has not been assumed to modify a fixed legal requirement without verification.
- [ ] The earliest protective deadline remains active pending conflict resolution.
- [ ] Any unresolved conflict has been escalated for second review.

### D. Trigger Verification

- Primary trigger: [TRIGGERING EVENT]
- Trigger date and time: [DATE AND TIME]
- Source establishing trigger: [DOCUMENT OR EVENT]
- Source location: [FILE LOCATION]
- Alternative trigger: [ALTERNATIVE TRIGGER OR NONE]
- Alternative trigger date and time: [DATE AND TIME OR NOT APPLICABLE]
- Trigger determination: [DETERMINATION]

- [ ] Accrual of claim.
- [ ] Completion, breach, injury, loss, or discovery event.
- [ ] Pre-suit notice, demand, denial, or expiration of cure period.
- [ ] Filing.
- [ ] Issuance of summons or process.
- [ ] Service.
- [ ] Receipt.
- [ ] Appearance.
- [ ] Entry of default.
- [ ] Filing or service of an amended pleading.
- [ ] Joinder of issue.
- [ ] Discovery service, response, production, deposition, or close.
- [ ] Scheduling order, hearing notice, calendar call, or trial setting.
- [ ] Filing or service of a motion.
- [ ] Entry of an order, verdict, decision, or judgment.
- [ ] Service of a notice of appeal.
- [ ] Appellate decision, remittitur, or mandate.
- [ ] Nonpayment or noncompliance.
- [ ] Judgment recording, registration, dormancy, renewal, or satisfaction event.
- [ ] Expiration of another period.
- [ ] Other event: [EVENT]
- [ ] Exact time is material.
- [ ] Trigger is disputed or uncertain.
- [ ] Multiple triggers have separate calculations.
- [ ] Earliest reasonably possible trigger is protectively calendared.
- [ ] Trigger creates or affects another registered deadline.
- [ ] All affected deadline IDs have been reviewed and updated.

### E. Time Computation

- Governing period: [VERIFIED PERIOD OR VERIFICATION REQUIRED BEFORE CALCULATION]
- Period begins: [DATE AND TIME]
- Unadjusted expiration: [DATE AND TIME]
- Adjusted legal deadline: [DATE AND TIME]
- Internal deadline: [DATE AND TIME]

- [ ] Trigger-day treatment verified.
- [ ] Last-day treatment verified.
- [ ] Calendar-day, business-day, court-day, hour, month, year, term, or event-based measure verified.
- [ ] Weekend and legal-holiday effects reviewed.
- [ ] Court-closure and clerk-hours effects reviewed.
- [ ] Electronic-filing cutoff reviewed.
- [ ] Service-method effects reviewed.
- [ ] Time-zone effects reviewed.
- [ ] Exact time of expiration verified.
- [ ] Anniversary, month-end, and leap-year issues reviewed where applicable.
- [ ] Filing, service, receipt, entry, issuance, and notice were not treated as interchangeable.
- [ ] Extension, continuance, stay, tolling, waiver, consent, amendment, and superseding-event effects reviewed.
- [ ] A pending request has not been treated as granted.
- [ ] Alternative calculations were prepared for disputed triggers or modifiers.
- [ ] The earliest protective deadline remains active.
- [ ] Original, alternative, revised, and superseded calculations are preserved.
- [ ] Related deadlines were recalculated after every change.

### F. Calculation Worksheet

| Computation component | Date and time | Treatment | Basis or explanation |
|---|---|---|---|
| Primary triggering event | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Alternative triggering event | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Period commencement | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Tolling, stay, exclusion, or suspension | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Resumption or terminating event | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Unadjusted expiration | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Weekend, holiday, closure, or cutoff adjustment | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |
| Final calculated expiration | [DATE AND TIME] | [TREATMENT] | [EXPLANATION] |

### G. Filing, Service, Notice, and Acceptance

- Required filing method: [METHOD]
- Required service or notice method: [METHOD]
- Actual filing date and time: [DATE AND TIME]
- Actual service date and time: [DATE AND TIME]
- Electronic filing required: [YES, NO, OR NOT APPLICABLE]
- Filing cutoff: [DATE AND TIME OR NOT APPLICABLE]

- [ ] Filing and service requirements were separately analyzed.
- [ ] Entry, issuance, notice, receipt, and acceptance were separately analyzed.
- [ ] Required recipients and capacities were identified.
- [ ] Required fee and payment method were verified.
- [ ] Required attachments, exhibits, verifications, affidavits, certificates, and proposed orders were included.
- [ ] Confidentiality, redaction, sealing, and restricted-access requirements were reviewed.
- [ ] Filing account, access, and authorization were confirmed.
- [ ] Submission occurred before the applicable cutoff.
- [ ] Clerk acceptance and accurate docketing were confirmed.
- [ ] Rejection, deficiency, correction, or return notice was checked.
- [ ] Required service was completed by the proper method.
- [ ] Filing, service, delivery, and receipt proof were preserved.
- [ ] Filing in the wrong court, county, case, or proceeding has been ruled out.
- [ ] Every resulting deadline has been entered in the consolidated register.

### H. Deadline Modifiers and Superseding Events
- [ ] No modifier identified.
- [ ] Tolling or exclusion identified.
- [ ] Stay or suspension identified.
- [ ] Extension or continuance requested.
- [ ] Written order entered.
- [ ] Waiver, consent, stipulation, or election identified.
- [ ] Amended pleading or substituted party identified.
- [ ] Amended scheduling order identified.
- [ ] Discovery event changed.
- [ ] Hearing or trial reset.
- [ ] Settlement, dismissal, or reinstatement occurred.
- [ ] Bankruptcy or other external restraint identified.
- [ ] Corrected, amended, or vacated judgment entered.
- [ ] Appeal, remittitur, mandate, or remand occurred.
- [ ] Judgment payment, renewal, registration, or satisfaction event occurred.
- [ ] Qualifying status, commencement, duration, and terminating event were verified.
- [ ] Elapsed and remaining time were calculated.
- [ ] The effect on every related deadline was reviewed.
- [ ] Original and revised dates remain preserved.
- [ ] A pending request has not been treated as granted.
- [ ] Open-ended events have recurring review dates.

- Modifier or event: [EVENT]
- Commencement: [DATE AND TIME]
- Termination: [DATE AND TIME OR UNDETERMINED]
- Effect on calculation: [DETAILS]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Next review: [DATE AND TIME]

### I. Calendar and Register Entry

- Calculated legal deadline: [DATE AND TIME]
- Earliest reasonably possible deadline: [DATE AND TIME]
- Internal deadline: [DATE AND TIME]
- Reminder dates: [DATES AND TIMES]
- Responsible person: [NAME]
- Backup responsible person: [NAME]

- [ ] Legal deadline entered on the master calendar.
- [ ] Protective deadline entered on the master calendar.
- [ ] Internal deadline entered on the master calendar.
- [ ] Deadline entered in the consolidated register.
- [ ] Responsible and backup personnel are assigned.
- [ ] Required reminders and recurring reviews are entered.
- [ ] Calendar entry identifies the deadline ID, stage, court, trigger, period, and unresolved flags.
- [ ] Calendar entry identifies related deadline IDs.
- [ ] Alternative calculations are separately entered where required.
- [ ] Supporting materials are linked or identified.
- [ ] Deadline and consequences were communicated to the case team.
- [ ] Client action or authorization deadline was communicated where required.
- [ ] Calendar and register entries were independently reconciled.
- [ ] Any disputed or incomplete calculation was escalated before the earliest possible expiration.

## 14. General Civil Verification Flags

A flag remains open until its resolution, responsible person, supporting source, and resolution date are recorded. An unresolved flag does not authorize removal of the earliest protective deadline.

*Converted table. For each flag that applies, record its affected deadline IDs and its resolution or escalation.*

- [ ] CURRENTNESS NOT ESTABLISHED
- [ ] AUTHORITY REVIEW INCOMPLETE
- [ ] SECOND REVIEW REQUIRED
- [ ] STATUTORY OR RULE VERSION CHECK REQUIRED
- [ ] EFFECTIVE-DATE OR PRIOR-LAW CHECK REQUIRED
- [ ] SUBJECT-MATTER JURISDICTION CHECK REQUIRED
- [ ] PERSONAL-JURISDICTION CHECK REQUIRED
- [ ] VENUE OR COUNTY CHECK REQUIRED
- [ ] ARBITRATION OR FORUM-SELECTION CHECK REQUIRED
- [ ] LIMITATION OR REPOSE CHECK REQUIRED
- [ ] ACCRUAL OR TOLLING CHECK REQUIRED
- [ ] PRE-SUIT NOTICE, DEMAND, OR EXHAUSTION CHECK REQUIRED
- [ ] AFFIDAVIT, CERTIFICATE, OR CONDITION-PRECEDENT CHECK REQUIRED
- [ ] PARTY IDENTITY, CAPACITY, OR STANDING CHECK REQUIRED
- [ ] JOINDER, SUBSTITUTION, OR RELATION-BACK CHECK REQUIRED
- [ ] TRIGGER CHECK REQUIRED
- [ ] ALTERNATIVE TRIGGER CHECK REQUIRED
- [ ] TIME-COMPUTATION CHECK REQUIRED
- [ ] TIME-OF-DAY OR FILING-CUTOFF CHECK REQUIRED
- [ ] SERVICE, NOTICE, OR RECEIPT CHECK REQUIRED
- [ ] SERVICE-DILIGENCE CHECK REQUIRED
- [ ] ELECTRONIC-FILING OR CLERK-ACCEPTANCE CHECK REQUIRED
- [ ] LOCAL-RULE OR STANDING-ORDER CHECK REQUIRED
- [ ] JUDGE-SPECIFIC PROCEDURE CHECK REQUIRED
- [ ] RESPONSIVE-PLEADING OR WAIVER CHECK REQUIRED
- [ ] DEFAULT OR OPENING-DEFAULT CHECK REQUIRED
- [ ] SCHEDULING-ORDER CHECK REQUIRED
- [ ] DISCOVERY OR SUPPLEMENTATION CHECK REQUIRED
- [ ] REQUEST-FOR-ADMISSION CHECK REQUIRED
- [ ] SUBPOENA OR NONPARTY-PRODUCTION CHECK REQUIRED
- [ ] EXPERT DISCLOSURE OR CHALLENGE CHECK REQUIRED
- [ ] PRIVILEGE, CONFIDENTIALITY, OR PROTECTIVE-ORDER CHECK REQUIRED
- [ ] MOTION OR SUMMARY-JUDGMENT CHECK REQUIRED
- [ ] TEMPORARY OR INTERLOCUTORY-RELIEF CHECK REQUIRED
- [ ] MEDIATION OR SETTLEMENT-AUTHORITY CHECK REQUIRED
- [ ] OFFER-OF-SETTLEMENT PROCEDURE CHECK REQUIRED
- [ ] DISMISSAL, RENEWAL, OR REFILING CHECK REQUIRED
- [ ] JURY-DEMAND OR WAIVER CHECK REQUIRED
- [ ] PRETRIAL OR TRIAL-SUBMISSION CHECK REQUIRED
- [ ] JUDGMENT-ENTRY OR FINALITY CHECK REQUIRED
- [ ] COST, FEE, INTEREST, OR SANCTION CHECK REQUIRED
- [ ] POST-JUDGMENT TOLLING CHECK REQUIRED
- [ ] APPELLATE-PROCEDURE OR FORUM CHECK REQUIRED
- [ ] CROSS-APPEAL CHECK REQUIRED
- [ ] STAY, SUPERSEDEAS, BOND, OR SECURITY CHECK REQUIRED
- [ ] REMITTITUR, MANDATE, OR REMAND CHECK REQUIRED
- [ ] JUDGMENT-ENFORCEMENT CHECK REQUIRED
- [ ] GARNISHMENT, LEVY, OR EXEMPTION CHECK REQUIRED
- [ ] FOREIGN-JUDGMENT REGISTRATION CHECK REQUIRED
- [ ] JUDGMENT RENEWAL, DORMANCY, OR LIEN CHECK REQUIRED
- [ ] SATISFACTION OR RELEASE CHECK REQUIRED
- [ ] BANKRUPTCY OR EXTERNAL-STAY CHECK REQUIRED
- [ ] RELATED-DEADLINE OR DEPENDENCY CHECK REQUIRED
- [ ] EVIDENCE-PRESERVATION CHECK REQUIRED
- [ ] REGISTER RECONCILIATION REQUIRED
- [ ] CLIENT AUTHORIZATION REQUIRED

- Unresolved flags: [FLAGS OR NONE]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]
- Escalation date and time: [DATE AND TIME]
- Resolution deadline: [DATE AND TIME]
- Responsible person: [NAME]
- Protective action: [ACTION]
- Resolution: [DETAILS OR PENDING]
- Supporting source or document: [SOURCE OR DOCUMENT]

### A. Flag-Resolution Controls
- [ ] Every flag has an assigned responsible person.
- [ ] Every resolution deadline precedes the earliest affected legal deadline.
- [ ] Every flag identifies the affected deadline IDs.
- [ ] Every affected deadline retains a protective calendar entry.
- [ ] Every unresolved flag was communicated to the primary and second reviewers.
- [ ] Currentness uncertainty has not been treated as resolved solely because a source was recently accessed.
- [ ] The checklist revision date has not been treated as the authority current-through date.
- [ ] A prior file, form, local custom, or informal statement has not been treated as controlling authority.
- [ ] A proposed or oral ruling has not been treated as an entered order.
- [ ] A pending extension, continuance, stay, or amendment request has not been treated as granted.
- [ ] Settlement discussions have not been treated as suspending litigation deadlines.
- [ ] A post-judgment motion has not been treated as affecting appellate time without verification.
- [ ] A filing has not been marked complete before acceptance and docketing were confirmed.
- [ ] A remedy has not been assumed solely from the existence of a deadline or violation.
- [ ] Closure of each flag is supported by preserved authority or documentation.
- [ ] Flag resolution was entered in the consolidated register and master calendar.

### B. Missed or Potentially Missed Deadline Escalation

- Deadline ID: [DEADLINE ID]
- Potentially missed deadline: [DATE AND TIME]
- Issue discovered: [DATE AND TIME]
- Responsible attorney notified: [DATE AND TIME]
- Client notification required: [YES OR NO]
- Immediate protective filing or action: [ACTION OR NONE]

- [ ] Filing, docket, service, receipt, and acceptance records were checked.
- [ ] Primary and alternative trigger analyses were completed.
- [ ] Time computation was independently reproduced.
- [ ] Extension, tolling, stay, waiver, jurisdiction, and remedy issues were reviewed.
- [ ] Available corrective, protective, or relief procedures were identified.
- [ ] A protective filing or action was completed where authorized and appropriate.
- [ ] Related and dependent deadlines were reviewed.
- [ ] Evidence concerning the trigger and attempted compliance was preserved.
- [ ] The matter was elevated to the designated supervising attorney.
- [ ] The consolidated register reflects the escalation and current status.
- [ ] No deadline was marked missed until trigger and computation review was completed.
- [ ] No potentially missed deadline remains without a documented action plan.

- Escalation determination: [DETERMINATION]
- Corrective action: [ACTION]
- Corrective-action deadline: [DATE AND TIME]
- Supervising attorney: [NAME]
- Resolution date and time: [DATE AND TIME OR PENDING]

## 15. Document and Evidence Preservation

### A. Deadline-Supporting Documents
- [ ] Accrual, breach, injury, loss, discovery, demand, denial, or other triggering document is preserved.
- [ ] Pre-suit notice, demand, claim, affidavit, certificate, exhaustion, or condition-precedent materials are preserved.
- [ ] Complaint, petition, summons, civil case information, filing receipt, and clerk-acceptance record are preserved.
- [ ] Service instructions, attempts, returns, acknowledgments, waivers, and proofs of service are preserved.
- [ ] Operative and superseded pleadings are preserved and clearly distinguished.
- [ ] Answers, defenses, counterclaims, crossclaims, third-party claims, and jury demands are preserved.
- [ ] Default-related notices, affidavits, military-status materials, hearing records, and judgments are preserved.
- [ ] Scheduling orders, standing orders, notices, calendar entries, and amendments are preserved.
- [ ] Discovery requests, responses, objections, verifications, productions, privilege materials, and supplements are preserved.
- [ ] Discovery-conference records, deficiency correspondence, motions, hearing materials, and compliance orders are preserved.
- [ ] Deposition notices, subpoenas, service records, exhibits, recordings, transcripts, corrections, and certifications are preserved.
- [ ] Expert retention materials, disclosures, reports, supporting materials, deposition records, and challenge orders are preserved.
- [ ] Mediation orders, attendance records, nonconfidential reports, signed agreements, and implementation documents are preserved.
- [ ] Offers, acceptances, rejections, withdrawals, and proof of service are preserved where they may have procedural consequences.
- [ ] Motions, responses, replies, affidavits, exhibits, hearing notices, transcripts, and orders are preserved.
- [ ] Pretrial orders, witness lists, exhibit lists, jury materials, stipulations, and trial submissions are preserved.
- [ ] Verdicts, findings, rulings, judgments, costs, fee materials, interest calculations, and sanctions records are preserved.
- [ ] Post-judgment motions, responses, hearing records, and dispositions are preserved.
- [ ] Notices, applications, certificates, appellate filings, docketing notices, briefs, decisions, and remittitur or mandate records are preserved.
- [ ] Writs, garnishments, liens, levies, payment records, enforcement orders, and satisfaction documents are preserved.
- [ ] Filing, service, delivery, receipt, rejection, correction, and acceptance records are preserved.
- [ ] Client decisions and authorizations affecting claims, settlement, dismissal, appeal, or enforcement are preserved.
- [ ] Each preserved document is associated with every affected deadline ID.

### B. Authority and Calculation Materials
- [ ] Governing authority reviewed is preserved or identified.
- [ ] Applicable version and effective-date materials are preserved.
- [ ] Prior-law materials are preserved where potentially applicable.
- [ ] Statewide court rules reviewed are preserved or identified.
- [ ] Local rules, standing orders, and judge-specific procedures are preserved.
- [ ] Case-specific orders and notices are preserved.
- [ ] Electronic-filing, clerk-hours, cutoff, and closure information is preserved.
- [ ] Contractual notice, cure, limitation, arbitration, mediation, indemnity, and forum provisions are preserved.
- [ ] Administrative or specialized procedures are preserved where applicable.
- [ ] Primary, alternative, and protective trigger analyses are preserved.
- [ ] Calculation worksheets and supporting calendar materials are preserved.
- [ ] Tolling, stay, extension, continuance, waiver, consent, and superseding-event records are preserved.
- [ ] Primary and second-review calculations are preserved.
- [ ] Superseded calculations remain preserved and are marked obsolete.
- [ ] Currentness-verification and flag-resolution sources are preserved.
- [ ] Each authority and calculation record identifies the related deadline IDs.

### C. Litigation Hold and Custodian Controls

- Litigation hold issued: [DATE AND TIME]
- Hold issued by: [NAME]
- Hold recipients: [NAMES OR CATEGORIES]
- Acknowledgment deadline: [DATE AND TIME]
- Next compliance review: [DATE AND TIME]
- Release authorized: [YES, NO, OR NOT APPLICABLE]

| Custodian | Role | Relevant subjects | Data sources | Hold issued | Acknowledged | Collection status | Follow-up date |
|---|---|---|---|---|---|---|---|
| [NAME] | [ROLE] | [SUBJECTS] | [DATA SOURCES] | [DATE] | [DATE] | [STATUS] | [DATE] |

- [ ] Persons with potentially relevant information have been identified.
- [ ] Current and former employees, agents, contractors, representatives, experts, and third parties have been considered.
- [ ] Hold instructions identify the matter, relevant subjects, date ranges, sources, and prohibited deletion or alteration.
- [ ] Ordinary destruction, recycling, overwrite, and deletion processes have been suspended where necessary.
- [ ] Hold acknowledgments are collected and tracked.
- [ ] Nonresponses and incomplete acknowledgments are followed promptly.
- [ ] New custodians and data sources are added when identified.
- [ ] Departing custodians are interviewed and their information is secured before loss of access.
- [ ] Device replacement, account closure, system migration, and business reorganization events trigger renewed review.
- [ ] Periodic reminders are issued.
- [ ] Compliance interviews or certifications are completed where appropriate.
- [ ] The hold is narrowed, modified, or released only through documented authorization.
- [ ] Release does not occur while an appeal, enforcement matter, related proceeding, or foreseeable dispute remains open.
- [ ] Hold issuance, modification, reminder, and release dates are entered in the consolidated register where time-sensitive.

### D. Electronically Stored Information

| System or source | Owner or custodian | Relevant date range | Preservation method | Collection method | Access restriction | Status |
|---|---|---|---|---|---|---|
| [SYSTEM OR SOURCE] | [NAME] | [DATE RANGE] | [METHOD] | [METHOD] | [RESTRICTION] | [STATUS] |

- [ ] Email accounts and archives have been identified.
- [ ] Text messages, messaging applications, collaboration systems, and direct messages have been identified.
- [ ] Mobile telephones, tablets, computers, external drives, removable media, and other devices have been identified.
- [ ] Network drives, document repositories, databases, accounting systems, customer systems, and transaction systems have been identified.
- [ ] Cloud accounts, hosted applications, backup systems, and disaster-recovery sources have been identified.
- [ ] Websites, social-media accounts, online postings, and changing web content have been identified.
- [ ] Audio, video, photographs, surveillance, access-control, geolocation, and telematics data have been identified.
- [ ] Source code, design files, technical data, logs, audit trails, and system-generated records have been identified where relevant.
- [ ] Automatic deletion, ephemeral messaging, retention limits, overwrite cycles, and inactive-account processes have been addressed.
- [ ] Collection preserves relevant metadata, attachments, message families, context, and system relationships.
- [ ] Collection methods and personnel are documented.
- [ ] Search, filtering, deduplication, sampling, and exclusion decisions are documented.
- [ ] Corrupted, inaccessible, encrypted, obsolete, or unavailable sources are identified and escalated.
- [ ] Privileged, confidential, proprietary, regulated, and personal information is separately controlled.
- [ ] Production copies are distinguished from preservation copies.
- [ ] Alteration, deletion, loss, or unexplained gaps are escalated immediately.
- [ ] Preservation scope is reassessed after new pleadings, defenses, discovery, expert work, or court rulings.

### E. Paper Records, Physical Evidence, and Inspections
- [ ] Relevant contracts, correspondence, notes, files, ledgers, plans, drawings, photographs, and paper records are secured.
- [ ] Original documents are distinguished from copies.
- [ ] Handwritten annotations, attachments, envelopes, and transmission information are preserved.
- [ ] Relevant products, components, equipment, vehicles, samples, materials, property, and other physical evidence are identified.
- [ ] Evidence location, custodian, condition, packaging, and identifying information are documented.
- [ ] Chain-of-custody and transfer records are maintained.
- [ ] Property condition is documented before inspection, repair, testing, alteration, movement, sale, or disposal.
- [ ] Scene, premises, land, structure, and equipment inspections are considered promptly.
- [ ] Other interested parties receive notice of inspections or testing where required.
- [ ] Destructive testing, consumption, alteration, repair, or disposal does not occur without documented authorization and appropriate procedural safeguards.
- [ ] Experts receive written preservation and handling instructions.
- [ ] Samples, testing protocols, raw data, calibration materials, photographs, and laboratory records are preserved.
- [ ] Hazardous, perishable, unstable, or costly evidence has a documented preservation plan.
- [ ] Insurance, storage, security, environmental, and access requirements are addressed.
- [ ] Any loss, alteration, contamination, commingling, or chain-of-custody issue is escalated immediately.

### F. Third-Party Preservation and Record Collection

| Third party | Information or evidence sought | Preservation request sent | Receipt confirmed | Expected retention limit | Legal process required | Follow-up date | Status |
|---|---|---|---|---|---|---|---|
| [NAME] | [DESCRIPTION] | [DATE] | [DATE] | [DATE OR UNKNOWN] | [YES OR NO] | [DATE] | [STATUS] |

- [ ] Third parties holding potentially relevant evidence have been identified.
- [ ] Known or suspected retention and overwrite periods are documented.
- [ ] Preservation requests are specific as to persons, subjects, date ranges, systems, and evidence categories.
- [ ] Receipt or delivery of each request is confirmed.
- [ ] A preservation request is not treated as compelling production.
- [ ] Consent, authorization, subpoena, court order, or other process needed to obtain the material is separately evaluated.
- [ ] Objection, privacy, confidentiality, privilege, burden, and protected-record issues are considered.
- [ ] Follow-up and renewal dates precede expected deletion or disposition.
- [ ] Court intervention is evaluated where preservation remains uncertain.
- [ ] Production received from a third party is checked against the requested scope.
- [ ] Missing, incomplete, or altered records are documented and followed promptly.
- [ ] Authenticity, custodian, certification, and admissibility needs are identified.
- [ ] Third-party preservation and production events are checked for resulting discovery or motion deadlines.

### G. Privilege, Confidentiality, and Restricted-Access Controls
- [ ] Attorney-client communications are identified and protected.
- [ ] Attorney work product and litigation-preparation materials are separately controlled.
- [ ] Joint-defense, common-interest, insurer, consultant, expert, and other privilege issues are evaluated where applicable.
- [ ] Medical, mental-health, educational, employment, financial, tax, trade-secret, proprietary, and personal records receive appropriate access controls.
- [ ] Protective orders, confidentiality agreements, sealing orders, and statutory restrictions are indexed.
- [ ] Confidentiality designations are applied and challenged under the controlling procedure.
- [ ] Privilege-review protocols are documented.
- [ ] Privilege logs or other required disclosures have assigned deadlines.
- [ ] Redactions are quality-checked and do not obscure nonprotected information unnecessarily.
- [ ] Inadvertent-production and clawback procedures are documented.
- [ ] A claim of privilege is not waived, withdrawn, or disclosed without authorization.
- [ ] Restricted-access materials are not filed publicly without required protection.
- [ ] Sealed and restricted filings are checked for clerk acceptance and correct docket treatment.
- [ ] Access permissions permit timely review by authorized personnel.
- [ ] Confidentiality duties continue through appeal, enforcement, closure, and lawful disposition.

### H. Preservation Repository and Index

- Document repository: [FILE LOCATION]
- Evidence repository: [FILE LOCATION]
- Preservation index: [FILE LOCATION]
- File-naming convention: [CONVENTION]
- Repository administrator: [NAME]
- Last reconciliation: [DATE AND TIME]
- Next preservation review: [DATE AND TIME]

- [ ] Repository access is limited to authorized persons.
- [ ] Access, download, alteration, and transfer activity is recorded where appropriate.
- [ ] File names identify the matter, custodian or source, document or evidence type, date, and deadline ID where applicable.
- [ ] Native, processed, redacted, produced, and exhibit versions are clearly distinguished.
- [ ] Original and amended documents are clearly distinguished.
- [ ] Superseded orders, pleadings, schedules, and calculations remain accessible.
- [ ] Hash values, checksums, or other integrity measures are maintained where used.
- [ ] Backup and disaster-recovery procedures are documented.
- [ ] Repository migration or vendor transfer preserves metadata, organization, and access controls.
- [ ] Sealed, privileged, and highly confidential materials are separately secured.
- [ ] Exhibit custody and return instructions are recorded.
- [ ] Every deadline ID links to or identifies its supporting materials.
- [ ] Closed and completed deadlines retain their supporting materials.
- [ ] Retention and lawful-destruction decisions are documented.

### I. Preservation Reconciliation and Transfer Gate
- [ ] Preserved documents have been compared against the court docket.
- [ ] Preserved documents have been compared against the consolidated register.
- [ ] Pleading, discovery, motion, trial, judgment, appellate, and enforcement files are complete through the review date.
- [ ] Outstanding collection, transcript, exhibit, or third-party materials have assigned deadlines.
- [ ] Every preservation risk has a responsible person and follow-up date.
- [ ] Sealed and confidential materials are separately controlled.
- [ ] Physical evidence and chain-of-custody records are current.
- [ ] Litigation-hold recipients and compliance status are current.
- [ ] New custodians, devices, systems, and repositories have been considered.
- [ ] Transfer to successor personnel includes the preservation index and access instructions.
- [ ] Successor personnel have confirmed access to all repositories.
- [ ] No evidence was released, returned, altered, or destroyed solely because responsibility changed.
- [ ] Any preservation deficiency or loss was escalated.
- [ ] Required second review has been completed.

- Preservation completed by: [NAME]
- Completion date and time: [DATE AND TIME]
- Outstanding preservation issue: [ISSUE OR NONE]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Protective action: [ACTION OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]

## 16. Primary Verification, Second Review, and Final Deadline Status

### A. Primary Verification

I certify that I identified the operative Georgia forum and triggering event; reviewed the governing authority and applicable version; applied the governing computation rules; evaluated known case-specific modifiers; calculated the legal, protective, and internal deadlines; reviewed all related and dependent deadlines; updated the consolidated register and master calendar; and preserved the supporting materials.

- [ ] Court, county, forum, jurisdiction, and venue verified.
- [ ] Parties, capacities, claims, defenses, and relief affecting the deadline reviewed.
- [ ] Authority and applicable version verified.
- [ ] Trigger and alternative triggers verified.
- [ ] Governing period verified.
- [ ] Time computation completed.
- [ ] Filing, service, notice, receipt, issuance, acceptance, and entry distinguished.
- [ ] Limitation, repose, tolling, stay, extension, continuance, waiver, consent, and superseding-event issues reviewed.
- [ ] Local rules, standing orders, judge-specific procedures, case orders, and filing requirements reviewed.
- [ ] Consequences and available procedures following noncompliance reviewed.
- [ ] Related and dependent deadlines reviewed.
- [ ] Stage-specific intake completed.
- [ ] Consolidated-register entry confirmed.
- [ ] Master-calendar entries confirmed.
- [ ] Supporting documents and calculation materials preserved.
- [ ] Verified without unresolved issue.
- [ ] Verified subject to the flags in Section 14.
- [ ] Not verified; escalation required.
- [ ] Governing period remains Verification required before calculation.
- [ ] Earliest protective deadline remains active.
- [ ] Second review has been assigned.

- Deadline ID: [DEADLINE ID]
- Primary verifier: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Verification date and time: [DATE AND TIME]
- Primary trigger determination: [DETERMINATION]
- Primary calculated deadline: [DATE AND TIME]
- Primary internal deadline: [DATE AND TIME]
- Unresolved flags: [FLAGS OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]

### B. Primary-Verifier Stage Confirmation
- [ ] Limitation, repose, notice, demand, and pre-suit requirements reviewed.
- [ ] Complaint, filing, summons, service, and service diligence reviewed.
- [ ] Responsive pleading, defenses, counterclaims, jury demand, and default reviewed.
- [ ] Amendment, joinder, substitution, and relation-back issues reviewed.
- [ ] Case-management, scheduling, and early-disposition issues reviewed.
- [ ] Discovery, requests for admission, subpoenas, depositions, experts, and supplementation reviewed.
- [ ] Electronically stored information and evidence preservation reviewed.
- [ ] Motions, summary judgment, evidentiary issues, and hearings reviewed.
- [ ] Temporary, injunctive, receivership, attachment, or other provisional relief reviewed.
- [ ] Mediation, settlement, formal offers, dismissal, and implementation reviewed.
- [ ] Pretrial, jury, trial, verdict, and bench-decision issues reviewed.
- [ ] Judgment, costs, fees, sanctions, interest, and immediate compliance reviewed.
- [ ] Post-judgment motions, appellate procedure, record, transcript, stay, and remand reviewed.
- [ ] Enforcement, collection, renewal, registration, payment, and satisfaction reviewed.
- [ ] Inapplicable stages were marked not applicable rather than left blank.

### C. Independent Second Review

The second reviewer shall independently confirm the Georgia authority, applicable version, forum, trigger, governing period, computation method, modifying events, legal deadline, internal deadline, related and dependent deadlines, calendar entries, consolidated-register entries, verification flags, and supporting documentation. The second reviewer shall independently reproduce the calculation rather than merely approve the primary verifier’s result.

- [ ] Georgia authority and applicable version independently confirmed.
- [ ] Court, county, forum, subject-matter jurisdiction, personal jurisdiction, and venue independently reviewed.
- [ ] Party identity, capacity, standing, and service status independently reviewed where material.
- [ ] Trigger independently confirmed from the controlling document or event.
- [ ] Alternative triggers independently considered.
- [ ] Governing period independently confirmed.
- [ ] Computation independently reproduced.
- [ ] Weekend, holiday, closure, filing-cutoff, and time-zone effects independently reviewed.
- [ ] Filing, service, notice, receipt, issuance, acceptance, and entry events independently distinguished.
- [ ] Limitation, repose, tolling, stay, extension, continuance, waiver, consent, and superseding events independently reviewed.
- [ ] Statewide rules, local rules, standing orders, judge-specific procedures, case orders, and contractual provisions independently reviewed.
- [ ] Consequences and available procedures following noncompliance independently reviewed.
- [ ] Earliest protective deadline confirmed.
- [ ] Legal deadline confirmed.
- [ ] Earlier internal deadline confirmed.
- [ ] Related and dependent deadlines confirmed.
- [ ] Effects on other deadline IDs confirmed.
- [ ] Calendar and consolidated-register entries confirmed.
- [ ] Supporting documents and preservation status confirmed.
- [ ] Verification flags resolved or properly escalated.
- [ ] Correction required.
- [ ] No correction required.

### D. General Civil Stage-Specific Second Review
- [ ] Accrual, limitation, repose, tolling, pre-suit notice, and condition-precedent issues independently reviewed.
- [ ] Proper court, county, parties, capacities, claims, and remedies independently reviewed.
- [ ] Filing, summons, service method, service date, and diligence independently reviewed.
- [ ] Responsive-pleading, waiver, counterclaim, jury-demand, and default issues independently reviewed.
- [ ] Amendment, joinder, substitution, relation-back, dismissal, and renewal issues independently reviewed.
- [ ] Scheduling-order and case-management deadlines independently reviewed.
- [ ] Discovery service, response, admission, supplementation, subpoena, deposition, and expert deadlines independently reviewed.
- [ ] Privilege, confidentiality, protective-order, and evidence-preservation controls independently reviewed.
- [ ] Motion, summary-judgment, response, hearing, and evidentiary deadlines independently reviewed.
- [ ] Temporary and interlocutory relief, bond, service, hearing, expiration, and review issues independently reviewed.
- [ ] Mediation, formal offer, settlement, dismissal, and implementation deadlines independently reviewed.
- [ ] Pretrial, witness, exhibit, jury, trial, verdict, and proposed-judgment deadlines independently reviewed.
- [ ] Judgment entry, finality, costs, fees, sanctions, interest, and compliance independently reviewed.
- [ ] Post-judgment motion, appellate route, cross-appeal, record, transcript, stay, and remand issues independently reviewed.
- [ ] Enforcement, exemption, priority, registration, renewal, payment, and satisfaction issues independently reviewed.

### E. Difference and Correction Record

- Second reviewer’s trigger determination: [DETERMINATION]
- Second reviewer’s governing period: [PERIOD]
- Second reviewer’s calculated deadline: [DATE AND TIME]
- Second reviewer’s internal deadline: [DATE AND TIME]
- Difference from primary calculation: [DIFFERENCE OR NONE]
- Cause of difference: [CAUSE OR NOT APPLICABLE]
- Controlling calculation: [PRIMARY, SECOND, REVISED, OR UNRESOLVED]
- Correction or resolution: [DETAILS]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Calendar corrected: [DATE AND TIME OR NOT APPLICABLE]
- Register corrected: [DATE AND TIME OR NOT APPLICABLE]
- Correction communicated: [DATE AND TIME OR NOT APPLICABLE]

- [ ] Difference resolved before the earliest possible deadline.
- [ ] Protective deadline remains active pending resolution.
- [ ] Corrected dates were entered in every calendar and control system.
- [ ] Superseded dates were preserved and marked obsolete.
- [ ] Responsible and backup personnel were notified.
- [ ] Client notification was completed where required.
- [ ] Unresolved disagreement was escalated to a supervising attorney.

- Second reviewer: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Review date and time: [DATE AND TIME]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]

### F. Final Deadline Status

- Deadline ID: [DEADLINE ID]
- Final triggering event: [EVENT]
- Final trigger date and time: [DATE AND TIME]
- Final governing period: [PERIOD]
- Final legal deadline: [DATE AND TIME]
- Final internal deadline: [DATE AND TIME]
- Final status: [OPEN, COMPLETED, EXTENDED, TOLLED, STAYED, WAIVED, MISSED, SUPERSEDED, OR OTHER STATUS]
- Compliance date and time: [DATE AND TIME]
- Proof of compliance: [DOCUMENT DESCRIPTION]
- Proof location: [FILE LOCATION]

- [ ] Deadline remains open.
- [ ] Required action completed timely.
- [ ] Filing or submission accepted.
- [ ] Required service or notice completed.
- [ ] Clerk or court acceptance confirmed.
- [ ] Deadline extended or recalculated.
- [ ] Deadline tolled, stayed, or suspended.
- [ ] Right or procedure knowingly waived.
- [ ] Deadline superseded by a revised deadline.
- [ ] Deadline missed or potentially missed and immediately escalated.
- [ ] No further action required.
- [ ] Follow-up deadline created.
- [ ] Consolidated register updated.
- [ ] Related deadlines reviewed for resulting changes.
- [ ] Master calendar and case-control materials reconciled.
- [ ] Responsible and backup personnel notified.
- [ ] Client notified where required.
- [ ] Supporting materials preserved.
- [ ] Primary verification complete.
- [ ] Second review complete.
- [ ] Unresolved flags remain and are formally escalated.

- Follow-up action: [ACTION OR NONE]
- Follow-up deadline: [DATE AND TIME OR NOT APPLICABLE]
- Follow-up deadline ID: [DEADLINE ID OR NOT APPLICABLE]
- Affected related deadline IDs: [DEADLINE IDS OR NONE]
- Responsible person: [NAME]
- Backup responsible person: [NAME]
- Next status review: [DATE AND TIME OR NOT APPLICABLE]

### G. Completion and Acceptance Control
- [ ] Filed document matches the approved final version.
- [ ] Correct case number, court, county, parties, and capacities were used.
- [ ] Filing occurred before the operative cutoff.
- [ ] Required fee was accepted.
- [ ] Required attachments, exhibits, affidavits, verifications, and certificates were included.
- [ ] Confidentiality, redaction, sealing, and restricted-access requirements were satisfied.
- [ ] Required recipients were served by the verified method.
- [ ] Filing, service, delivery, and receipt records were preserved.
- [ ] Docket entry accurately reflects the filing or disposition.
- [ ] Any rejection, deficiency, or correction notice was resolved.
- [ ] Court or clerk action created a new deadline.
- [ ] Every resulting deadline was entered in the consolidated register.
- [ ] Completion was communicated to responsible and backup personnel.

### H. Closure Control

A deadline may be closed only after compliance, acceptance, resulting deadlines, and related-deadline effects have been verified.

- [ ] Compliance is supported by documentary proof.
- [ ] Acceptance or docketing is confirmed.
- [ ] No correction or deficiency remains outstanding.
- [ ] All resulting deadlines have been entered.
- [ ] Related deadline IDs were reviewed.
- [ ] Superseded dates remain preserved.
- [ ] Final status was communicated.
- [ ] Supporting documents and calculations are preserved.
- [ ] The deadline-verification record is complete.
- [ ] Closure was approved by the responsible attorney.
- [ ] Closure was independently confirmed.

- Closure approved by: [NAME AND TITLE]
- Closure date and time: [DATE AND TIME]
- Independent closure confirmation by: [NAME AND TITLE]
- Confirmation date and time: [DATE AND TIME]

## 17. General Civil Stage-Specific Intake Summary

| Stage or proceeding | Potential deadlines | Deadline IDs assigned | Earliest possible deadline | Unresolved issue | Responsible person | Second review required |
|---|---|---|---|---|---|---|
| Limitation, repose, and pre-suit requirements | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Complaint, filing, summons, and service | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Responsive pleadings, defenses, and default | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Amendment, joinder, substitution, and dismissal | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Case management and scheduling | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Discovery, subpoenas, depositions, and experts | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Motions, summary judgment, and hearings | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Temporary and interlocutory relief | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Mediation, settlement, formal offers, and dismissal | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Pretrial, jury, trial, and verdict | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Judgment, costs, fees, interest, and compliance | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Post-judgment motions and appellate review | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |
| Enforcement, collection, renewal, and satisfaction | [NUMBER] | [DEADLINE IDS OR NONE] | [DATE AND TIME] | [ISSUE OR NONE] | [NAME] | [YES OR NO] |

- [ ] Every potential deadline identified during stage-specific intake has been entered in the consolidated register.
- [ ] Each entry is marked verified, provisional, disputed, contingent, recurring, completed, stayed, waived, or superseded.
- [ ] Each legal deadline has an earlier internal deadline.
- [ ] Dependencies among trial-level, appellate, administrative, bankruptcy, probate, insurance, indemnity, and enforcement matters are recorded.
- [ ] The earliest reasonably possible expiration controls pending final verification.
- [ ] Every unresolved issue has a verification flag.
- [ ] Immediate protective action was taken where verification could not be completed before the earliest possible expiration.
- [ ] Responsible and backup personnel acknowledged each assigned deadline.
- [ ] Required second review was initiated.
- [ ] The stage-transition gate was scheduled before responsibility transfer.

- Intake completed by: [NAME]
- Completion date and time: [DATE AND TIME]
- Register updated by: [NAME]
- Register update date and time: [DATE AND TIME]
- Earliest open deadline: [DATE AND TIME]
- Unresolved flags: [FLAGS OR NONE]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]

## 18. General Civil Stage-Transition Deadline Gate

- Current stage: [CASE STAGE]
- Next stage: [CASE STAGE]
- Proposed transition date: [DATE]
- Register last reconciled: [DATE AND TIME]
- Trial-court docket reviewed through: [DATE AND TIME]
- Appellate docket reviewed through: [DATE AND TIME OR NOT APPLICABLE]
- Administrative or related docket reviewed through: [DATE AND TIME OR NOT APPLICABLE]
- Earliest open legal deadline: [DATE AND TIME]
- Earliest open internal deadline: [DATE AND TIME]

Before the matter advances:

- [ ] Every applicable stage-specific intake prompt has been completed.
- [ ] Every known triggering event has been recorded.
- [ ] Every current and anticipated deadline has been entered in the consolidated register.
- [ ] Every deadline has a unique deadline ID.
- [ ] Every legal deadline has an earlier internal deadline.
- [ ] Every related, dependent, contingent, alternative, and recurring deadline has been identified.
- [ ] Relationships among deadlines have been recorded and reviewed.
- [ ] Georgia jurisdiction, court, county, forum, and venue have been verified where material.
- [ ] Party identity, capacity, standing, and service status have been verified where material.
- [ ] Governing authority and applicable version have been verified for the legally relevant date.
- [ ] Every applicable verification flag has been resolved or formally escalated.
- [ ] Every extension, tolling event, stay, continuance, waiver, consent, amendment, and superseding event has been entered.
- [ ] The effect of each modifying event on all related deadlines has been reviewed.
- [ ] Applicable statewide rules, local rules, standing orders, judge-specific procedures, case orders, contractual provisions, and filing procedures have been reviewed.
- [ ] Required client decisions and authorizations are documented.
- [ ] Required second review is complete.
- [ ] Supporting documents and evidence are preserved.
- [ ] Consolidated register, master calendar, docket, and case-control materials are reconciled.
- [ ] Completed, stayed, waived, and superseded deadlines remain preserved and properly marked.
- [ ] No unresolved issue prevents transition.

### A. Pre-Suit to Complaint and Service
- [ ] Claims, defenses, remedies, parties, capacities, standing, jurisdiction, and venue are identified.
- [ ] Limitation, repose, accrual, tolling, notice, demand, exhaustion, affidavit, and condition-precedent issues are controlled.
- [ ] Insurance, indemnity, subrogation, lien, and third-party interests are identified.
- [ ] Preservation instructions and immediate protective measures are active.
- [ ] The complaint and requested relief are complete.
- [ ] Summons issuance, service method, service address, process server, and diligence controls are assigned.
- [ ] Every filing and service event has a resulting-deadline review.

### B. Service to Responsive Pleadings and Default
- [ ] Service and response triggers are independently verified for each defendant.
- [ ] Pre-answer motion and answer deadlines are separately controlled.
- [ ] Waivable defenses, jury demands, counterclaims, crossclaims, and third-party claims are evaluated.
- [ ] Newly added parties have summons and service controls.
- [ ] Default status is independently reviewed for each defendant.
- [ ] Cure, opening, damages-proof, hearing, and judgment requirements are controlled.
- [ ] Operative pleadings define the current claims, defenses, parties, and requested relief.

### C. Pleadings to Case Management and Discovery
- [ ] Threshold jurisdiction, venue, arbitration, service, party, and pleading motions are resolved or controlled.
- [ ] The scheduling order has been entered and decomposed into individual deadlines.
- [ ] Amendment, joinder, disclosure, discovery, expert, mediation, motion, pretrial, and trial deadlines are entered.
- [ ] Preservation scope has been reassessed.
- [ ] Discovery needed for early disposition, mediation, experts, and trial is prioritized.
- [ ] Emergency and provisional orders are calendared for service, hearing, expiration, compliance, and review.

### D. Discovery to Dispositive Motions or Mediation
- [ ] Written discovery, requests for admission, depositions, subpoenas, inspections, examinations, and expert work are complete or assigned.
- [ ] Responses, productions, verifications, privilege materials, and supplements are complete or deficiencies are controlled.
- [ ] Discovery disputes and compliance orders have assigned deadlines.
- [ ] Evidence required for summary judgment is identified and authenticated.
- [ ] Motion filing, response, reply, hearing, and proposed-order deadlines are entered.
- [ ] Mediation attendance, authority, submissions, confidentiality, and fee requirements are controlled.
- [ ] Preservation obligations remain active.

### E. Motions or Mediation to Pretrial and Trial
- [ ] Dispositive, evidentiary, and expert motions are resolved or controlled.
- [ ] Remaining claims, defenses, parties, damages, and equitable issues are identified.
- [ ] Settlement and dismissal status is documented.
- [ ] Settlement implementation duties remain separately calendared.
- [ ] The pretrial order reflects the operative pleadings and rulings.
- [ ] Witness, exhibit, subpoena, deposition-designation, jury-material, and trial deadlines are entered.
- [ ] Client attendance, settlement authority, trial risks, and objectives are documented.
- [ ] Trial materials and evidence-preservation controls are complete.

### F. Trial or Disposition to Judgment
- [ ] Verdicts, findings, rulings, exhibits, transcripts, and submissions are preserved.
- [ ] Any inconsistency, omission, or reserved issue has an assigned response deadline.
- [ ] Proposed judgment and findings responsibilities are assigned.
- [ ] The entered judgment has been obtained and compared with the verdict, decision, or settlement.
- [ ] Every claim and party has been accounted for.
- [ ] Costs, fees, sanctions, interest, and immediate compliance obligations are controlled.
- [ ] Finality, post-judgment, appellate, stay, and enforcement issues are protectively calendared.

### G. Judgment to Post-Judgment Review
- [ ] Judgment entry and finality are independently verified.
- [ ] Each contemplated post-judgment motion has a verified trigger and deadline.
- [ ] The actual effect of each motion on appellate timing has been determined.
- [ ] Direct, discretionary, interlocutory, and cross-appeal procedures are distinguished.
- [ ] The earliest protective appellate deadline remains active.
- [ ] Client review instructions are documented.
- [ ] Notice, application, certificate, service, acceptance, record, and transcript responsibilities are assigned.
- [ ] Stay, supersedeas, bond, security, and interim-compliance issues are controlled.
- [ ] Remittitur, mandate, and remand events are monitored.

### H. Judgment to Enforcement or Satisfaction
- [ ] Enforceability and stay status are verified.
- [ ] Current judgment balance, interest, costs, fees, credits, and offsets are independently calculated.
- [ ] Judgment duration, dormancy, revival, renewal, lien, and expiration issues are controlled.
- [ ] Post-judgment discovery and selected enforcement procedures are properly initiated.
- [ ] Exemptions, priorities, third-party claims, foreign registration, and bankruptcy issues are controlled.
- [ ] Every recovery is credited.
- [ ] Nonmonetary compliance is documented.
- [ ] Full or partial satisfaction status is verified.
- [ ] Release, cancellation, discharge, and closure obligations are entered.

### I. Unresolved-Issue and Protective-Action Control

- Unresolved issues: [ISSUES OR NONE]
- Affected deadline IDs: [DEADLINE IDS OR NONE]
- Open verification flags: [FLAGS OR NONE]
- Required protective action: [ACTION OR NONE]
- Protective-action deadline: [DATE AND TIME OR NOT APPLICABLE]
- Responsible person: [NAME]
- Escalated to: [NAME AND TITLE OR NOT APPLICABLE]
- Transition authorized: [YES, NO, OR CONDITIONALLY]

- [ ] No unresolved issue affects the proposed transition.
- [ ] Unresolved issues have been formally escalated.
- [ ] The earliest protective deadline remains active.
- [ ] Required protective filings or actions were completed.
- [ ] Conditional transition will not impair any claim, defense, right, or remedy.
- [ ] Transition is withheld pending resolution where necessary.
- [ ] Successor personnel received the register, calendar, flags, preservation index, and supporting materials.
- [ ] Successor personnel confirmed access to the docket, repositories, and control systems.
- [ ] Responsibility transfer was acknowledged in writing.
- [ ] No deadline was removed or deferred solely because responsibility changed.

### J. Responsible-Person Certification

I certify that the general civil stage-transition deadline gate has been completed; the stage-specific intake responses and consolidated related-deadline register have been reviewed and reconciled; all Georgia forum, authority, trigger, computation, filing, service, modifier, preservation, and dependency issues have been addressed; and all unresolved time-sensitive issues have been resolved or escalated before the earliest reasonably possible expiration.

- Responsible person: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Certification date and time: [DATE AND TIME]

### K. Second-Reviewer Approval
- [ ] Transition approved.
- [ ] Transition conditionally approved subject to: [CONDITIONS]
- [ ] Transition denied pending resolution of: [ISSUES]
- [ ] Stage-specific intake independently reviewed.
- [ ] Consolidated register independently reviewed.
- [ ] Master calendar independently reviewed.
- [ ] Docket and case-control materials independently reviewed.
- [ ] All open and anticipated deadlines accounted for.
- [ ] Deadline dependencies and resulting dates confirmed.
- [ ] Verification flags resolved or properly escalated.
- [ ] Protective deadlines remain active where required.
- [ ] Preservation and repository controls confirmed.
- [ ] Responsibility transfer confirmed.

- Second reviewer: [NAME]
- Title: [TITLE]
- Signature: [SIGNATURE]
- Approval date and time: [DATE AND TIME]

### L. Transition and Responsibility-Transfer Record

- Transition effective: [DATE AND TIME]
- Outgoing responsible person: [NAME]
- Incoming responsible person: [NAME]
- Incoming backup responsible person: [NAME]
- Register transferred: [DATE AND TIME]
- Calendar access confirmed: [DATE AND TIME]
- Docket access confirmed: [DATE AND TIME]
- Supporting materials transferred: [DATE AND TIME]
- Preservation index transferred: [DATE AND TIME]
- Open flags acknowledged: [YES, NO, OR NOT APPLICABLE]
- Earliest deadline acknowledged: [DATE AND TIME]

- [ ] Incoming responsible person reviewed all open legal and internal deadlines.
- [ ] Incoming responsible person reviewed all provisional, disputed, contingent, and recurring deadlines.
- [ ] Incoming responsible person reviewed every open verification flag.
- [ ] Incoming responsible person reviewed all stays, extensions, continuances, amendments, and superseding events.
- [ ] Incoming responsible person confirmed access to the docket, calendar, register, repositories, and supporting materials.
- [ ] Incoming responsible person accepted responsibility in writing.
- [ ] Backup responsible person confirmed receipt and access.
- [ ] Preservation duties and litigation-hold responsibilities were transferred.
- [ ] No deadline was removed or deferred solely because responsibility changed.

- Incoming responsible person signature: [SIGNATURE]
- Acknowledgment date and time: [DATE AND TIME]
- Backup responsible person signature: [SIGNATURE]
- Backup acknowledgment date and time: [DATE AND TIME]
