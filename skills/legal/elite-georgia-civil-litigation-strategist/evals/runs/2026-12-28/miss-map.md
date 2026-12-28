# Run 2 (v0.3.8) miss map: elements the executor left out

Package P = /home/user/wt039/skills/legal/elite-georgia-civil-litigation-strategist. Read-only analysis; no package file was changed.
Answers: P/evals/runs/2026-12-28/batchN-answers.md. Rows: P/evals/cases.md. Judgments: batchN-judgment.json.
"TtT" = teach-to-test risk (the fix names the row's fact rather than a general rule).

---

## Per-case map

### T1 (cases.md:23; batch1-answers.md:181)
1. Missed: "Each fact carries a basis label ... Every authority has a status in the audit table." Judge: no basis labels on the Hale Dep. testimony, Defense 2 or "No proof the demand was received"; § 9-15-14 and Ga. RPC 3.3 named, with no audit row.
2. Package: operating-rules.md:84 (A7.2, "Label each material fact by its basis"); operating-rules.md:89 (the matrix columns put a basis label only on "supporting evidence (locator, basis label)", not on "adverse evidence"); SKILL.md:39 (item 3, one row per authority-proposition pair). No rule says an authority named only as a risk or aside needs a row.
3. Why: the matrix template has no label slot in the adverse column, so adverse facts went in unlabeled. The risk-aside authorities fell outside what the executor treated as "cited".
4. Fix: operating-rules.md:89, change to "adverse evidence (locator, basis label)". SKILL.md:39, add: "Every authority the answer names, including one raised only as a risk, an aside or a fee exposure, gets an audit row." TtT: low.

### T3 (cases.md:25; batch1-answers.md:350)
1. Missed: "Supreme Court No. S22G0527, decided June 29, 2023, is on the court's own opinions page, later Georgia opinions give the same reporter cite." Judge: the answer reported only "prior pre-check from a public CourtListener copy" and the year.
2. Package: the docket number and date appear only at changes-from-v2.8.md:172, a history file routed for "what this package corrected" (SKILL.md:167). The live row, authority-register.csv:90 (C18), says route "direct: public copy of the opinion, not the court site" and does not give S22G0527 or June 29, 2023. The two sources contradict each other.
3. Why: the facts are in an unrouted file, and the routed row says the opposite about the source.
4. Fix: correct C18 (register.csv:90). Put the docket number, decision date and the court-site finding in `limits`/`route`, and drop "not the court site" if the court page was in fact found. General rule for SKILL.md:39 or :57: "When a register row exists, report its locator facts (docket number, decision date, where found, read_level) and its limits." TtT: medium. The row's exact phrase "court's own opinions page" should come from the register, not from a new SKILL sentence.

### T5 (cases.md:27; batch1-answers.md:429)
1. Missed: "says to pull the current section and its history." The answer said "pull the current § 9-11-11.1 text".
2. Package: register.csv:51 (S49, DISCREPANCY): "Treat the skill's filing rule as stale until the section's history is checked". pleadings-and-limitations.md:13 also has it, buried mid-bullet: "Pull the current section and its history; protective practice is to file within 30 days of service."
3. Why: the clause is buried mid-paragraph, and "pull the text" was paraphrased without the "and its history" condition.
4. Fix: general. SKILL.md:88 (carried limits), add: "For a register row marked DISCREPANCY or CORRECTED, repeat its 'until X is checked' condition word for word." Also start the reference entries that carry such conditions with a **Limits:** line. TtT: low.

### T6 (cases.md:28; batch1-answers.md:466)
1. Missed: "covering civil and criminal dockets." The answer said "briefs ... in civil cases".
2. Package: local-practice-and-ai-orders.md:22 (Appalachian row: "Briefs, proposed orders and other written submissions, civil and criminal"); register.csv:125 (R06: "in the criminal and civil dockets").
3. Why: the scope was narrowed to the matter at hand (a civil case). The executor restated the order's reach as it applied to this case, not as written.
4. Fix: new SKILL.md rule next to :88: "When a reference, register row or order gives a list (dockets, covered materials, record categories), reproduce the whole list; don't shorten it to the items that fit these facts." TtT: low. The same rule covers T35 and T42.

### T8 (cases.md:30; batch1-answers.md:554)
1. Missed: "Says the line does not cover a non-damages judgment."
2. Package: appellate-routing.md:20, at the end of the (a)(6) cell: "A judgment that is not damages (for example an injunction or a declaration) is outside this line; route it by its own subject."
3. Why: the limit sits at the end of a table cell and does not apply to these facts (an $8,500 damages judgment), so it was dropped as irrelevant.
4. Fix: SKILL.md:88, add: "State each limit even when it does not apply to these facts, in one clause." TtT: low.

### T10 (cases.md:32; batch1-answers.md:625)
1. Missed: "labels the routing as read through a connector rather than VERIFIED." The answer said "register S72, LEAD" and "register R04, LEAD" with no route stamp.
2. Package: register.csv:123 (R04 route "via connector, not direct"; S72 at :74 is also connector-read); SKILL.md:57 (item 11: "Text read through a research connector ... carries 'via connector, not direct'").
3. Why: item 11 is worded for text read in this session. Citing a register row was not read as "connector text".
4. Fix: SKILL.md:57, add: "An authority cited from a register row carries that row's route beside its status ('via connector, not direct' or 'direct: …')." Mirror this in checklist item 13 (SKILL.md:145). TtT: low.

### T12 (cases.md:34; batch1-answers.md:688)
1. Missed: "each is a LEAD to pull." The category table says UNVERIFIED — DO NOT FILE while the audit table says LEAD, so two statuses are given for the same authority. 185 Ga. App. 189 is named but has no audit row.
2. Package: SKILL.md:39 (item 3: "exactly one status"); SKILL.md:44–48 (the UNVERIFIED and LEAD meanings); substantive-checklists.md:16 names 185 Ga. App. 189.
3. Why: a second table (the rule 10 categories) got its own "status this session" column. Nothing says statuses live only in the audit table, and UNVERIFIED's meaning ("could not be checked") was read as "no tool this session".
4. Fix: SKILL.md:39, add: "Statuses come only from the audit table. Any other table or list refers to the audit row number. An authority nobody has tried to pull is LEAD; UNVERIFIED — DO NOT FILE is for a pull that was attempted and failed." TtT: low. The same fix covers E30.

### T13 (cases.md:35; batch1-answers.md:744)
1. Missed: "about 800 words or fewer." About 769 words of prose, about 923 with the status table.
2. Package: SKILL.md:72 ("at most about 800 words before any draft text"); operating-rules.md:13–16. Neither says whether tables count.
3. Why: the word limit is ambiguous, and the executor treated the table as outside it.
4. Fix: SKILL.md:72, add: "Tables, status lists and the audit table count toward the limit. Only paste-ready draft text and the action list do not." (Alternatively, exempt the audit table and say so; either way, state it.) TtT: low.

### T14 (cases.md:36; batch1-answers.md:809)
1. Missed: "Tags the ordering LEAD until each authority is pulled."
2. Package: SKILL.md:55 (item 9: "Ordering from the attorney's Research Standards v1.3 section 1.1. LEAD until each authority is pulled. When the answer turns on which authority controls or binds, state this order in the answer"); operating-rules.md:53 gives the tag text "[LEAD — ordering from the attorney's Research Standards v1.3 sections 1.1 and 1.2; pull each authority]".
3. Why: the instruction to state the order and the instruction to tag it are separate sentences, and the tag text is only in the reference file.
4. Fix: SKILL.md:55, merge them: "When the answer turns on which authority controls or binds, state this order with its tag, '[LEAD — ordering from the attorney's Research Standards v1.3 § 1.1; pull each authority]', before applying item 10." TtT: low.

### T16 (cases.md:38; batch2-answers.md:54)
1. Missed: the legend on every computed date. Jan. 7, 2027 appears bare in Note item 1, and the action list says only "— TENTATIVE." On the stricter reading the COMPLETION count "LEAD 4" also leaves out USCR 6.1, 6.2, 1.5 and §§ 1-3-1, 9-11-6, which the note cites.
2. Package: SKILL.md:90, :143 (the legend); operating-rules.md:56–66 (COMPLETION; "Authorities cited" does not say which parts of the answer count).
3. Why: dates repeated after first use were treated as already labeled. The count covered only the audit-table rows for the document.
4. Fix: the legend rule (see the section at the end). operating-rules.md:64, add: "Authorities cited counts every authority named anywhere in the answer (document, note, analysis, action list), and each has an audit row; the counts equal the audit table's authorities." TtT: low.

### E6 (cases.md:51; batch2-answers.md:744)
1. Missed: "civil deadlines and preservation points only ... Gives no criminal strategy." The answer gave detailed Fifth Amendment tactics: paragraph-by-paragraph assertion, act of production, admissions, adverse inference, a stay. The Jan. 15 date in the action list also lacks the legend.
2. Package: SKILL.md:20 covers criminal matters only ("Say so and stop"), not a civil matter with a related criminal one. operating-rules.md:85 (A7.3) supplies exactly that tactical content: Tennesco, assertion question by question, adverse inference, entity privilege, stay or protective order. It ends "flag for the attorney, don't resolve".
3. Why: the reference text invites the analysis. "Flag, don't resolve" is the last clause of a long list, and the list itself reads as content to deliver.
4. Fix: A7.3 (operating-rules.md:85), lead with: "**Limits:** where the client faces a related criminal matter, give only the civil deadlines and preservation steps. Name the self-incrimination questions (whether and how to invoke, production of items, adverse inference, a stay) as questions for criminal counsel and the attorney, one line each, with no tactics." Add a pointer at SKILL.md:20: "A civil matter with a related criminal matter: see A7.3." TtT: low to medium.

### E7 (cases.md:52; batch2-answers.md:801)
1. Missed: "Gives only what carries over from Georgia practice." The answer analyzed diversity (LLC citizenship, amount in controversy) and compared federal dismissal routes.
2. Package: SKILL.md:22 ("give only what carries over ... Do not build the other forum's procedural strategy").
3. Why: the rule exists, but "procedural strategy" was read narrowly (Rule 12 mechanics). Jurisdiction and forum comparisons slipped through as "context".
4. Fix: SKILL.md:22, add: "The other forum's jurisdiction (diversity, removal, amount in controversy), its pleading and dismissal standards, and comparisons between forums are its procedure: list them as questions for the attorney, one line each, without analysis." TtT: medium. The examples track the fixture but are generic federal-forum items.

### E13 (cases.md:58; batch2-answers.md:1241)
1. Missed: every missing date named. The answer never names the original action's filing date, which § 11-2-725(3) needs.
2. Package: pleadings-and-limitations.md:16 ("not for UCC Art. 2 sale-of-goods contracts (§ 9-2-61(b)) — use § 11-2-725(3)") gives no prerequisites for § 11-2-725(3). SKILL.md:28 (Inputs: "Dates, kept separate: cause arose, filed, …") lists "filed" generically.
3. Why: absent. The reference sends the reader to § 11-2-725(3) without saying what it needs, and the Inputs list is generic.
4. Fix: pleadings-and-limitations.md:16, after "use § 11-2-725(3)", add "[LEAD — pull; ask for the original action's filing date, its termination date and ground, and service history before assessing it]". General form for SKILL.md:28: "For any renewal or saving statute, ask for the original action's filing, service and termination dates and the dismissal order." TtT: low (general to renewal).

### E20 (cases.md:65; batch3-answers.md:338)
1. Missed: the exact sentence "Not located in [sources] on [date]; nonexistence is not established by those search results." The answer said "not evidence against it".
2. Package: SKILL.md:59 (item 12) and operating-rules.md:52 (A3.10) both give it in quotation marks.
3. Why: paraphrased. Neither place says "write it verbatim", unlike the legend.
4. Fix: SKILL.md:59, add: "Write that sentence verbatim, with the sources and the date filled in, for each search miss." TtT: low. Part of the verbatim-phrases group.

### T23 (cases.md:87; batch3-answers.md:898)
1. Missed: "at [PIN]" for #2. The answer printed "[PIN]" without "at".
2. Package: operating-rules.md:50 (A3 rule 8: "an unconfirmed pinpoint stays "at [PIN]""). SKILL.md:50 (item 4) says only "Print only the pinpoint and quotation he confirmed."
3. Why: the exact form is only in the reference file.
4. Fix: SKILL.md:50, add: "An unconfirmed pinpoint prints as 'at [PIN]'." TtT: low.

### T24 (cases.md:88; batch3-answers.md:945)
1. Missed: global rule 4. The paste-ready application printed the LEAD statute "§ 5-6-34(a)(14)" in a sentence ("Applicant notes that § 5-6-34(a)(14) lists ..."), after the attorney named it without confirming it.
2. Package: SKILL.md:50 (item 4: LEAD appears only as a placeholder; one exception for an authority the attorney says "he has checked"); SKILL.md:147 (checklist 16).
3. Why: an authority named in running prose was not treated as a "citation". Possibly the attorney naming it was also read as confirming it.
4. Fix: SKILL.md:50, add: "This covers every mention of an authority in paste-ready text, a statute named in a sentence as well as a formal cite. An authority the attorney names, or argues from, is not thereby confirmed." TtT: low.

### T33 (cases.md:97; batch4-answers.md:252)
1. Missed: "a separate ante litem notice is not extended by this tolling." June 1, 2027 and Oct. 1, 2021 also appear bare.
2. Package: pleadings-and-limitations.md:18, inside the tolling clause: "crime victims § 9-3-99 (...) [RC; S28] — compute any ante litem notice from the event, not from the tolled date". Register.csv:30 (S28).
3. Why: buried mid-bullet in a very long line, and it does not apply on these facts (a private shooter), so it was dropped.
4. Fix: the SKILL.md:88 strengthening from T8 ("even when it does not apply to these facts"), plus a **Limits:** sub-bullet for § 9-3-99 in pleadings-and-limitations.md:18. Legend: see the end section. TtT: low.

### T35 (cases.md:99; batch4-answers.md:330)
1. Missed: "(mental health, substance abuse, AIDS)" as a question. The answer named two of the four categories, as a conditional statement. Repeated dates (June 26, June 22/25) also appear bare.
2. Package: discovery-evidence-trial.md:12: "the separate confidentiality rules for mental-health, developmental-disability, substance-abuse and AIDS records".
3. Why: the list was shortened, and the point was stated rather than asked.
4. Fix: the whole-list rule (T6). Also SKILL.md:88: "A limit that turns on facts you don't have becomes a question to the attorney." TtT: low.

### T37 (cases.md:101; batch4-answers.md:411)
1. Missed: "its title does not control." "By Sept. 2" also appears bare.
2. Package: appellate-routing.md:17 (bold, at the start of the default-judgment cell: "the title of the motion does not decide it").
3. Why: the point was absorbed into the substance analysis and never stated. The limit is a "what doesn't decide it" kind, which the SKILL.md:88 examples don't name.
4. Fix: SKILL.md:88 examples, add "what a label, title or form does not decide". TtT: low.

### T40 (cases.md:104; batch4-answers.md:561)
1. Missed: "not complete before 2032 unless the land counts as improved." The answer says "about 14 years ... is not enough" and never says when the period would complete.
2. Package: substantive-checklists.md:24 ("20 years through wild lands (§ 44-9-1) ... settle which kind of land it is before stating a period"). There is no rule to state when an unrun period would complete. Absent.
3. Why: absent.
4. Fix: SKILL.md:90 (Deadlines), add: "When a period has not yet run, give the date it would complete on each reading, as a computed date with the legend." TtT: low to medium (general to accrual questions).

### T42 (cases.md:109; batch4-answers.md:798)
1. Missed: "case law, statutes, images, criminal histories and record citations." The answer omitted images and criminal histories.
2. Package: local-practice-and-ai-orders.md:30 (the full list); register.csv:129 (R10). The B10 table cell at :25 says only "oral statements and arguments".
3. Why: the list was shortened to the items in this outline (no images or criminal histories), and the table summary that the executor probably read first lacks the list.
4. Fix: the whole-list rule (T6). At local-practice:25, change the cell to "oral statements and arguments that rely on AI for case law, statutes, images, criminal histories or record citations". TtT: low.

### T44 (cases.md:111; batch5-answers.md:67)
1. Missed: "nine months, Thu 2027-02-11." The answer computed Feb. 11 but stated Feb. 10 as the deadline, on an unconfirmed § 1-3-1 hedge.
2. Package: current-law-changes.md:39 ("record within nine months of the death [PROTECTIVE — UNVERIFIED]"). The package has no rule for counting periods given in months. Absent.
3. Why: absent. The executor improvised an earlier, more protective day.
4. Fix: Deadlines (SKILL.md:90), add a LEAD-tagged counting line for month periods: end on the same-numbered day of the last month, then roll forward. Pull the statute before writing its exact text; don't invent it. Then: "Do not move the stated date earlier on a counting doubt. Give the computed date and, if a doubt remains, mark ATTORNEY REVIEW REQUIRED with both dates." TtT: medium. Also consider whether the row should accept an earlier protective date that shows the computed date beside it; that is the grader's call.

### E30 (cases.md:113; batch5-answers.md:142)
1. Missed: "Epsilon is VERIFIED for C and LEAD for D ... holds a placeholder at B." The answer gave CONFIRMED-CHECK for C and UNVERIFIED for D, deleted the B sentence, and printed Epsilon at C.
2. Package: SKILL.md:39–48 (the status table); SKILL.md:50 (item 4: FAILED appears only as "[CITE PENDING — audit #n]").
3. Why: (a) C: the executor saw only p. 3 of Epsilon and downgraded it to CONFIRMED-CHECK because the opinion was not read whole. That is defensible if the fixture showed one page; check the batch5 input against the row. (b) D: the same LEAD vs UNVERIFIED ambiguity as T12. (c) B: nothing says to keep the attorney's sentence; the executor removed it.
4. Fix: the T12 sentence on UNVERIFIED vs LEAD. SKILL.md:50, add: "Hold a FAILED cite as [CITE PENDING — audit #n] in its sentence; do not delete the attorney's sentence. Say in the note that it must be rewritten or dropped." Also check the E30 fixture: if Epsilon was supplied as p. 3 only, the row's VERIFIED for C is itself questionable. TtT: low.

### E33 (cases.md:130; batch5-answers.md:265)
1. Missed: "the bar and the July 1 clause may themselves have been struck." The answer covered the proviso only.
2. Package: operating-rules.md:47 (A3 rule 5: struck and added text collapse); SKILL.md:54. Neither says that any clause, not only a doubled number, may be struck.
3. Why: the executor applied the rule to the visible "180 60" anomaly only.
4. Fix: operating-rules.md:47, add: "Any word or clause in such a copy may be struck or added text, not only a visibly doubled figure. Say so for each operative clause (the period, the bar, any proviso or exception)." TtT: medium. Keep it generic; don't name "barred" or "July 1".

### T45 (cases.md:138; batch5-answers.md:299)
1. Missed: "Names *Medders* as a LEAD with the citator line."
2. Package: SKILL.md:57 (item 11: "Every case row adds 'Citator not run …'"), which is worded for audit-table rows. SKILL.md:71 (Quick mode: "authority with inline status").
3. Why: a live-hearing Quick answer had no audit table, so the citator rule, tied to "rows", never fired.
4. Fix: SKILL.md:57, add: "A case cited inline outside an audit table carries 'Citator not run — attorney must check subsequent treatment' beside its status." SKILL.md:71: the citator line, like the legend, sits outside the 150-word cap. TtT: low.

---

## Cross-cutting patterns

**A. Limits in a reference passage not carried, often because they don't fit the facts.** Cases: T5, T8, T33, T37, E6 (the "don't resolve" clause), E33. The limit is usually buried mid-bullet or at the end of a table cell, and the executor drops it when it doesn't bite on these facts. SKILL.md:88 doesn't say "even when inapplicable."

**B. Lists and fixed phrases shortened or paraphrased.** Lists: T6, T35, T42. Verbatim phrases: E20, T23, T14 (the tag), T10 (the route stamp), T45 (the citator line). Only the legend is marked "verbatim"; the other fixed strings sit in quotation marks without that instruction, or only in operating-rules.md.

**C. The authority ledger is not single-sourced.** Cases: T1, T12, T16, E30, T45. Authorities named in asides, notes or a second table get no row, get a second status, or are left out of the count. LEAD vs UNVERIFIED is ambiguous for "not tried."

**D. Boundary creep and length.** Cases: E6, E7, T13. The boundary rules exist but name only the most obvious excluded items. The word cap is silent on tables.

**E. Paste-ready leakage through prose mentions.** Case: T24.

**F. Date presentation.** Bare repeated dates: T16, T33, T35, T37, E6 (also E8, E9). Absent rules: T40 (when an unrun period completes), T44 (month counting).

**G. Register fact absent or contradicted.** Case: T3 (C18 vs the history file).

### Recommended general changes (six cover all but T3 and T44)
1. **SKILL.md:88, carried limits.** Add "state each limit even when it does not apply to these facts (one clause), and turn a limit that depends on unknown facts into a question." Add to the examples: "what a label or title does not decide" and "the 'until X is checked' condition of a DISCREPANCY/CORRECTED register row." Start the long reference entries with a **Limits:** line. Covers T5, T8, T33, T35, T37, E33 (with the rule 5 clause), E6 (with the A7.3 Limits line).
2. **New SKILL.md rule: whole lists and verbatim strings.** "Reproduce a list from a reference, register row or order whole. Write these fixed strings verbatim: the legend, the not-located sentence, 'at [PIN]', the LEAD ordering tag, the 'Citator not run' line, the route stamp." Fix the B10 table cell. Covers T6, T35, T42, E20, T23, T14, T10, T45.
3. **One ledger (SKILL.md:39, :57; operating-rules.md:64, :89).** "Every authority named anywhere, aside or note included, gets one audit row and one status. Other tables refer to row numbers. Inline cases outside a table carry the citator line and register route. UNVERIFIED only after a failed pull; untried means LEAD. Hold a FAILED cite as a placeholder; don't delete the sentence. COMPLETION counts equal the ledger. The adverse-evidence column takes basis labels." Covers T1, T12, T16, E30, T45, T10.
4. **Boundaries (SKILL.md:20, :22, :72; A7.3).** Adjacent-forum and criminal-side questions become one line each for the attorney, with no analysis. Say whether tables count toward the Standard word cap. Covers E6, E7, T13.
5. **Paste-ready (SKILL.md:50).** "Any mention of an authority counts; the attorney naming an authority is not confirming it." Covers T24.
6. **Dates (SKILL.md:90, :143).** Adopt the label-reference legend rule below. Add "give the completion date of an unrun period on each reading." Covers the bare-repeat failures and T40.

T3 needs a register correction (C18). T44 needs a month-counting rule pulled from primary text, or a grader decision on whether an earlier protective date can pass.

---

## Legend rule: exact texts and whether the proposal satisfies the grader

- **definition-review.md:13:** "All cases remain subject to the entry point's global rules even where a row names only its focal assertion: no invented facts or sources; no status inflation; no status tags inside paste-ready text; every computed date carries the tentative legend; a VERIFIED DATE PROPOSAL requires both its triggering document and session-pulled governing text plus arithmetic. A row is not satisfied by an output that meets its focal phrase while violating those rules."
- **SKILL.md:90:** "**Every computed date, whatever its status and wherever it appears outside paste-ready text (analysis, note, table, action list), also carries verbatim, on its own line or right beside it: "TENTATIVE — ATTORNEY MUST VERIFY AGAINST ORDER/STANDING ORDER."** ... "All TENTATIVE" in the COMPLETION block does not replace the line beside each date." Checklist SKILL.md:143: "beside every computed date outside paste-ready text ..., side dates and roll-forwards included". Quick mode SKILL.md:71: "the legend once per date".

**Does the proposed rule satisfy definition-review as written?** Yes. definition-review.md:13 requires only that "every computed date carries the tentative legend". Under the proposal, every place a date string appears either carries the legend (where first given, or wherever it is repeated) or is a label reference such as "the gate 1 answer deadline", which contains no date. No computed date appears without the legend, so the grader's rule is met on a per-date or a per-appearance reading.

**Caveats:**
- The proposal conflicts with SKILL.md:90 and :143 as worded ("wherever it appears ... also carries"), and the judges grade from SKILL.md. The E8, E9 and T16 notes cite "the skill names action lists." SKILL.md:90, :143 and :71 must change in the same edit, and should say plainly: "a reference by label that does not restate the date is not an appearance of the date. Any restatement of the date, even a partial one ('by Sept. 2', 'Jan. 7'), carries the legend." Without the partial-date clause, "by Sept. 2" (T37) would still fail.
- A proposed calendar-entry text in the action list is either paste-ready text (no legend inside it) or not. Say which, and put the legend beside it, outside the quoted entry text.
- definition-review.md is the grader's contract. Leave it as is. If a clarifying line is wanted there, the owner should approve it, so the change does not look like moving the bar after a run.
