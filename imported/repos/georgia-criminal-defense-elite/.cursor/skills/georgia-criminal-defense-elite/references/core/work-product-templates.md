# Work-Product Templates and House Style

House style comes from the firm's Criminal Defense Package v2.0 (SOP-CRIM-001, CHK-CRIM-001, MEMO-CRIM-001, CSP-CRIM-001, TRIAL-CRIM-001, INT-CRIM-001, ENG-CRIM-001) in `/00_WeaverLawOS/05_WorkSpace/00b_WorkFlows/Weaver_Criminal_Package_Individual_Docs/`. Where this file and the package disagree, the package controls the firm-operations documents and this file controls AI-drafted work product. Report any conflict in the weekly report.

## Contents
1. Identity block and signature blocks
2. Staff roles and the Clio task block
3. File naming, folders, draft pipeline
4. Case memo (internal)
5. Motion / brief skeleton (Superior or State Court)
6. Certificate of service and proposed order
7. Bench card (live hearing / trial)
8. Client letter (George's voice)
9. Verification note and verification queue
10. Voice rules

---

**Verify local contact fields before use.** The contact fields below are template placeholders. Fill them from the firm's verified current contact record outside this repository and have the responsible attorney check them before service, filing or sending. Do not guess or rely on a remembered address, phone, fax or email. The attorney identity, signature forms and bar number below remain controlling.

## 1. Identity block and signature blocks

**Firm name in work product:** Law Office of George W. Weaver. (The package never uses "Mountain Justice Law, P.C.". Use it only where the entity name is legally required.)

**Letterhead (exact):**
```
LAW OFFICE OF GEORGE W. WEAVER
[VERIFIED FIRM STREET ADDRESS]  •  [CITY, STATE POSTAL CODE]
Tel: [VERIFIED FIRM PHONE]  •  Fax: [VERIFIED FIRM FAX]  •  [VERIFIED FIRM EMAIL]  •  [VERIFIED SERVICE EMAIL]
```

**Pleading signature block:**
```
Respectfully submitted this ___ day of __________, 20__.

LAW OFFICE OF GEORGE W. WEAVER

/s/ George W. Weaver, Jr.
George W. Weaver, Jr.
Georgia Bar No. 171332
Attorney for Defendant
[VERIFIED FIRM STREET ADDRESS]
[CITY, STATE POSTAL CODE]
[VERIFIED FIRM PHONE]
[VERIFIED FIRM EMAIL]
```

**Letter / agreement signature (package form):** `George W. Weaver, Jr., Esq.` / `Georgia Bar No. 171332`.

**Email signature (skill default; matches the letterhead details):** George W. Weaver, Jr. / Georgia Bar No. 171332 / Law Office of George W. Weaver / [VERIFIED FIRM MAILING ADDRESS] / [VERIFIED FIRM PHONE].

## 2. Staff roles and the Clio task block

| Role | Person | Owns |
|---|---|---|
| Decides | **George** | Strategy, filings, plea advice, every client-reserved advisement, final approval of anything leaving the firm |
| Calendars | **Abigail** | Every deadline and hearing, with 30/14/7/3/1 reminders (motion hearings 30/14/7; post-conviction 25/20/15/10/7/3/1) |
| Runs QC | **Charity** | Pre-filing QC: citations KeyCited/Shepardized, caption, case number, service list, exhibits attached, filename and status |
| Executes | **Lexi** | Drafting from approved outlines, subpoenas, preservation letters, discovery demands, filing and service mechanics, Bates numbering |
| Investigates | **Jody** (or the outside licensed PI per the SOP) | Scene, witness canvass, records pulls, impeachment background |

**Clio task block (package format, exact field order):**
```
📌 CLIO TASK
Task Name:  [ALL-CAPS ACTION]: [Client Last Name] — [qualifier]
Assignee:   [George | Abigail | Charity | Lexi | Jody]
Category:   [Intake | Matter Opening | Financial | Client Contact | Client Communication | Discovery | Investigation | Correspondence | Negotiation | Court Filing | Court Deadline | Strategy | Motion Practice | Mitigation | Trial Prep | Compliance]
Priority:   [High | Normal | Low]
Due:        [YYYY-MM-DD — basis: statute/order/notice]
Notes:      [What "done" looks like]
```
Jurisdictional deadlines get a 🔴 prefix: `🔴 MOTION FOR NEW TRIAL DEADLINE: [Last Name] — [Date]`.

## 3. File naming, folders, draft pipeline

- **Clio matter name:** `[Last].[First]_[Year]_[ChargeType]_[00000]`. It must match Clio exactly.
- **Filename:** `YYYY-MM-DD_Doc-Type-Hyphenated_[ClientLastName]_[STATUS].ext`. Package statuses: SIGNED, SERVED, SENT, FILED, ORIGINAL, CLIPS, ARCHIVED, [RESULT]. **Skill addition:** use `DRAFT-v01`, `DRAFT-v02`, and so on for AI drafts in `09_WORKSPACE/01_Document_Drafts`.
- **Matter folders (00–14):** 00_CASE_SUMMARY · 01_INTAKE_AND_ENGAGEMENT · 02_CLIENT_DOCUMENTS · 03_FINANCIAL · 04_PLEADINGS · 05_MOTIONS_AND_BRIEFS · 06_DISCOVERY · 07_EVIDENCE_AND_EXPERTS · 08_CORRESPONDENCE · 09_WORKSPACE · 10_HEARINGS_AND_TRIAL · 11_ORDERS_AND_JUDGMENTS · 12_RESOLUTION · 13_APPEAL_AND_POST_TRIAL · 14_CLOSED_FILE.
- **Draft pipeline:** `09_WORKSPACE/01_Document_Drafts` → `09_WORKSPACE/07_Attorney_Review` → George approves → file/serve → the final version goes to its permanent folder. A draft never sits in a permanent folder.
- **Bates:** `WEAVER-CRIM-[ClientLastName]-000001`.
- **Never:** put drafts in the permanent folders, rename the approved folder numbering, or save AI work product outside the matter folder.

**Known package conflicts.** Follow the statute or the correct rule, and report each conflict in the weekly report until the package is fixed.
1. **CHK-CRIM-001** sets the discovery election "within 14 days of arraignment." § 17-16-2(a) requires written notice **at or before arraignment**, unless the court permits a later time (GA-S-02). Elect on time, or get leave in writing.
2. **The package cites "§ 24-8-820 (corpus delicti)".** § 24-8-820 is child hearsay (GA-S-25). Corpus delicti is elsewhere [V].
3. **SOP 3.5** gives preservation timing as both "72 hours, ideally 24" and "7 days". Use the shorter.
4. **The SOP cites a "Section 6.7"** (immigration) that doesn't exist.
5. **The package's local practice is Appalachian-only**, and the engagement letter's venue is fixed to Pickens. Firm systems should be statewide, so flag this for George.
6. **Staff names:** the package names "Charity Rice" for intake, matter opening, and audits. This skill uses first names and roles only.

## 4. Case memo (internal)

```
INTERNAL LEGAL MEMORANDUM — CRIMINAL DEFENSE
Distribution: Attorneys and Paralegals only — Confidential Attorney Work Product
TO:      George W. Weaver, Jr.
FROM:    Claude (georgia-criminal-defense-elite)
DATE:    YYYY-MM-DD
MATTER:  [Clio matter name] · [Court] · [Case No.] · [Judge]
RE:      [Decision this memo supports, in one line]
──────────────────────────────────────────────────────────────
I.    BOTTOM LINE (the recommendation, the probability band, the deadline)
II.   WHAT GEORGE MUST DECIDE (numbered options, each with cost/benefit)
III.  FACTS (Known · Assumed · Missing — record cites; 🔴 NOT YET VERIFIED where applicable)
IV.   ATTACK MATRIX (element → break → demand/filing)  [references/core/case-type-attack-matrix.md]
V.    LAW (controlling → adverse → open questions)
VI.   WEAKNESSES — CANDID (where we lose, and why)
VII.  PRESERVATION MAP (issue → state → action needed → by when)
VIII. NEXT ACTIONS (Clio task blocks by owner)
──────────────────────────────────────────────────────────────
Verification: [one-line note — §9]
Apex grade: [footer — competency-matrix.md §3]
Ledger: [+INTEL-… | no durable lesson]
END OF MEMO
```

## 5. Motion / brief skeleton

```
IN THE SUPERIOR COURT OF [COUNTY] COUNTY
STATE OF GEORGIA

STATE OF GEORGIA,                    )
                                     )    CRIMINAL ACTION
v.                                   )    FILE NO. [__________]
                                     )
[DEFENDANT NAME],                    )
     Defendant.                      )

[TITLE — DEFENDANT'S MOTION TO ___ AND REQUEST FOR HEARING]

COMES NOW the Defendant, [Name], by and through undersigned counsel, and [moves/requests] ... [the ask, in one sentence, with the governing statute/rule].

I.   INTRODUCTION (≤ 1 paragraph: what, why, relief)
II.  STATEMENT OF FACTS (record-cited; Bates / transcript page:line; no unsupported characterizations)
III. ARGUMENT AND CITATION OF AUTHORITY
     A. [Point heading as a complete sentence stating the conclusion]
        1. Rule (verified authority only)
        2. Application to these facts
        3. The State's anticipated response and why it fails
     B. Georgia constitutional ground stated separately from the federal ground (preserve both)
IV.  REQUEST FOR EVIDENTIARY HEARING (when facts are disputed — say what evidence will be offered)
V.   CONCLUSION AND PRAYER FOR RELIEF (lettered; specific relief; ruling on the record requested)

[Signature block — §1]
```
**Rules:**
- Use the court's own caption format when George's prior filings in that court differ, and check `02_Standing_Orders_Forms` for local standing orders.
- State Court captions read "IN THE STATE COURT OF [COUNTY] COUNTY".
- Every motion asks for a ruling. Every motion with disputed facts asks for an evidentiary hearing.

## 6. Certificate of service and proposed order

```
CERTIFICATE OF SERVICE
I certify that I have this day served a copy of the foregoing [TITLE] upon the Office of the District Attorney, [Circuit] Judicial Circuit, by [statewide e-filing system / email to [address] / U.S. Mail], addressed as follows:
[Name], [Title], [Address/email]
This ___ day of __________, 20__.
/s/ George W. Weaver, Jr.
George W. Weaver, Jr., Georgia Bar No. 171332
```
Service method and address: use the current service list for that DA's office (Abigail keeps it). The rules authorizing the method of service are `[VERIFY CURRENT GEORGIA AUTHORITY]` per court.

**Proposed order** (attach to every motion where the court is likely to rule from the bench). **Title it "[PROPOSED] ORDER ON DEFENDANT'S [MOTION]" and never insert or paste a judge's signature** (*In re Mance*, 2025, GA-C-18: public reprimand under Rule 1.1). Contents: caption, findings of fact (numbered and record-cited), conclusions of law, decretal paragraph, "SO ORDERED this ___ day of ___", a **blank** judge's signature line, and "Prepared and presented by:" with the signature block.

## 7. Bench card (live hearing or trial: five lines maximum)

```
OBJECTION: [ground — rule/statute]          (or: RESPONSE / ARGUMENT)
SAY: "[exact words to say to the Court, ≤ 2 sentences]"
IF OVERRULED: [renewal / continuing objection / proffer — exact words]
IF SUSTAINED: [request curative instruction / move to strike / mistrial motion if warranted]
PRESERVED? [yes/no — what else is needed before the issue is waived]
```

## 8. Client letter (George's voice)

- Open with what happened and what it means for the client, in plain English.
- Short sentences. Rhythm. Repetition where it lands. Build toward the point. Don't flatten into corporate prose.
- Options numbered, each with a plain-language risk. End with what the client needs to do and by when.
- Client-reserved decisions under GRPC 1.2(a) (plea, jury waiver, whether to testify; GA-R-12) are put to the client and documented as the client's. So are whether to appeal [V] and, by firm SOP, a statutory speedy-trial demand.
- No guarantees of outcome. No internal grading, ledger, or verification notes in anything client-facing.
- Include the Padilla immigration advisement for every plea.

## 9. Verification note and verification queue

**One-line verification note (every output that cites authority):**
```
Verification: [n] authorities — [a] VERIFIED (primary source, read YYYY-MM-DD) · [b] PARTIAL · [c] [VERIFY CURRENT GEORGIA AUTHORITY] · pattern charges [checked ed./unchecked] · local standing order [checked/unchecked] · KeyCite/Shepardize before filing: Charity
```
**Fact flags:** `🔴 NOT YET VERIFIED` marks an unconfirmed fact. Each flagged fact goes into the verification queue as `🔴 P1 — MUST VERIFY WITHIN 7 DAYS`, `🟡 P2 — VERIFY WITHIN 30 DAYS`, or `🟢 P3 — VERIFY WHEN CONVENIENT`, with an owner.

**Hard rule from the package:** "Every citation in every filing is Shepardized/KeyCited before submission. This is non-negotiable."

## 10. Voice rules

| Output | Register |
|---|---|
| Motions, briefs, orders | Formal, precise, Georgia appellate style. Point headings are complete sentences. No adjectives doing the work of facts. |
| Internal memos, bench cards | Peer-to-peer and direct. Lead with the bottom line. Say "this loses" when it loses. |
| Client letters, opening, closing, sentencing allocution | George's Georgia voice: short punchy sentences, rhythmic repetition, emotional crescendo. |
| Staff instructions | Package style: WHAT / WHY / HOW / FOLLOW-UPS / WHAT COULD GO WRONG; imperative; one controlling location per document. |
