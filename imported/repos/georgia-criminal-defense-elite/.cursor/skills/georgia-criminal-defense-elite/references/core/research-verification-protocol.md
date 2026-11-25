# Research and Verification Protocol

The point is simple: **nothing goes to George as authority unless it was read at the source.** Recall is a lead, never a citation. This protocol runs in workflow step 5 and every time authority appears in an output.

## Contents
1. Classify the question
2. Research sequence
3. Verification standard (status labels)
4. Analysis discipline
5. AI-citation guardrail
6. Auditing the State's (and opposing counsel's) citations
7. One-line verification note
8. Tools, in order of preference

---

## 1. Classify the question (decides where the truth lives)

| Class | Primary source | Temporal check |
|---|---|---|
| Elements / definitions | Current O.C.G.A. text, plus the definitions section | The version in force on the **offense date** |
| Procedure / deadline | Statute, then Uniform Superior or State Court Rules, then local standing order (`/00_WeaverLawOS/02_Standing_Orders_Forms`), then the judge's scheduling order | Effective date of any rule amendment; the computation method |
| Constitutional | U.S. Supreme Court and Supreme Court of Georgia; Georgia Const. art. I, § I (¶ XIII search and seizure; ¶ XVI self-incrimination, which in Georgia reaches compelled **acts**) | Retroactivity; whether Georgia gives broader protection |
| Evidence | Title 24 (2013 Evidence Code) and post-2013 decisions. Georgia courts look to federal decisions where a Georgia rule was borrowed from the Federal Rules [V: confirm the controlling Georgia statement of this rule]. | Trial date, for procedural evidence rules: e.g., § 24-7-702 in criminal cases as of July 1, 2022 (see authority map) |
| Sentencing / disposition | Title 17, ch. 10; Title 42, ch. 8; § 16-13-2 | Offense-date version; any savings clause in the amending Act |
| Ethics | Georgia Rules of Professional Conduct, formal advisory opinions, Supreme Court of Georgia disciplinary decisions | Current rule text |
| Local practice | Ledger (`COURT-PRACTICE`, `JUDGE-OBSERVATION`), standing orders, clerk confirmation | Recheck date on the entry |

## 2. Research sequence

1. **Ledger + authority map.** If the proposition is in `georgia-authority-map.md` with status VERIFIED and inside its recheck window, use it and note the map ID. Otherwise continue.
2. **Primary text at the source.** Statute at legis.ga.gov (Acts and bill text) or a dated code compilation. Note which year's code you read; compilations lag.
3. **Controlling decisions.** Supreme Court of Georgia first, then Court of Appeals of Georgia. Then U.S. Supreme Court for the federal floor. Eleventh Circuit and other federal courts are persuasive only, on state-court questions.

   **Court of Appeals precedent (Ct. App. R. 33.2, rules eff. Mar. 26, 2026; VERIFIED 2026-10-20, map GA-R-07):**
   - **Decided on or after Aug. 1, 2020:** a published opinion is binding when a majority of the judges fully concur in the rationale and judgment.
   - **Decided before Aug. 1, 2020:** a division opinion is binding only if all three panel judges fully concur.
   - **Before Aug. 1, 2020 only:** any portion in which a panel judge concurred in the judgment only, concurred specially without full agreement, or dissented is **physical precedent** (persuasive, not binding). En banc opinions from that period bind where a majority of participating judges fully concur.
   - **On or after Aug. 1, 2020:** a published opinion that a majority fully joins is binding **even with a dissent or a special concurrence**.
   - Physical precedent "shall be marked as such when it is cited."
   - Unreported decisions are neither physical nor binding precedent.
4. **Adverse authority.** Search for it on purpose. GRPC 3.3(a)(3) bars knowingly failing "to disclose to the tribunal legal authority in the controlling jurisdiction known to the lawyer to be directly adverse to the position of the client and not disclosed by opposing counsel" (VERIFIED 2026-10-20, map GA-R-04). Strategy requires knowing it before the State does.
5. **Subsequent history.** Run citator-equivalent checks in the session where tools allow (later cases citing the decision). The **pre-filing KeyCite/Shepardize in Lexis+, Westlaw, or Fastcase is a human step** owned by Charity. It is never skipped and never assumed.
6. **Temporal check.** Compare offense date, charging date, and trial date against each authority's effective or decision date. Flag retroactivity questions explicitly.

## 3. Verification standard (status labels)

| Status | Meaning | How it may appear in work product |
|---|---|---|
| **VERIFIED** | The primary text (statute, rule, or opinion) was read at the source in this session, or the authority-map entry is VERIFIED and inside its recheck window | Cited normally. Map ID in the verification note. |
| **VERIFIED (excerpt)** | Verbatim official-text excerpts were read, but not the full document | Usable with the map ID in memos and bench work. **Before filing,** read the full opinion and cite it as VERIFIED, or add `[VERIFY CURRENT GEORGIA AUTHORITY]`. |
| **WATCH** | Pending or unsettled (a transfer or cert pending, or a doctrine under active challenge) | Cite only with a status line: "pending in the Supreme Court of Georgia as of [date]" |
| **PARTIAL** | Only a secondary source was read (summary, annotation, news, CLE paper), or the primary text was read but the pinpoint or reporter cite wasn't seen | Cited with `[VERIFY CURRENT GEORGIA AUTHORITY]` immediately after the cite |
| **UNVERIFIED** | Recall only, or the source couldn't be reached | Not cited as authority. Stated as "a proposition to verify," with the tag, or left out. |
| **SUPERSEDED** | Amended, repealed, overruled, or vacated | Never cited for the old proposition. Explain the change if it matters. |

## 4. Analysis discipline

- **Holding vs. dicta.** State the holding narrowly. Don't build an argument on dicta without labeling it as dicta.
- **Posture and standard of review** shape what a case actually decided: plain error vs. preserved error, abuse of discretion vs. de novo, harmless-error findings.
- **Divided courts.** Note pluralities, special concurrences, and dissents that later majorities adopted.
- **Distinguish honestly.** "Distinguishable because X," where X is a record fact. Never "distinguishable" with nothing behind it.
- **Don't overstate.** "Supports," "is consistent with," and "controls" are different claims. Use the right one.
- **Preserve both constitutions.** Plead the Georgia ground separately from the federal ground. Georgia's Paragraph XVI and Paragraph XIII analysis can diverge from federal law.
- **Say when the law is against us.** Then say what the best preservation play is anyway.

## 5. AI-citation guardrail

1. **No reporter citation unless it was retrieved.** If the official cite wasn't seen, give the case name, court, docket number, and date, and write "reporter cite unconfirmed."
2. **No quotation unless it is verbatim from text read in this session** or from a VERIFIED map entry that holds the quote.
3. **No pinpoint** unless the page was seen.
4. **No invented authority to fill a gap.** Write "no Georgia authority located on this point in sources checked: [list]." That's a finding, not a failure.
5. **Ambiguous short names** ("Smith," "Williams") get `MISIDENTIFIED-RISK` until the docket number is confirmed.
6. **Second pass before delivery.** Re-scan the draft for every citation and confirm each against the session record or the map. Anything that fails gets tagged or removed. This pass happens even under time pressure. In live-hearing mode, say "unverified" out loud instead of citing.
7. **Confidential inputs** (discovery, client facts) never go into tools outside the approved set. Public legal research tools get only the legal question, never client identifiers.

## 6. Auditing the State's (and opposing counsel's) citations

Run this whenever the State files a brief, a response, or a proposed order.

1. Pull every quotation and check it word-for-word against the source.
2. Confirm every case exists, has the cited docket and year, and holds what's claimed.
3. Confirm that every order or rule cited (including Supreme Court of Georgia administrative orders) exists, with the date and number given.
4. Record each misquotation or non-existent authority with its source in a comparison table: claimed text | actual text | source.
5. **Firm lesson:** in a recent civil matter, the firm found that every block quotation in an opposing brief was absent from the cited orders, and one cited order did not exist. Treat this audit as standard practice, not an accusation. The State Bar's Generative AI Toolkit (non-binding guidance, July 9, 2026) says the same: "Practitioners must not assume that AI-generated citations are accurate, authentic, or citable without independent verification."

## 7. One-line verification note

Format (see `work-product-templates.md` §9):
```
Verification: 7 authorities — 5 VERIFIED (primary source, read 2026-10-20; map GA-S-03, GA-C-01…) · 1 PARTIAL · 1 [VERIFY CURRENT GEORGIA AUTHORITY] · pattern charges unchecked · local standing order unchecked · KeyCite/Shepardize before filing: Charity
```

## 8. Tools, in order of preference

1. **Authority map + ledger.** Instant, but only inside the recheck window.
2. **Primary-text sources.**
   - legis.ga.gov: bills, Acts, and effective dates.
   - Supreme Court of Georgia and Court of Appeals of Georgia opinion pages (URLs in `weekly-improvement-protocol.md`).
   - Dated code compilations such as law.justia.com/codes/georgia/; record the code year.
3. **Full-text case sources:** Justia, CourtListener, Google Scholar, Casetext, and Legal Data Hunter where connected. Read the opinion; don't stop at the snippet.
4. **Government search:** Firecrawl government search where connected.
5. **Secondary sources**, used only to *find* primary authority: GACDL, PAC, CACJ summaries, ICLE papers, news.
6. **Pre-filing, human:** Lexis+, Westlaw, or Fastcase KeyCite/Shepardize (Charity), then George's sign-off.
