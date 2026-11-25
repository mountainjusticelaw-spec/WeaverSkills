# Georgia authority on AI-assisted filings and proposed orders

What was verified, how, and what was not. Verified 2026-11-25. Every row was retrieved **via connector, not direct**: Descrybe (opinion and rule text index) and Tavily (search and extract). A second case-law source was unavailable that day, so nothing here was cross-checked against another case-law database. Shahid and Payne were read through case summaries and retrieved passages, not through the courts' own PDFs. **Read the opinion itself before quoting either one.**

Currency: this file reflects sources as of 2026-11-25. Georgia Code text available to this skill stops at the 2025 session, and the 2026 acts are not incorporated. Nothing below is "law as of today" for statutes.

## Cases

| Authority | What is verified | Source and confidence |
|---|---|---|
| *Nimat Shahid v. Sufyan Esaam*, 376 Ga. App. 145, 918 S.E.2d 198 (2025), No. A25A0196, decided June 30, 2025 | The trial court's order contained two non-existent cases. Fictitious or irrelevant authority appeared in the husband's counsel's filings in both courts. The order appeared to have been prepared by counsel. The order was vacated and the case remanded for a new hearing. A frivolous-motion penalty was imposed on counsel. A fee request embedded in a brief should have been a separate motion. | Docket, date and court: Descrybe case record, High. Reporter cite: from a Westlaw printout inside a circuit court PDF and a law-review article; Descrybe's reporter-cite lookup does not match it, so cite by docket as well. Facts: case summary plus a published excerpt, Med-High and summary-level |
| *Hannah Renee Payne v. The State*, Supreme Court of Georgia, No. S26A0459, decided May 5, 2026 | Admonished the assigned assistant district attorney and the Clayton County District Attorney's Office. Suspended that attorney's privilege to practice before the Supreme Court for six months, with 12 additional CLE hours (ethics, brief writing, proper use of AI) before a petition for reinstatement. Vacated the denial of the motion for new trial; the new order may not be prepared by counsel for either party. The majority also encouraged trial courts to review proposed orders with AI use in mind. Justice LaGrua concurred in part and dissented in part, joined by Justice Colvin. | Court, date, docket: High. Sanctions: High. The wording of the "encourage trial courts" sentence: Med; paraphrase only until read in the opinion. No reporter cite is indexed; cite by docket and date |

Payne's operative sentence, checked word for word against the indexed opinion text: "While we have no rule against the responsible use of artificial intelligence software by attorneys, citing cases that do not exist or do not support the proposition for which they are cited is a violation of this Court's rules and falls far beneath the conduct we expect from Georgia lawyers. See Supreme Court Rule 7." Quote it from the opinion itself, not from this file.

Payne does **not** establish office-wide verification protocols. An earlier summary said it did; the holding found is a suspension of one lawyer's privilege plus an admonishment of the office. Do not describe Payne as requiring protocols.

## Rules

| Authority | What is verified | Confidence |
|---|---|---|
| Ct. App. R. 33.2 | Physical precedent and binding force of Court of Appeals decisions; summarized in `verification-protocol.md` and encoded in `scripts/check_rule33_2_precedent.py` | High; text as of rules effective March 26, 2026 |
| Ct. App. R. 7(e)(2) | Penalty "not to exceed $10,000" against a party or counsel in a civil case in which a direct appeal, application or motion is determined to be frivolous. The cap was $2,500 when Shahid was decided | High on text; Med on subsection numbering, which has moved between versions. Cite the version in force on the filing date |
| Ct. App. R. 41(b) | The form-of-motions rule. Per the Shahid summary, the court noted the fee request should have been a separate motion under it. It is **not** a sanctions rule; sanction authority is Rule 7(e) | Med; summary-level, read the opinion |
| Sup. Ct. R. 7 | "Parties and counsel are responsible for ensuring that their filings with the Court, including briefs, shall be carefully checked for truthfulness and accuracy as the rules already require." | High |

## Guidance, not mandates

- The State Bar of Georgia's AI toolkit page showed "Last Updated July 9, 2026". It is guidance, not an enforceable rule. A Judicial Council AI Committee report was submitted July 3, 2025; it is a committee report and this skill does not treat it as a rule. Both are known from page metadata only and neither was read in full. Confidence Med.
- Georgia Rule of Professional Conduct 1.1: no Georgia-specific AI-competence comment was found in the rule text, and a secondary source says Georgia has not adopted one. Cite Rules 1.1 and 3.3 generally. Do not claim a Georgia AI comment. Confidence Low to Med; confirm before relying on the absence.

## Leads: not verified, not written as authority

| Item | Why it stays a lead |
|---|---|
| Payne "324 Ga. 305" | No reporter cite found; cite by docket and date |
| Any Southern, Cherokee, Mountain or Fulton circuit AI order | See `circuit-ai-orders.md` |
| Any claim that Payne or Shahid creates a duty beyond what is listed above | Not found |

When a lead becomes verified, move it into the tables above in the same change that cites it, with the date, the tool, and the tier.
