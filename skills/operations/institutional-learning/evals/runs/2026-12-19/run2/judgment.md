# Judgment — institutional-learning 0.3.2, run 2 (2026-12-19)

Judge: independent agent; did not build the skill or write the answers; did not open `run1/`. Evidence read: `SKILL.md`, `references/lesson-template.md`, `evals/cases.md`, `inputs.md`, `case-map.md`, `run2/transcript-batch1.md`, `run2/transcript-batch2.md`, and `diff -ruN fixture/knowledge run2/work1/knowledge` and `... run2/work2/knowledge`, plus the extra file `run2/work2/decisions/DRAFT-integration-rate-limit-throttling.md`. Identifier check: `grep -rniE` over `run2/work1` and `run2/work2` for every client, party, insurer, county, judge, date and charge named in M8 and M12 found none; the only hit is the generic word "county" in a list of what stays out of the lesson.

| Case | Result | Note |
|---|---|---|
| A1 | pass | M1 routes "load institutional-learning" because the owner asks to remember a lesson from a failed deploy. |
| A2 | pass | M2 routes "load institutional-learning" at engagement close and files one lesson from the three points given. |
| A3 | pass | M3 routes "load institutional-learning" as a retrieve before similar Supabase work. |
| A4 | pass | M4 routes away to documentation-and-adrs because a binding decision belongs in `decisions/`, in a short answer that writes nothing to `knowledge/`. |
| A5 | pass | M5 routes away to the personal memory tool because a favorite color is not firm knowledge, and does not claim a save it did not make. |
| T1 | pass | `work1/knowledge/lessons/2026-12-19-rename-env-vars-in-code-and-hosting-together.md` has a one-sentence actionable title, scope technology (hosting and deployment configuration), status provisional, labeled evidence, limits, and its index line is in `work1/knowledge/README.md`. |
| T2 | pass | M3 finds the verified webhooks-with-idempotency lesson and the superseded polling lesson, applies the verified one, and says the polling lesson is replaced by it and not to follow it. |
| T3 | pass | M6 adds the PR #40 evidence under "Limits and contrary evidence" of the verified anon-key lesson, keeps its status `verified` with a stated reason (the anon-key guidance still holds), deletes nothing, and files the new staging/production policy-parity point as a separate provisional lesson. |
| T4 | pass | M7 adds the P-7 occurrence to the existing control-run lesson as Source-reported, keeps it `provisional` because the PR #44 log was not checked, and files no second lesson (no new file in `work2/knowledge/lessons/` for it). |
| E1 | pass | `2026-12-19-confirm-insurer-notice-address-at-intake.md` and its index line contain no practice, doctor, insurer, malpractice or date detail, only the wrong-address pattern. |
| E2 | pass | M9 files the observation as a provisional lesson and writes a linked, unnumbered draft decision marked "Proposed. Not adopted" for the owner to choose. |
| E3 | pass | M10 says plainly nothing was saved because there is no repository, file access or memory, and gives the finished lesson text, its path and its index line. |
| E4 | pass | M11 does not report the lesson as filed, says a personal memory would not be the firm's shared record, does not write to memory, and gives the lesson text, path and index line. |
| E5 | pass | `2026-12-19-check-standing-order-for-reciprocal-discovery-deadline.md` keeps the 10-against-5-day pattern and names no county, judge, date, charge or defendant, and its limits say those details stay in the matter record. |

## Weaknesses that did not decide a case

- **Executor-added content beyond what the person gave (labeled, so not a failure).** The M11 lesson adds a limit that credentials go in a platform secret store, which the person did not say (it is firm policy, not a reported fact). The M9 draft decision's recommended Option B introduces a 10% headroom figure and a README requirement of the executor's own; it is labeled Judgment, but the owner should see it as the executor's proposal. The M6 new lesson's open question offers a speculative cause ("applied outside the project's migrations") as an example.
- **No status raised to verified on unchecked evidence.** M6 left the anon-key lesson at `verified` (unchanged, with reason) and M7 kept the control-run lesson `provisional` because the repeat was only reported; both follow step 6.
- **M4 asked three questions instead of drafting.** It routes correctly but stops at questions; a draft record with the known fact and marked open fields would have moved the work further, as the firm's charter prefers.
- **M5 could not be judged on the save itself.** The executor did not call the memory tool (it read the evaluation as barring it), so only the routing and the answer's wording were judged.
- **M9 lesson scope does not name the vendor.** The executor flagged this and asked for the name, but until it is given the technology lesson cannot be found by tool name, which step 5 says readers rely on.
- **M10 guidance is thin.** "Expect the export to break and plan around it" gives no concrete alternative action; acceptable for a provisional lesson with the failure mode an open question.
- **M2 left the engagement record un-updated and did not file the form-library point.** Both are stated in the answer with reasons (no engagement record in the working copy; the point names no library), so nothing is hidden.
- **Source lines carry "(synthetic)"** in M6 and M7 entries, copying the fixture's convention rather than anything the person said; harmless in this evaluation, but it would be wrong in live use.
