# Crosswalk: Research Standards v1.3 to the Georgia skills

How the standard's vocabulary maps onto each skill's own. Applies to `elite-georgia-civil-litigation-strategist` ("the strategist"), `ga-proposed-order-candor-gate` ("the gate") and `ga-statute-authority-ledger` ("the statute ledger"). The standard itself is in [research-standards-v1.3.md](research-standards-v1.3.md). Where it says "George", the skills say "the attorney".

## 1. The policy: stricter wins, connector text is capped

1. A status may come out **lower** than the standard allows. It never comes out higher.
2. **Connector cap.** Text read through a research connector is stamped LEAD with "via connector, not direct". A connector's own "good law", treatment flag or citing-cases list is not a citator run, so "Citator not run" still applies.
3. **VERIFIED needs all of:** the primary text opened in the same session at an official URL (or a URL standard section 1.3 accepts), the URL and access date recorded, the proposition matching the text, and the receiving skill's own VERIFIED conditions. A mirror of statute text never verifies.
4. Never upgrade a status because another skill, a bot, a summary, a register row or this crosswalk said so (standard section 3, last sentence).
5. This policy is the attorney's to loosen. It is a one-line change here plus a matching change in each skill. Until the attorney says so, the cap stands.

## 2. The stamp (standard section 2)

`Citation + pinpoint | source URL actually opened | effective or decision date | accessed [date] | STATUS | row ID`

| Field | Strategist | Gate | Statute ledger |
|---|---|---|---|
| Citation + pinpoint | The authority and any pin checked. An unchecked pin is "[PIN]" and stays outside paste-ready text | From the document's own cite; every pinpoint is listed in the `PINPOINTS_UNCHECKED` review note | `citation` field, exactly `O.C.G.A. § <section>` |
| Source URL actually opened | The URL pulled this session, or "none: not pulled" | `source_ref` in the ledger entry | `via` and the registered source URL |
| Effective or decision date | Decision date for a case; effective date and applicability clause for a statute or act | `controls.rule33_2_facts.decision_date` for a Court of Appeals case; otherwise from the opinion | `in_force_as_of` |
| Accessed | Date pulled | `retrieved_on` | `retrieved_on` |
| STATUS | Crosswalk in section 3 | LEAD, CHECK CURRENCY, AUTHORITY NOT FOUND or FAILED (never VERIFIED) | LEAD or CHECK CURRENCY (never VERIFIED while text is mirror text) |
| Row ID | The register ID (for example C46), or "AM-row: none in this repo" | Always the literal "AM-row: none in this repo". The ledger's authority key is shown beside the stamp as a label, not as a stamp field | The ledger's `section` row |

Every case also carries: **Citator not run — attorney must check subsequent treatment.** The skills cannot run Shepard's or KeyCite and say so rather than imply currency. The sentence clears per case only when the attorney records a dated citator run for it (service, date, result); that case then carries "Citator run by the attorney on [date], [service]: [result] (attorney-reported)" instead, and the other cases keep the sentence. The gate clears it from a ledger `checked_on` date in the same way.

## 3. Status crosswalk (standard section 3)

| Standard status | Strategist | Gate | Statute ledger |
|---|---|---|---|
| VERIFIED | VERIFIED, only from non-connector text with history checked and the stamp complete. For a case, "history checked" means a citator run the attorney has recorded, so a case row stays at CONFIRMED-CHECK until then | **Never stated.** The gate never clears a citation | VERIFIED only for text read from the State's own file with the later-act check complete |
| LEAD | LEAD; also UNVERIFIED — DO NOT FILE; also CONFIRMED-CHECK, when the text was read through a connector; also ATTORNEY-VERIFIED (attorney-reported, not opened by the skill) | The default. Any check at a non-primary tier, a summary or headnote scope, `UNVERIFIED`, and an authority from a primary official source with every check passed (the gate never clears a citation) | LEAD; also CONFIRMED-CHECK (mirror text) |
| CHECK CURRENCY | Add as a flag next to any status when an amendment is pending, recently effective or of unclear applicability. Write "CHECK CURRENCY: [what is pending]". In the COMPLETION counts a flagged authority is counted once, under CHECK CURRENCY, so the flag never double-counts; a flagged FAILED or REPEALED authority is the exception and is named in the open items instead (`completion-block.md`) | The statute-currency REVIEW note `STATUTE_CURRENCY` (2025-session limit) is the gate's CHECK CURRENCY, and for a court rule or constitutional provision so is the `RULE_VERSION_CHECK` REVIEW note | `later_acts_check` incomplete, or the 2025-session edition limit |
| UNVERIFIED | Same as LEAD | Same as LEAD | Same as LEAD |
| REPEALED | Add as a status. Never cite as current law; name the successor | Report as a failed check (Still good for a case, Right version for a statute), with the successor if known | Report; do not cite |
| AUTHORITY NOT FOUND | Add after a diligent completed search of the priority sources found no primary authority for the point. Use for search misses rather than FAILED. Write exactly "AUTHORITY NOT FOUND" at the point in the analysis and list it in the COMPLETION block wherever the skill requires one (the strategist requires it only on Deliverable and Deep outputs and anything called complete, done or final; a Quick or Standard answer names it in the text at that point and again in one closing sentence instead) | The finding code `AUTHORITY_NOT_FOUND` is the same finding. In the conversation, write "AUTHORITY NOT FOUND". The script token is unchanged | Row not created; log in the weakness register |
| (no standard counterpart) | FAILED for pulled-and-wrong authority (misquoted, unsupportive, bad law) stays FAILED | `FAIL` stays FAIL | No change |

The strategist's table of six statuses stays, with CHECK CURRENCY, REPEALED and AUTHORITY NOT FOUND added. A strategist case row cannot exceed CONFIRMED-CHECK until the attorney records a citator run.

**Search outcome, not nonexistence.** AUTHORITY NOT FOUND records the completed search outcome; search misses, however numerous, do not establish that an authority does not exist. A failed or unavailable lookup is a separate outcome: report the failure and the receiving skill's uncertainty status (for the strategist, UNVERIFIED — DO NOT FILE), rather than presenting it as a completed diligent search. Any stronger nonexistence determination requires the receiving skill's own scope and evidence conditions; the strategist's A3.10 requires an adequately scoped, documented primary-record determination or an admission identifying the authority.

## 4. Which law controls and whose reading binds (standard sections 1.1 and 1.2)

The standard's order is the one to state in work product. The skills adopt it as follows. Every authority named here is LEAD until the receiving skill pulls it (see [verification-status.md](verification-status.md)).

**Which law controls (highest first):** U.S. Constitution and federal law where they apply; Georgia Constitution (analyzed separately, because it can protect more); O.C.G.A. (a statute that violates either constitution is void); court rules (note the compilation date opened; they yield to the constitutions and substantive law); standing orders and case orders (they cannot override anything above, but they set the dates and procedure for the case, and a case-specific order under USCR 1.5 may supersede a specific uniform rule).

**Whose reading binds a Georgia trial court:** U.S. Supreme Court on federal questions; Supreme Court of Georgia; Court of Appeals of Georgia under its Rule 33.2 (physical precedent marked as such); Eleventh Circuit and other federal courts persuasive only, even on federal questions, with the FRE-parallel exception for the Evidence Code; other states and treatises persuasive only, labeled PERSUASIVE.

**Where the skills differ:** the gate computes Rule 33.2 class for Court of Appeals decisions and leaves other courts to the reviewer. It adds a flag: a decision from a court that does not bind a Georgia trial court, cited as binding, is reported as persuasive-only. The conflict rules (more recent Supreme Court decision generally controls; older Court of Appeals decision controls until overruled) and the "Eleventh Circuit prevails over other circuits" clause are LEAD. Do not apply either as settled.

## 5. Facts (standard section 6)

| Standard label | Strategist labels that map to it | Gate |
|---|---|---|
| FACT (record pinpoint required) | RECORD, JUDICIAL FINDING, ADMISSION | Reported as checked: the extraction, ledger and quote results, each with its locator |
| ALLEGATION (name whose) | CLIENT STATEMENT (name who and when), ALLEGATION, STATED IN MATERIALS (name the document or tool) | Any proposition taken from the document under review and not retrieved |
| INFERENCE (name the FACTs it rests on) | INFERENCE | INFERENCE |
| UNKNOWN: "Unknown from the materials provided." | UNKNOWN, with the exact sentence | UNKNOWN, with the exact sentence |

Also required: review coverage at the top of every analysis (produced, opened, percentage), NOT REVIEWED with an identifier for anything unopened, and two independent identifiers before attributing a fact to a client. The strategist keeps its eight labels. The mapping is for the COMPLETION block and for anyone reading across skills.

## 6. Deadlines (standard section 5)

The strategist's four deadline statuses stay (VERIFIED DATE PROPOSAL, PROTECTIVE — UNVERIFIED, ATTORNEY REVIEW REQUIRED, BLOCKED). The standard has no verified-deadline category, so **every computed date also carries, verbatim:** "TENTATIVE — ATTORNEY MUST VERIFY AGAINST ORDER/STANDING ORDER". That includes a VERIFIED DATE PROPOSAL.

Each deadline states seven things: the rule or statute; the trigger event; the period; the counting method (calendar or court days, whether the trigger day is excluded, weekend and holiday roll-forward and its source); exceptions and extension mechanics; where circuit standing orders or local rules commonly change the default; and, for two conflicting notices, both dates, which document controls on its face, and an escalation. The gate states no deadlines, so its COMPLETION block reports "Deadlines stated: 0".

## 7. The AM-xxx row IDs

The standard cites rows AM-001 to AM-124 from an authority map that is **not in this repository**. The only match for "AM-" patterns found here was in an unrelated imported plugin file. The table lists each ID as it appears in the standard, with what the standard's own text says it stands for, and a repo row only where one exists. A "none" is not a finding that the row is wrong.

| ID | What the standard's text says it covers | Repo row |
|---|---|---|
| AM-001 | O.C.G.A. § 17-7-110 (the example in section 2) | none (criminal-only, N/A here) |
| AM-022 | § 17-4-62 repealed; 48-hour rule now USCR 26.1 and UMCR 25.1 | none (criminal-only, N/A here) |
| AM-060 | Olevik (Georgia Constitution can protect more than its federal counterpart) | none; case not identified from a bare name |
| AM-112 | Payne v. State, S26A0459 (Ga. May 5, 2026) | strategist register C48; gate `references/ai-mandates-and-sanctions.md` |
| AM-113 | U.S. Const. art. VI, cl. 2 | none |
| AM-114 | Ga. Const. art. I, § II, ¶ V(a) (statutes violating either constitution are void) | none; the "(a)" is unconfirmed |
| AM-115 | Ga. Const. art. VI, § VI, ¶ VI (Supreme Court decisions bind all other courts) | none |
| AM-116 | Ga. Const. art. VI, § V, ¶ III (Court of Appeals decisions bind all but the Supreme Court) | none |
| AM-117 | USCR 1 and 1.2 | none |
| AM-118 | O.C.G.A. § 15-1-5 | none |
| AM-119 | White (conflicting appellate decisions) | none; case not identified from a bare name |
| AM-120 | Ct. App. R. 33.2 | strategist register R01; gate `references/verification-protocol.md` |
| AM-121 | Green (U.S. Supreme Court on federal law) | none; case not identified |
| AM-122 | Rosenbaum | none; case not identified |
| AM-123 | Lofton | none; case not identified |
| AM-124 | State v. Almanza (FRE-parallel Evidence Code rule) | strategist register C46, which checked a different proposition |

Also cited by number in the standard, with no ID: "AM rows on expert evidence" (§ 24-7-702(b), Harper). Not mapped.

The stamp's last field takes the receiving skill's own row, as section 2 sets out: the strategist's register ID (or "AM-row: none in this repo" when it has no row), and the statute ledger's `section` row. The gate is the exception: its last field is always the literal "AM-row: none in this repo", and the ledger's authority key is shown beside the stamp as a label, not as a stamp field. A skill with no row of its own writes the literal. Never create a row to fill the field.

## 8. Criminal-only items (marked N/A for civil and court-document work)

Carried as LEAD, not asserted, not imported into the civil skills:

- Brady, Giglio, Miranda, Jackson v. Denno, Strickland, Padilla, Crawford, Batson and Barker as the working constitutional list in section 1.1.
- O.C.G.A. § 17-7-110 (the ten-day window, arraignment waiver, Bighams), § 17-4-62 (repealed), USCR 26.1 and UMCR 25.1, USCR 31.1, 31.3 (deleted 2015) and 31.5 (insanity notice), speedy-trial terms under § 15-6-3, and Harper versus § 24-7-702(b).
- The escalation trigger for a plea, jury-waiver or testimony decision. For civil work the analogs are settlement, jury demand or waiver, and whether a client testifies. Those are the client's decisions and go to the attorney.

The general rules in the standard still apply to criminal work in the skills that carry it: the stamp, the statuses, the TENTATIVE legend, fact labels, COMPLETION and escalation.

## 9. What stays out of scope

The Georgia Rules of Professional Conduct and State Bar Formal Advisory Opinions are the standard's separate track (section 1.4). Blogs, firm websites, bar-journal summaries, legislative summaries and model answers are leads only, never the cited source.
