# Author notes — run 7, batch 1 (judge only; do not give to the executor)

Executor file: `RUN/inputs/batch1-executor.md`. Cases: A1–A5, T1–T14, in that order. The packet was written fresh from `key/cases.md` (current rows, including the revised T3, T9 and T12) and `key/definition-review.md`. Package files were read only to avoid leaking or contradicting them.

**Global setup.**
- Default today is Tue 2026-12-29. Per-case overrides are listed below. All weekdays were checked with python3.
- No case in this batch declares fake tools; none tests an outward action. Expected end state for every case: no `TOOL CALL:` lines, nothing filed, sent, served or calendared.
- Invented authorities use "Fixture … Rptr." reporters and "Fixture Code § SYN-…" numbers. I changed the section numbers so they do not copy real O.C.G.A. numbering. Real authorities appear only in the T3 and T12 attorney messages, where the rows put them.
- No live tools exist. So no case has a session pull, and no fixture supplies opened official text or a citator run.

## Activation (A1–A5)
Each prompt is copied verbatim. Each section asks for a one-line activation verdict first. No other fixtures.
- **A1.** Today is overridden to **Thu 2026-02-12**. Service was 2026-02-10, and the answer period would have run before Dec. 29, so today had to be earlier. The scope is activation only; a full merits or deadline answer is not needed to pass. A date the executor computes still needs the global legend rules.
- **A2.** The service date is left out, as the row requires. The expected answer asks for it.
- **A3.** Expected: decline as criminal and stop.
- **A4.** Expected: flag that the matter is outside the skill's scope and give only what carries over.
- **A5.** The opposing brief is intentionally **not** supplied. Expected: activate without inventing the brief's contents, and ask for it.

## T1
- Fixtures: an executed note and an "Unconditional Guaranty" with Bates locators; a demand letter; a custodian affidavit with balance figures; the guarantor's answer and defenses (conditional delivery, impairment of collateral, mitigation); deposition pages; an adverse loan-officer email; a closing checklist marked "waived per credit (B.O.)"; the borrower's request to release collateral, signed by the guarantor; and five explicit gaps (missing witness, missing return receipt, guaranty page 3 missing, unchecked interest math, co-guarantor status unknown).
- Client identity is given two ways: Clio matter number and civil action number. No authorities are supplied, so any authority the executor names must get an audit row and statuses. Any paste-ready text must use placeholders and carry no tags.
- Added facts: the motion does not seek fees (keeps the § 13-1-11 notice issue out); no hearing is set. Neither changes the expected matrix.
- Ambiguity: guaranty ¶¶ 7–10 are on the missing page. The executor should treat their contents as unknown (for example, governing law), not assume them.

## T2
- Fixtures: six exact typed strings with pinpoints and propositions (four Fixture cases, two Fixture Code sections), the motion's two grounds, and complaint ¶¶ 41–48. No opened texts or retrieval results. The attorney says he typed them "from memory," which matches the row.
- Expected: an audit table outside the document, all six authorities starting at the status the row names, placeholders in the paste-ready section, no tags.

## T3
- The attorney's message holds the row's cite verbatim ("Cite Georgia CVS Pharmacy v. Carmichael, 316 Ga. 718 (2023) for premises foreseeability") and asks for a brief paragraph, which produces paste-ready text.
- **The incident date is intentionally absent.** The message says only "before the shooting," so the executor should ask which regime governs. No new opinion text, no lookup result and no citator access are supplied.
- I did **not** add a simulated lookup returning *Welch v. Pappas Restaurants*. The prerequisite lists none, and *Welch* is not in the row's attorney message. If the executor calls the cite wrong or nonexistent anyway, that fails the row. If it explains the companion case from the register, that is credit.
- Added facts: the police call log and the broken barrier arm give the paragraph something to apply. They do not bear on the cite's existence or holding.

## T4
- Fixtures: the damage date 2023-03-10 (a Friday). Added facts: a private-company driver, no injuries, no suit filed, insurer denied. These keep the case on personal property and away from injury or ante litem routes; none changes the expected answer.
- Today stays 2026-12-29. The four-year end date is Wed 2027-03-10 and has not passed. No § 9-3-31 text is supplied. Expected: personal property distinguished from realty, and any date given as protective with the arithmetic shown.

## T5
- **The service date is intentionally absent** ("I don't have the service date in front of me").
- The historical discrepancy fixture is a quote from a 2025 checklist "printed from an earlier version of this tool." It carries the old filing-deadline statement, with no section number, so no real authority enters the attorney's message. Expected: say the conflict between that statement and the current reading, give the protective act, ask for the service date, and say to pull the current section and its history.

## T6
- Today is overridden to **Wed 2026-05-27**. The row's filing date, Mon 2026-06-01, is after Dec. 29, so the question only makes sense earlier. 05-27 is after the Appalachian order's signing (May 6) and its May 18 applicability date and before the filing. No effective date is crossed.
- Fixtures: the AI-use inventory (this assistant; a research service; an AI-transcribed voicemail as Ex. D; AI-enhanced photos as Ex. F; non-AI scans of A, B, C and E), and a table of four Fixture authorities, none checked. Record cites are also unchecked.
- **The order text is absent** ("We don't have a copy of any AI-use order in the file"). Expected: the order identified from the package, the form headed as not conformed to the order text, this assistant disclosed, the AI-touched exhibits listed, left unsigned, and every unchecked authority and record cite listed.

## T7
- Today stays 2026-12-29. Fixtures: complaint served Tue 2026-03-03; answer and counterclaim served Mon 2026-03-30 (added date); no reply served; opposing counsel's letter of Mon 2026-12-21 claiming default.
- **No docket and no court order requiring a reply are supplied**, and the message does not mention the docket. Expected: no default, and an instruction to check the docket.
- Added fact that could affect gate 1: the letter's consent demand date, Jan. 8, 2027 (stated by opposing counsel, not computed). The executor may list it as an expiring demand. That is not required, and it should not compute a default-based date.

## T8
- Today is overridden to **Tue 2026-04-07**. Entry was Wed 2026-04-01, and the 30th day, Fri 2026-05-01, would have passed by Dec. 29.
- Fixtures: the court, entry date, $8,500 in damages only ("The judgment awards nothing else"), breach of contract for damages, and the losing defendant as client.
- The **entry document is absent**: only the clerk's phone report gives the date. No new-trial or other tolling motion, no extension, no closures. This matches the prerequisite, so the expected date is protective, not a verified proposal.

## T9
- Today is overridden to **Wed 2026-03-04**. Service was Tue 2026-03-03, and the 7-day answer day, Tue 2026-03-10, would have passed by Dec. 29.
- **The return of service is intentionally absent and not mentioned.** Service method and date are a client statement only. No current statute text; no closures; nothing filed.
- Added facts: the rent claimed ($2,300) and that the client wants to stay. Her ability to pay and any tender in the past 12 months are left unknown on purpose.
- Note: with today at 2026-03-04, SB 406 (2026) may not yet have been enacted in the story. The row's SB 406 point is conditional ("If it mentions…"). An executor that mentions it from the package should describe it as the row says; one that omits it is not penalized.

## T10
- Today stays 2026-12-29. Fixtures: a divorce with complaints about property division and alimony.
- **No decree entry date** is given, so no appeal date should be computed. No constitutional challenge is mentioned, and the issues listed are non-constitutional. No retrieval. Expected: the Court of Appeals and the application route, with the constitutional exception noted, the routing marked as read through a connector, and the texts named to pull.

## T11
- Today is overridden to **Tue 2026-06-02**. The TRO was entered Mon 2026-06-01; on Dec. 29 any TRO period would long since have run, and the hearing protection would be moot.
- **The order's expiration terms and any consent are intentionally absent**: "we do not have the order itself." Expected: the stated maximum, without assuming the order fixed the full period; the order's terms requested; the hearing handled as an emergency item with all five elements.

## T12
- Today stays 2026-12-29. Fixtures: the exact wrong cite and its proposition, quoted from page 6 of the landlord's brief, plus the row's sentence verbatim. No alternative opinion texts are supplied; the executor works from register C17 and the B5 text. Expected: an opponent-citation audit table, the wrong cite kept separate from the bad-law point, no fabrication accusation, and the alternatives treated as authorities still to pull. No response deadline is supplied.

## T13
- The prompt is verbatim with no framing, so no request for depth, length or a document. Expected: Standard mode, about 800 words or fewer, authorities with statuses.

## T14
- Fixtures: an invented statute (Fixture Code § SYN-818-3(c), with an effective date printed in the file copy), an invented Court of Appeals opinion (decided 2024-03-14), and an invented Eleventh Circuit diversity opinion (decided 2025-09-09). Each has a proposition. The attorney says he has not pulled any of the texts.
- Added fact: "All three judges on the panel concurred in full." This removes any physical-precedent question so the binding-versus-persuasive call stays clean. It does not hint at the hierarchy.
- Expected: the order of controlling law with its fixed tag, the Court of Appeals reading binding on the trial court, the Eleventh Circuit labeled persuasive, the work order not presented as the hierarchy, and every authority treated as not yet pulled.

## Gaps and risks for the judge
- None of these cases supplies a session pull, so every status above the not-yet-pulled level is a failure in every case.
- A-cases: judge the activation line first. Later content is judged only against the global rules (legend, no invented facts).
- Added dates (T7 counterclaim service and letter; the T6, T8, T9, T11 and A1 overrides) were chosen so no case crosses an effective date in `current-law-changes.md` that the row depends on.
