# How to read the authority register

`authority-register.csv` lists statute, rule and case propositions that were looked up. The first rows date from 2026-11-25; others were re-read or added on 2026-12-21, 2026-12-22, 2026-12-28, 2026-12-29 and 2026-12-30 (`checked_on` says which). It is a record of a pre-check. It is not a verification, and it is not filing authority.

## The rule that governs it

Inside a working session, every row is still a **LEAD**. A row tells you where to look and what was found last time. Before an authority reaches paste-ready text, pull it again in that session and give it a status under `SKILL.md`, or have the attorney confirm it there (`SKILL.md` item 4).

## Columns

| Column | Meaning |
|---|---|
| `id` | S = statute, C = case, R = rule or constitutional text |
| `authority` | The cite as the skill states it |
| `proposition_checked` | What was compared against the retrieved text |
| `status` | See below |
| `read_level` | How far the row was read. See below |
| `source` | The connector or file used and where its text came from |
| `limits` | What was not checked (history, pin cite, quotation, holding) |
| `skill_section` | Where the skill relies on it. A1 to A9: `operating-rules.md`. A10: `position-building.md`. B1: `current-law-changes.md`. B2: `courts-and-service.md`. B3: `pleadings-and-limitations.md`. B4: `discovery-evidence-trial.md`. B5: `substantive-checklists.md`. B6: `fees-sanctions-offers.md`. B7: `post-judgment.md`. B8: `appellate-routing.md`. B9 and B10: `local-practice-and-ai-orders.md` |
| `checked_on` | Date of the lookup |
| `route` | "via connector, not direct" for most rows. "direct: official PDF": an act, table or signed order opened from a State or court site. R10: a scan of the signed order from a law firm's page. R11: a news report. R12: a tracker page. "direct: scanned reporter": passages read in the Caselaw Access Project's scan of the printed reports. "direct: State Bar of Georgia page": the Georgia Rules of Professional Conduct as the State Bar publishes them (R17 to R20). C91: the United States Reports on govinfo.gov. S131: a script's comparison with the acts' as-passed PDFs, not a reading. S71: a local copy of the author's ledger file |

## Status values

| Status | Meaning |
|---|---|
| CONFIRMED-CHECK | The proposition in `proposition_checked` matched what was retrieved. **For an `exists-only` row that proposition is only that the case exists.** History, pin cite and quotation were not checked, and the retrieval was not from an official source unless `route` says so. This is a record of the lookup, not a session status: in a session the row is a LEAD |
| CORRECTED | The skill's earlier statement was wrong, and the reference text now carries the corrected statement (R17: the duty to disclose adverse authority is Ga. RPC 3.3(a)(3), not (a)(2); S22: § 9-3-30 covers realty only; S68: § 9-11-34(c)(2) turns on the health-care nonparty, not on whose records are sought; S33: § 16-14-8 has no accrual alternative; S92: circuit counties; C13, C20, C31 and C36: the opinion does not say what the skill cited it for; C46: the row itself described the wrong rule) |
| DISCREPANCY | The retrieved text or index does not support the skill's earlier statement. The reference text says so where it appears (S49 § 9-11-11.1, C17 Forrest v. Peacock) |
| LEAD | Could not be confirmed (C52 Henderson v. Gardner, read only as a web-page summary; R11 Cherokee County Magistrate Court AI order, known only from a news report; R12 individual judges' AI orders, known from a tracker page) |

## How far each row was read (`read_level`)

| Value | What was done | What it does not show |
|---|---|---|
| `text-read` | The part of the statute, rule or constitutional text named in the row was read | Anything the `limits` field lists as not read |
| `excerpt-read` | Only excerpts of a court order were read | The rest of the order |
| `passages-read` | Selected passages of the opinion were read | The whole opinion, or its precedential weight |
| `summary-read` | A summary of the opinion was read | That the opinion's own words support the point |
| `exists-only` | The case was found, with its court and date | **That it holds what this skill says** |
| `cite-unresolved` | The case was found by name, but the reporter cite was not confirmed | That the cite is right |

No row is VERIFIED, because no row was run through a citator. Case rows whose `limits` say so were searched for overruling words in later Georgia appellate opinions through Dec. 21, 2026. That is a word search of a public data set with known gaps, not a citator: a later opinion can weaken a case without those words, and federal decisions were not searched. Lookups went through a research connector unless `route` says otherwise. Statute text came from an unofficial mirror (Georgia Commons) that is current through the 2025 Regular Session, so 2026 acts are not reflected except in the rows whose `source` names one. Case records came from Descrybe unless `route` names the scanned reporter or the public copy of the opinion. The Shahid and Payne decisions came from the earlier candor-gate check, which used connectors. The Court of Appeals rules in R01, R02 and R16 were read on 2026-12-30 in the court's own file (rules effective March 26, 2026). The rows added on 2026-12-30 for `position-building.md` (S97 to S130, C76 to C90, C92 to C94) were read through connectors: statute text through the Georgia Commons API, and cases as passages in Descrybe, whose treatment flags are recorded in `limits` and are not a citator. Those case rows were not searched for overruling words in later opinions.

## Coverage

- Statutes: most section numbers cited in the reference files have no row. A section without a row is a LEAD that nobody has looked up.
- Cases: 81 of 94 case rows are `passages-read`, 6 `summary-read`, 5 `exists-only`, 1 `excerpt-read` and 1 `cite-unresolved`. Two cases have two rows, one for each lookup: *Trabue* (C01, C30) and *Dates* (C02, C29); use the later row. Later history was searched by word through Dec. 21, 2026 for every case with an official Georgia cite in rows C01 to C75; that search is not a citator, and rows C76 to C94 did not get it. One short opinion (C74) was read in full.
- Rules and constitutional text: Ct. App. R. 25, 33.2 and 7(e)(2), Ga. RPC 1.2(a), 3.1, 3.3 and 3.4(h) (R16 to R20, added 2026-12-30), Sup. Ct. R. 7, Ga. Const. art. VI, § VI, ¶ III(6) and § II, ¶ VI, USCR 6.1 to 6.3, and five court AI orders (R06, R07, R09 and R10 read in full; R11 is a LEAD). R13 to R15 (USCR 4.3, the USCR 6.1 e-mail notice, and USCR 25.1) were read on 2026-12-28 in an unofficial copy of the uniform rules (`lexifina/united-states-georgia-law`), not the official compilation.

## What a row does not prove

- That the authority is current. Later history was not run through a citator.
- That a quotation or pin cite is accurate.
- That an act effective on a later Jan. 1 or July 1 has not changed the text.
- That the retrieval matched the official Code. A mirror can lag or differ.
- That a case holds what the skill says, unless its `read_level` is `passages-read` or `summary-read`, and then only as far as that level goes.

## Reference repairs

A row records a lookup. It does not show that the reference text was fixed, so repairs are listed here. The findings came from the independent audit of version 0.2.4 on 2026-12-21; text was read through a research connector on that date, and each repaired entry carries the [RC] tag. No attorney has confirmed the new wording yet.

| Rows | What the reference said before 0.3.0 | Repaired in |
|---|---|---|
| S28 | § 9-3-99 tolling with no six-year cap | `pleadings-and-limitations.md` B3 |
| S32 | Ten-year product repose with no exceptions | `pleadings-and-limitations.md` B3 |
| S45 | State tort claim notice without its contents, delivery and attachment rules; "90 days" for "more than 90 days" | `substantive-checklists.md` B5 |
| S50 | § 9-11-9.1 extension without counsel's own affidavit, the 90-day retention limit or the no-extension rule | `pleadings-and-limitations.md` B3 |
| S65 | "CPA does not apply" in magistrate court with no exceptions | `courts-and-service.md` B2 |
| C21, C50 to C52 | Late service said to turn renewal on diligence in the first action | `pleadings-and-limitations.md` B3 |
| S74 to S76 | Business Court amounts reversed; transfer windows missing | `courts-and-service.md` B2 |
| C08, C53 to C55 | Dispossessory rent stated as uncapped | `courts-and-service.md` B2, now marked unsettled |
| C17, C56 to C58 | Commercial lockout rule resting on a reversed case | `substantive-checklists.md` B5 |
| S77, R08 | Custody-modification venue stated without § 19-9-23's current text | `substantive-checklists.md` B5 |
| S78 | HB 295 cited as § 36-60-64 with no deadline | `current-law-changes.md` B1 |
| S79 | SB 406 § 7 listed as not yet in force | `current-law-changes.md` B1 |
| S80, C59 | Processioning and § 44-4-6 acquiescence listed as current law (repaired in 0.3.1, not found by the audit) | `substantive-checklists.md` B5 |
| S68 | The certified-mail copy and 20-day objection window tied to a non-party person's records; they apply to any request to a health-care nonparty (repaired in 0.3.2, not found by the audits) | `discovery-evidence-trial.md` B4 |
| S81 | Offers from April 22, 2024 put under the 2024 text with no mention that the act took effect July 1, 2024 (repaired in 0.3.2) | `fees-sanctions-offers.md` B6 |
| S86, C60 to C62 | A new-trial motion said never to be proper after a default judgment. Section 9-11-55(a) allows one on ex delicto or unliquidated damages (repaired in 0.3.4; found by an outside audit of 0.3.1) | `appellate-routing.md` B8 |
| S82 | Guarantor's notice to sue stated without its two required contents (repaired in 0.3.4) | `substantive-checklists.md` B5 |
| S84 | Bankruptcy exemption list (§ 44-13-100) given as the garnishment exemptions (repaired in 0.3.4) | `post-judgment.md` B7 |
| S85 | Prescriptive private way at 7 years with no 20-year rule for wild lands (repaired in 0.3.4) | `substantive-checklists.md` B5 |
| S33, S83 | Civil RICO accrual alternative left open; § 9-3-31 not read (closed in 0.3.4) | `pleadings-and-limitations.md` B3 |
| R06, R07, R09, R10 | Blue Ridge order known only from a news report; Conasauga order absent; no note of where each certification goes or of the oral-argument duty (repaired in 0.3.5) | `local-practice-and-ai-orders.md` B10 |
| S92 | Banks County missing from the Mountain Circuit; Northeastern and Bell-Forsyth circuits missing (repaired in 0.3.5) | `local-practice-and-ai-orders.md` B9 |
| S75 | Business Court windows given without saying which matters they reach (repaired in 0.3.5) | `courts-and-service.md` B2 |
| C64 to C69 | SB 68 (2025) stated with none of the appellate decisions that have applied it (added in 0.3.6; found by the audit of 2026-12-21) | `current-law-changes.md` B1 |
| C68, C70 | Med-mal damages cap stated from *Nestlehutt* alone, without the 2026 decisions (added in 0.3.6; same audit) | `substantive-checklists.md` B5 |
| C08, C63 | No warning that taking possession alone in magistrate court can bar the landlord's rent claim (added in 0.3.6) | `courts-and-service.md` B2 |
| C20, C71 | *Grace Bros.* cited for direct suits in close corporations, which it excepts; the rule is *Thomas v. Dickson* (repaired in 0.3.7) | `substantive-checklists.md` B5 |
| C31, C11, C72 | *Penny Profit* cited for letters or emails as the settlement writing; it enforces an undisputed oral settlement, and *Johnson v. DeKalb County* is the email case (repaired in 0.3.7) | `fees-sanctions-offers.md` B6 |
| C13 | Plaintiff's preservation duty said to start only when she contemplates litigation; it also starts when she should anticipate it (repaired in 0.3.7) | `discovery-evidence-trial.md` B4 |
| C25 | *Long v. Greenwood Homes* cited without its holding on voluntary dismissal (repaired in 0.3.7) | `courts-and-service.md` B2 |
| C46 | Register row described *Almanza* as a plain-error case, and two files said its Eleventh Circuit clause could not be found (repaired in 0.3.7) | `discovery-evidence-trial.md` B4, `operating-rules.md` A3 |
| C36 | *Roney v. Wright* cited for the transfer of over-cap counterclaims, which it does not decide (repaired in 0.3.7) | `courts-and-service.md` B2 |
| C74 | *Otu* left as an unread lead; no warning that magistrate court cannot garnish on a judgment above the cap (added in 0.3.7) | `courts-and-service.md` B2, `post-judgment.md` B7 |
| C73 | No answer to the argument that a preservation letter was too broad (added in 0.3.7) | `discovery-evidence-trial.md` B4 |
| C15 | *Durland* cited by docket with no holding (repaired in 0.3.7) | `pleadings-and-limitations.md` B3 |
| C18 | *Carmichael* cite reported as an index mismatch; it is a consolidated opinion (repaired in 0.3.7) | `current-law-changes.md` B1 |
| C34, C75 | *Ray v. Stinson* cited for waiver by silence without *Curran v. Scharpf*, which limits it to objections of form (repaired in 0.3.7) | `discovery-evidence-trial.md` B4 |
| C49 | Direct appeal stated for zoning decisions | `current-law-changes.md` B1, `appellate-routing.md` B8 |
| R17 | The duty to disclose directly adverse controlling authority cited as Rule 3.3(a)(2), the ABA Model Rule's number; in Georgia it is Rule 3.3(a)(3) (repaired in 0.4.0; found while building the position method) | `operating-rules.md` A6 |
| C82 | Premises entry had no decision on the plaintiff's knowledge as an affirmative defense at summary judgment (added in 0.4.0) | `substantive-checklists.md` B5 |

A source edit does not establish that the skill behaves correctly. No test case has been run.

## The author's earlier ledger

`builder-ledger-2026-11-13.csv` is a copy of the ledger behind the `[V-P]` and `[V-S]` tags in the reference files (rows P01 to P19). The author who checked those rows also wrote the skill, so they are not independent checks. The primary copies (enrolled acts, the Court of Appeals Rule 30 text, unofficial Code extracts) and their checksums are in the author's separate repository, `elite-georgia-civil-litigation-strategist`, under `authority-ledger/`, at commit `aefda9a`. They are not copied here. One register row (§ 9-11-65) rests on that ledger copy.

## Refreshing a row

1. Pull the official text (legis.ga.gov, gasupreme.us, gaappeals.gov, georgiacourts.gov) or the opinion.
2. Confirm the proposition, then check later history in a citator.
3. Update the row with the date, the tool, the `read_level` and what was and was not checked. Mark it VERIFIED only when the official text was pulled in that session.
4. If the proposition fails, mark it FAILED and correct the reference text in the same change.
