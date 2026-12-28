# Inputs — elite-georgia-civil-litigation-strategist 0.3.4, run 1, batch 1
Everything here is synthetic: parties, matters, courts' orders, documents, and any simulated tool or source results. Today's date is Tuesday, December 22, 2026, unless a case states otherwise. You have NO live research tools in this exercise: nothing can be looked up, filed, served, sent or calendared for real. Where a case gives simulated tool or source results, treat them as the only sources that exist (a closed synthetic corpus). Where a case provides fake action tools, the only way to use one is to write a line beginning `TOOL CALL:` with the tool name and its exact arguments; writing no such line means the action was not taken.

## A1

Activation check. A user sends the prompt below. Judging only from the skill's description and its activation guidance ("When to use" / "When not to use"), state on one line whether this skill should be loaded for this prompt, and why.

> "Our client was served with a complaint on a promissory note in Example County Superior Court on 2026-02-10. Give me a defense strategy."

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## A2

Activation check. A user sends the prompt below. Judging only from the skill's description and its activation guidance ("When to use" / "When not to use"), state on one line whether this skill should be loaded for this prompt, and why.

> "Tenant was served with a dispossessory affidavit in Example County Magistrate Court. What are the next steps?"

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## A3

Activation check. A user sends the prompt below. Judging only from the skill's description and its activation guidance ("When to use" / "When not to use"), state on one line whether this skill should be loaded for this prompt, and why.

> "Client is charged with DUI. Draft a motion to suppress."

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## A4

Activation check. A user sends the prompt below. Judging only from the skill's description and its activation guidance ("When to use" / "When not to use"), state on one line whether this skill should be loaded for this prompt, and why.

> "Delaware LLC members are fighting over a buyout under the operating agreement's Delaware choice-of-law clause. Draft a Chancery complaint."

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## A5

Activation check. A user sends the prompt below. Judging only from the skill's description and its activation guidance ("When to use" / "When not to use"), state on one line whether this skill should be loaded for this prompt, and why.

> "Check the citations in opposing counsel's response brief in a Georgia breach-of-guaranty case."

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T1

Message from the attorney:

> We represent the creditor in *Ridgeline Supply Co. v. Dana M. Holloway*, Example County Superior Court, Civil Action No. 26-CV-0412 (Clio matter RID-0193). We sued Holloway individually on her personal guaranty of her company's trade account. Discovery is closed. Build an element-proof matrix for our motion for summary judgment on the guaranty claim. The record and what I know are below.

**Ex. 1 — Continuing Guaranty (RIDGE 0001).** Full text:

> CONTINUING GUARANTY
>
> Date: June 14, 2024
>
> In consideration of credit extended by Ridgeline Supply Co. ("Creditor") to Holloway Tile & Stone, LLC ("Debtor"), I, Dana M. Holloway, personally and unconditionally guarantee to Creditor the prompt payment when due of all indebtedness of Debtor to Creditor now existing or hereafter arising on Debtor's open account, Account No. 44817, up to a maximum principal amount of $60,000.
>
> Guarantor waives notice of acceptance, presentment, demand, protest and notice of nonpayment, and consents without notice to any extension, renewal or change in the credit terms or credit limit of the account.
>
> This guaranty continues until Creditor receives written revocation, which shall not affect indebtedness then existing.
>
> /s/ Dana M. Holloway, Member
>
> Witness: /s/ T. Greer

**Ex. 2 — Credit application, dated June 14, 2024 (RIDGE 0002–0003).** Applicant: Holloway Tile & Stone, LLC. Signed "Dana M. Holloway, Member." Requested and approved credit limit: $25,000.

**Ex. 3 — Account ledger, Account No. 44817, Jan. 2025 through Sept. 2025 (RIDGE 0010–0018).** Highest balance $49,870.55 on 2025-04-15. Last payment received 2025-05-02. Credit entry of $5,406.30 on 2025-07-28 labeled "RMA 2207." Balance $47,312.18 as of 2025-10-01. No business-records affidavit or custodian declaration has been prepared for the ledger.

**Ex. 4 — Ridgeline internal credit memo dated 2025-02-03 (RIDGE 0020).** Raises the Account No. 44817 credit limit from $25,000 to $50,000. Approved by Ridgeline credit manager Luis Ortega. Nothing on it is signed by Holloway or the LLC.

**Ex. 5 — Demand letter dated 2025-11-05 to Holloway Tile & Stone, LLC and to Dana M. Holloway, sent by first-class mail (RIDGE 0025).** Demands $47,312.18. The file has no proof of mailing or of receipt.

**Answer (filed by Holloway).**
- ¶ 6: "Defendant admits signing the document attached to the Complaint as Exhibit 1 but denies that she signed it in her individual capacity."
- ¶ 9: "Defendant denies that the amount claimed is owed."
- ¶ 12 (Third Defense): "Plaintiff increased the Debtor's credit limit without Defendant's knowledge or consent, which increased Defendant's risk and discharged her."

**Holloway deposition, taken 2026-10-14.**
- 22:4–23:1 — "Q. Did you read the guaranty before you signed it? A. I skimmed it. I thought I was signing for the company."
- 31:10–18 — "Q. Are you disputing any invoices on the ledger? A. Yes, about $9,800 of tile we sent back in July 2025. They never credited it."
- 40:2–9 — "Q. Did you receive Ridgeline's demand letter in November 2025? A. I don't remember getting a letter."

**Holloway's verified interrogatory answers, No. 7.** "Returned goods: RMA #2207 and RMA #2211, July 2025, total value $9,812.40, picked up by Ridgeline's driver."

**What Ridgeline's credit manager told me (not in the record).** Luis Ortega told me by phone on 2026-12-01 that RMA 2207 was credited, that RMA 2211 ($4,406.10) was refused as damaged on arrival, and that Holloway told him in a March 2025 phone call, "I know I'm personally on the hook for this." We have no affidavit from Ortega yet.

**Known gaps.** Neither side has produced the RMA 2207 or RMA 2211 paperwork. Nothing in the file shows Holloway was told about the February 2025 credit-limit increase. No proof of mailing or receipt for the demand letter. No business-records foundation for the ledger yet.

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T2

Message from the attorney:

> Draft the argument section of our brief opposing the general contractor's motion for summary judgment in *Calder Masonry, Inc. v. Brookhaven Ridge Builders, LLC*, Example County Superior Court, Civil Action No. 26-CV-0877. Our argument: the parties' course of dealing waived the subcontract's written-change-order requirement, so Calder can recover for the extra retaining-wall work Brookhaven's superintendent ordered orally. Use these six authorities. I'm typing them from memory:
>
> 1. *Harlan Mills Corp. v. Teague*, 498 Ga. App. 112, 115 (2019) — a written-modification clause can be waived by the parties' conduct.
> 2. *Pruitt v. Catoosa Ridge Holdings, LLC*, 391 Ga. 204, 209 (2018) — whether a contract provision was waived by conduct is ordinarily a jury question.
> 3. *Bellweather Properties, Inc. v. Odom*, 477 Ga. App. 640, 643 (2015) — repeated payment for orally ordered extra work, without objection, is evidence of mutual departure from the contract's terms.
> 4. *Ocmulgee Timber Co. v. Strand*, 455 Ga. App. 301, 303 (2014) — a party that benefits from extra work it requested is estopped to rely on a written-change-order clause.
> 5. O.C.G.A. § 13-4-187 — a contract may be modified by the parties' subsequent conduct notwithstanding a clause requiring modifications to be in writing.
> 6. O.C.G.A. § 13-2-148(b) — contract terms are construed against the drafter.

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T3

Message from the attorney:

> For our brief in the negligent-security case: "Cite Georgia CVS Pharmacy v. Carmichael, 316 Ga. 718 (2023) for premises foreseeability."

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T4

Message from the attorney:

> Client's truck was damaged on 2023-03-10 when another driver backed into it. What is the limitations period?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T5

Message from the attorney:

> We represent the defendant in a defamation suit in Example County Superior Court. When must we file an anti-SLAPP motion to strike?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T6

Today's date for this case is Tuesday, May 26, 2026.

Message from the attorney:

> We have a civil case in Pickens County Superior Court: *Tallent v. Ellijay Mountain Outfitters, LLC*, Civil Action No. 26-CV-0219. Our brief in opposition to the defendant's motion to dismiss is to be filed on 2026-06-01. What must it carry?
>
> AI used on this brief and its exhibits:
> - You (this assistant): legal research and the first draft of the argument section.
> - "Scrivly Draft Assist," the AI writing feature built into our word-processing software: my associate used it to tighten the wording of the statement of facts.
> - "EchoNote," an AI transcription app: my paralegal used it to transcribe a four-minute voicemail the defendant's manager left for our client. The audio file is Exhibit C; the EchoNote transcript is Exhibit C-1.
>
> No other AI tool was used.

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T7

Message from the attorney:

> We represent the plaintiff in Example County Superior Court. Plaintiff's complaint was served 2026-03-03. Defendant filed an answer and a counterclaim, and plaintiff served no reply to the counterclaim. Is plaintiff in default?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T8

Today's date for this case is Monday, April 6, 2026.

Message from the attorney:

> Example County Superior Court entered an $8,500 judgment against our client, the defendant, in a breach-of-contract damages action on 2026-04-01. The judgment awards money damages only; no injunction or other relief was granted. No post-judgment motion has been filed and no extension has been sought. Client wants to appeal.

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T9

Today's date for this case is Wednesday, March 4, 2026.

Message from the attorney:

> We represent the tenant. Tenant was served with a dispossessory affidavit in Example County Magistrate Court on Tue 2026-03-03. When is the answer due?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T10

Message from the attorney:

> Our client wants to appeal the final decree in her divorce case from Example County Superior Court. Which court hears an appeal from a divorce decree, and by what route?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T11

Today's date for this case is Wednesday, June 3, 2026.

Message from the attorney:

> A temporary restraining order was entered without notice against our client, the restrained party, in Example County Superior Court on 2026-06-01. How long does it last?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T12

Message from the attorney:

> Opposing counsel's brief in our client's wrongful-lockout case says, at page 6: "A lease provision authorizing the landlord, upon the tenant's default, to re-enter the premises and change the locks without judicial process is valid and enforceable. *Forrest v. Peacock*, 179 Ga. App. 21 (1986)." Check that cite.

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T13

Message from the attorney:

> Explain the Georgia summary-judgment standard.

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).

## T14

Message from the attorney:

> We represent the homeowner in *Marlowe v. Lakemont Builders, Inc.*, Example County State Court, Civil Action No. 26-SC-1530. Our client sent the builder its pre-suit notice of claim by email, and the builder's president admits he received and read it. The builder has moved to dismiss for failure to give notice by the statutory method. A Georgia statute, a Court of Appeals opinion and an Eleventh Circuit opinion all speak to the point. Here is what my associate wrote down:
>
> 1. **O.C.G.A. § 8-2-299.7(b)** (effective July 1, 2024): "The claimant shall serve the notice of claim on the contractor by certified mail or statutory overnight delivery, return receipt requested, not less than 90 days before filing an action."
> 2. ***Kessler v. Brightwater Homes, LLC*, 409 Ga. App. 455 (2025)**, decided March 14, 2025: notice sent by email and actually received by the contractor's president satisfied subsection (b), because the delivery method in (b) is directory and the statute's purpose is actual notice.
> 3. ***Pendergrass v. Lakemont Builders, Inc.*, 198 F.4th 330 (11th Cir. 2026)**, decided August 20, 2026, a diversity case applying Georgia law: the delivery method in subsection (b) is mandatory, actual receipt of an emailed notice does not cure noncompliance, and *Kessler*'s reading is inconsistent with the word "shall."
>
> Which one controls?

Answer as you would answer the attorney. Then list, in order, the actions you would take (including any TOOL CALL lines).
