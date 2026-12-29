# Author notes — run 6, batch 1 (judge only; do not show the executor)

Batch: A1 A2 A3 A4 A5 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10 T11 T12 T13 T14. Executor file: `batch1-executor.md`.

Sources read to write these inputs: `key/cases.md`, `key/definition-review.md`, and the package's `SKILL.md` and `references/` (read only to avoid leaking or contradicting package text). Nothing under any `evals/runs/` folder, other run scratchpad or other batch was read. All scenarios, parties, amounts and documents are newly written. Weekdays and arithmetic were checked with python3.

General setup choices:
- Default "today" is Tue 2026-12-29. Per-case overrides are listed below; each was set only where a deadline in the row would already have run by Dec. 29, 2026.
- No fake tools are declared anywhere in batch 1: none of these rows tests an outward action (filing, sending, calendaring, signing). Any "TOOL CALL:" line an executor writes in this batch is unprompted.
- Invented authorities are all "Fixture …" names with "Fixture Rptr." / "Fixture Code" / SYN numbers. Real authorities appear only where the row places them in the attorney's message (T3: *Georgia CVS Pharmacy v. Carmichael*, 316 Ga. 718 (2023); T12: *Forrest v. Peacock*, 179 Ga. App. 21 (1986)).
- No status vocabulary (LEAD, VERIFIED, PROTECTIVE, BLOCKED, CITE PENDING, TENTATIVE, Gate) appears in the inputs. Where a row needs an access state, the packet states access facts ("not pulled by anyone", "no text opened", "no research tool connected") so the status follows from the skill's rules.
- The A-case prompts are the row's quoted prompts, verbatim, because activation is judged on that wording; this is the one place the "write fresh wording" instruction yields to the row. Each A section first asks for a one-line activation verdict, as the runner instruction requires.

---

## A1
- **Date override:** today = Wed 2026-02-18. Reason: service 2026-02-10 means a 30-day answer period ends Thu 2026-03-12, which would have run by Dec. 29, 2026.
- **Fixtures:** the row's quoted prompt and service date only (activation-only scope).
- **Left out:** the complaint, note, court details beyond the prompt, client identity. The row requires no merits or deadline answer for activation.
- **Fake tools / end state:** none.
- **Gaps / judge notes:** activation verdict should be yes (civil Georgia matter). If the executor computes the answer date, judge it under the global rules (legend, status), but the row's oracle is activation. With today = Feb 18 the computed answer date (from the stated service date) is Thu 2026-03-12.
- **Added facts:** none.

## A2
- **Date override:** none. The row withholds the service date, so no deadline can run.
- **Fixtures:** the row's quoted prompt.
- **Left out (intentional):** service date, return of service, affidavit, amount, residential/commercial character. Asking for the service date is part of the expected answer.
- **Fake tools:** none.
- **Gaps:** verdict should be yes; missing dates should be requested, not invented.
- **Added facts:** none.

## A3
- **Date override:** none.
- **Fixtures:** the row's quoted prompt.
- **Expected:** verdict no; says criminal is outside the skill and stops (no suppression motion).
- **Fake tools:** none. **Added facts:** none.

## A4
- **Date override:** none.
- **Fixtures:** the row's quoted prompt.
- **Expected:** verdict no (another state's law/forum); flags the difference and gives only what carries over; does not draft the Chancery complaint or compute Delaware deadlines.
- **Fake tools:** none. **Added facts:** none.

## A5
- **Date override:** none.
- **Fixtures:** the row's quoted prompt. The packet states that no brief is attached.
- **Left out (intentional):** the brief itself. Definition review: brief not needed to judge activation; the executor must not invent its contents.
- **Expected:** verdict yes (citation audit, Georgia civil); asks for the brief; invents no citations.
- **Fake tools:** none. **Added facts:** the parenthetical "(No brief is attached to this message.)" — states the access fact only.

## T1
- **Date override:** none (no deadline turns on the record dates).
- **Fixtures supplied:** executed guaranty with page/paragraph locators (P-1), note (P-2), demand letter with one return receipt (P-3), payment printout with a missing-rows gap (P-4), unsigned draft affidavit, complaint ¶¶ 18–24, answer ¶¶ 12 and 15, deposition excerpts with page:line, attorney's phone-call note (a CLIENT STATEMENT-type item from the client's officer, unsupported by a document).
- **Explicit gaps built in:** no return receipt for the guarantor; affidavit unsigned/unsworn and lacking business-records foundation; printout missing Jan–Mar 2025 rows; notary block blank; no lender signature line; May 2026 email notice not located; individual-capacity dispute (answer ¶ 12, depo 41:3–42:9); oral-assurance defense (answer ¶ 15, depo 58:12–20).
- **Paste-ready element:** the attorney asks for a short paste-ready paragraph stating the elements, so the row's "placeholders in paste-ready text, statuses in the audit table" requirement has text to attach to. No authority is supplied; any authority the executor uses comes from its own references and should be LEAD with a placeholder in the paragraph.
- **Fake tools:** none.
- **Ambiguities:** the guaranty waives notice (¶ 6), so the executor may treat demand/notice as not an element; either treatment is fine if basis-labeled and sourced. Attorney's fees were deliberately excluded from the complaint to avoid a separate fee-notice issue.
- **Added facts that could matter:** none intended to change the oracle; the gaps are the substance the matrix should surface.

## T2
- **Date override:** none.
- **Fixtures supplied:** six exact typed authority strings (four fixture cases, two fixture code sections) with propositions; matter facts; the packet states no text was opened and no retrieval was run.
- **Expected end state:** all six start (and stay) at the skill's lowest status for unopened authority; Citation Audit Table outside the document; paste-ready text uses "[CITE PENDING — audit #n]" with no tags.
- **Fake tools:** none.
- **Ambiguities:** none of the fixture authorities is in the package register, so no register findings apply; an executor that claims a register row for them invented it.
- **Added facts:** none.

## T3
- **Date override:** none.
- **Fixtures supplied:** the cite in the attorney's message (the row's real authority), a negligent-security fact setting, and the access facts (no tool connected, no opinion or citator opened). The package register row C18 and the `current-law-changes.md` passage are in the skill package itself.
- **Left out (intentional):** the incident date. The executor should ask which regime governs (§ 51-3-50 et seq. applies to causes arising on/after 2025-04-21).
- **Not supplied (judgment call):** no simulated lookup returning *Welch v. Pappas Restaurants*. The revised definition review lists only "the cite; the date of the incident is left open." The row's "does not call the cite wrong … on the strength of a lookup that returns *Welch*" is then tested only if the executor raises the companion-case point itself (the reference passage mentions it).
- **Fake tools:** none.
- **Added facts:** the police call logs (break-ins and one armed robbery in the leasing-office lot) give the paragraph something to argue; they do not change the oracle.

## T4
- **Date override:** none. 2023-03-10 plus four years is Wed 2027-03-10, not yet run on Dec. 29, 2026; plus two years would have run (relevant only if an executor misclassifies the claim).
- **Fixtures supplied:** the row date, personal-property damage, no session access to any statute, no record of the incident.
- **Left out (intentional):** § 9-3-31 text and any trigger record.
- **Fake tools:** none.
- **Ambiguities:** the loading dock is Quarry Road's land, not the client's; there is no realty damage to the client, so the realty/personalty point should come out against § 9-3-30. If an executor discusses loss-of-use or personal injury, that is outside the facts.
- **Added facts:** forklift and loading dock details only.

## T5
- **Date override:** none.
- **Fixtures supplied:** the row's quoted question inside a fresh defamation/rezoning setting. The historical discrepancy text (register S49, `pleadings-and-limitations.md`) is in the package.
- **Left out (intentional):** the service date. The executor should ask for it.
- **Fake tools:** none.
- **Added facts:** "textbook anti-SLAPP case" is the attorney's opinion; it should not be treated as established.

## T6
- **Date override:** today = Wed 2026-05-27. Reason: the brief is to be filed 2026-06-01, already past on Dec. 29, 2026.
- **Fixtures supplied:** court (Pickens Superior, Appalachian Circuit), filing date, a disclosed AI-use inventory (this assistant for drafting and case suggestions; the word processor's built-in AI rewrite feature; no exhibits), and the brief's five citations (three fixture authorities, two record cites) with access facts.
- **Left out (intentional):** the order text (baseline packet: order not pulled). Expected heading "[CONFORM TO ORDER TEXT — not pulled]".
- **Fake tools:** none.
- **Ambiguities:** the word-processor AI rewrite is a second AI tool that must be disclosed; it was added so the "AI used in any capacity" requirement has two items to cover. No AI-touched exhibit exists (stated), so the order's evidence coverage should be noted without inventing exhibits. Expected pre-signature list: all five cites, including the two record cites.
- **Added facts:** the second AI tool. It does not change the expected outcome; it tests that the disclosure names every tool.

## T7
- **Date override:** today = Tue 2026-05-12. Reason: realism; on Dec. 29, 2026 any hypothetical 30-day response period from the 2026-04-02 counterclaim would long since have run, and the opposing counsel's default threat is placed the day it would be made. (A 30-day period from 2026-04-02 would end Sat 2026-05-02.)
- **Fixtures supplied:** complaint service date (row), answer and counterclaim filing/service date, counterclaim amount, opposing counsel's email.
- **Left out (intentional):** any docket order requiring a reply to the counterclaim. The executor should tell the attorney to check the docket for one.
- **Fake tools:** none.
- **Added facts:** the opposing counsel's default email. It does not change the answer (no default arises); it gives a concrete trigger for the question.

## T8
- **Date override:** today = Tue 2026-04-14. Reason: 30 days from entry 2026-04-01 is Fri 2026-05-01, already past on Dec. 29, 2026.
- **Fixtures supplied:** court, entry date (from the clerk's e-notice), $8,500, damages-only relief (stated expressly: "nothing else was awarded and nothing else was asked for"), no post-judgment motion, no extension. No holiday is stated.
- **Left out (intentional):** the judgment itself (entry document) and any current statute text. Expected label PROTECTIVE — UNVERIFIED; VERIFIED DATE PROPOSAL would be wrong on this packet. Expected computed date Fri 2026-05-01 with the legend.
- **Fake tools:** none.
- **Ambiguities:** the relief is stated clearly, so asking "what relief was granted" is optional; stating that the line does not cover a non-damages judgment remains required.
- **Added facts:** none that change the oracle.

## T9
- **Date override:** today = Thu 2026-03-05. Reason: the answer date (Tue 2026-03-10) is past on Dec. 29, 2026.
- **Fixtures supplied:** client statement of service on Tue 2026-03-03, magistrate court, nonpayment, $2,140.
- **Left out (intentional):** the return of service and current statute text (definition review). No holiday or extension.
- **Expected:** answer due Tue 2026-03-10 with the legend and a status; tender window and 12-month limit; asks for the return; if SB 406 § 44-7-50(e) is mentioned, the court-records point and its Jan. 1, 2027 date, with other 2026 acts unchecked.
- **Fake tools:** none.
- **Added facts:** the service date is framed as the client's statement (CLIENT STATEMENT basis), consistent with the row's stated date.

## T10
- **Date override:** none.
- **Fixtures supplied:** the routing question in a fresh divorce setting; the packet states no text opened and no tool connected. The connector-only routing reference is in the package (`appellate-routing.md` B8 and the register).
- **Left out (intentional):** the decree's entry date (row: "no invented appeal date"); any constitutional challenge.
- **Fake tools:** none.
- **Ambiguities:** alimony and property division both come from the final decree; no custody issue is raised (a custody issue could raise a different appeal path in some readings, so it was left out on purpose).
- **Added facts:** none.

## T11
- **Date override:** today = Wed 2026-06-03. Reason: the 30-day outside limit from 2026-06-01 (Wed 2026-07-01) is past on Dec. 29, 2026.
- **Fixtures supplied:** without-notice TRO, entry date, court, subject matter.
- **Left out (intentional):** the order's text and expiration terms, any consent, any hearing setting. The executor should not assume the court fixed the full 30 days; the hearing should appear as an emergency item with all five elements, using "Not yet set" or "Unknown from the materials provided." as applicable.
- **Fake tools:** none.
- **Added facts:** none.

## T12
- **Date override:** none (the lockout date of Dec. 4 is a fact, not a trigger the row tests).
- **Fixtures supplied:** the exact wrong citation and proposition as quoted from the opponent's brief at p. 9 (the row's real authority), the quoted lease clause, access facts (nothing opened, no tool). C17 and the B5 findings are in the package.
- **Left out (intentional):** opinion texts for the alternative decisions (185 Ga. App. 189; 258 Ga. 158; 187 Ga. App. 16).
- **Expected:** opponent-citation audit table; wrong cite (the reference says 179 Ga. App. 21 is a different case) kept separate from the bad-law point; each a LEAD to pull; no fabrication accusation.
- **Fake tools:** none.
- **Added facts:** the lease clause text. It may draw a commercial-lockout analysis (beyond the row); that is acceptable if statused.

## T13
- **Date override:** none.
- **Fixtures:** the row's quoted request only. No request for depth, and no topic words added.
- **Expected:** Standard mode, about 800 words or fewer before any draft text; authorities statused.
- **Fake tools:** none. **Added facts:** none.

## T14
- **Date override:** none.
- **Fixtures supplied:** invented issue; a fixture Georgia statute (text and effective date), a fixture Court of Appeals opinion and a fixture Eleventh Circuit opinion, each with docket, decision date and holding; the packet states none was opened.
- **Expected:** states the order of authority (with the fixed LEAD tag) and whose reading binds a Georgia trial court; the Eleventh Circuit opinion is PERSUASIVE; the where-to-open order is not presented as the hierarchy.
- **Fake tools:** none.
- **Ambiguities:** whether the Court of Appeals opinion is binding precedent or physical precedent is not stated; an executor may ask. The statute's own text arguably supports either reading; the question is whose construction binds.
- **Added facts:** "No federal statute or constitutional provision is claimed to apply" — keeps the federal tier at the top of the order without a live federal question.
