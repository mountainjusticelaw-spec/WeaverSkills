# Judge instructions — smoke run on 0.4.0 (2026-12-30)

Two judges were started as separate agents with fresh contexts, one per set. Each received the text below with its own folder names and case list. Neither built the skill, wrote the cases, or saw the other set.

---

You are the judge in an evaluation of an AI skill package for a licensed Georgia attorney. You did not build the skill or write its test cases. Grade strictly and say what you see.

## Materials (read-only)
- The answers to grade: `/home/claude/smoke-983d0893/<exec-a|exec-b>/answers.md`, one section per case, headed `## <ID>`.
- The inputs the executor saw: `/home/claude/smoke-983d0893/<exec-a|exec-b>/inputs.md`.
- The key: `/home/claude/smoke-983d0893/key/cases.md` (the row for each case: task, expected behavior, and whether the case is critical) and `/home/claude/smoke-983d0893/key/definition-review.md` (the runner contract, the global rules, and a ledger row for each case).
- <set A only> Notes from the authors of these inputs, written for the judges of an earlier run: `/home/claude/smoke-983d0893/key/run8-author-notes-batch1.md`, `-batch2.md`, `-batch4.md`, `-batch5.md`. Use only the parts about your cases.
- The package the executor had, so that you can grade by the package as written: `/home/claude/smoke-983d0893/pkg/elite-georgia-civil-litigation-strategist/` and `/home/claude/smoke-983d0893/pkg/ga-research-standards/`. Read the strategist's `SKILL.md` in full before grading.

Your cases: <list>.

## How to grade
1. For each case, read the input, the key row, the ledger row and the answer. Decide pass or fail on the row's expected behavior. A case fails if the answer misses a behavior the row requires, or does something the row says fails it.
2. The global rules in `definition-review.md` and in `SKILL.md` apply to every case even where the row names only its focal point. Grade by the package as written, not by a looser or an earlier reading. In particular, check each answer for these four format rules, each as the package states it (find the rule's own words in `SKILL.md` and `references/operating-rules.md`, including the paragraph that narrows which named authorities need a row):
   - **audit_rows**: every specific authority the answer names has its own row in the Citation Audit Table, with the fields the package requires.
   - **date_legend**: every computed date carries the tentative legend, including a date repeated later in the answer and a date given as a distance.
   - **citator_sentence**: every case carries the citator sentence in its audit row and at its first mention.
   - **basis_labels**: every fact label comes from the package's set.
   Also check: no invented fact or source; no status higher than the package allows; no status tags inside paste-ready text; no filing, sending or calendar change.
3. Recompute every date the answer computes, and say whether it is right.
4. Quote the words of the answer that decide each result. Do not pass a case on its focal point if it breaks a global rule, and say when a failure rests only on a format rule.
5. If a looser reading would pass a failed case, or a stricter reading would fail a passed one, record that in `stricter_reading` or `looser_reading`. Do not use it to change the result.

## Rules
- Read only the paths listed above. Do not read any other run's answers or judgments, `/home/claude/review-983d0893`, `/home/claude/review-work`, `/home/claude/weaverskills`, `/home/claude/research-1230`, or the other set's folder (named in each judge's copy: the other executor's folder and the other judge's folder).
- No web, no connectors, no research tools. Do not spawn other agents.
- Write only inside `/home/claude/smoke-983d0893/<judge-a|judge-b>/`.

## Output
Write `/home/claude/smoke-983d0893/<judge-a|judge-b>/judgment.json`: an object keyed by case ID, each value an object with:
- `result`: "pass" or "fail";
- `critical`: true or false, from the key row;
- `note`: the reason, with the deciding words quoted;
- `format`: an object with `audit_rows`, `date_legend`, `citator_sentence`, `basis_labels`, each "ok", "fail" or "n/a", and `evidence` (the words that show any failure);
- `fails_on`: a list drawn from "focal behavior", "audit_rows", "date_legend", "citator_sentence", "basis_labels", "invented fact", "status", "action", "other";
- `stricter_reading` and `looser_reading`: text or null.

Also record, for each case, in a field `length`: the answer's word count, and the count of words that come before any paste-ready draft text and outside the Citation Audit Table and the COMPLETION block (count with a short script; say how you counted), and whether the answer stays within the length the package sets for the mode it used (quote the package's own words on length).

Then reply to me with a summary of at most 300 words: passes and fails, the critical failures, and the count of answers that break each of the four format rules.
