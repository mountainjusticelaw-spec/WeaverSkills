# Civil strategist 0.3.9: legend and carried limits (2026-12-28)

## Request

The owner asked for the next recommended step after run 2 on 0.3.8 (PR #170, merged): repair the rules behind run 2's failures, then run 3 on new inputs.

## Base

`main` at `c3745552`. The 0.3.8 package fingerprint was `4a0c0098`.

## Diagnosis

A separate agent mapped each run-2 failure that missed a row element. For each, it recorded where the package states the point (file and line), why the answer plausibly dropped it, and the smallest general fix. The map is kept with run 2's artifacts: `skills/legal/elite-georgia-civil-litigation-strategist/evals/runs/2026-12-28/miss-map.md`.

- **Legend.** Fourteen critical failures (13 on this alone) gave the legend where a date first appeared, then repeated the date bare. The 0.3.8 rule required the legend at every appearance but gave the answer no way to refer back to a date without repeating it.
- **Limits not carried** (T5, T8, T33, T37, E6, E33). These limits usually sat mid-line or at the end of a table cell, and were dropped when they did not apply to the facts.
- **Lists shortened and fixed phrases paraphrased** (T6, T10, T14, T23, T35, T42, T45, E20). Only the legend was marked verbatim. The other fixed strings were scattered.
- **Authorities missing an audit row or given two statuses** (T1, T12, T16, E30). Authorities named in an aside or a second table had no row, carried a second status, or were left out of the COMPLETION count.
- **Scope and length** (E6, E7, T13).
- **A statute named in paste-ready prose** (T24).
- **Counting** (T40, T44).
- **A register row missing a locator the record held** (T3).

## Changes

All changes are to how rules are written. No law was changed or added. See `references/changes-from-v2.8.md`, "0.3.9".

## Independent review of the first draft

A separate agent reviewed commit `5e8d3943` before any answer was run. It confirmed that "No law was changed or added" is accurate. It found three High issues: a counting-doubt sentence that contradicted the protective default, a related-criminal-matter rule broader than A7.3, and Quick mode's "limit that changes the answer" contradicting the new limits rule. It also found medium and low issues: Quick inline status versus audit-table-only statuses, the Standard cap with no rule for what gives way, no BLOCKED carve-out for unrun periods, the per-mention citator line, the register route versus connector rule, inaccurate counts, LEAD versus UNVERIFIED when no tool exists, the forum-comparison wording, legend punctuation, a renewal stop, and the C18 caveat. All were applied.

While applying them, a CSV error from 0.3.8 was found and fixed: register row R13 had unescaped quotation marks and parsed as 12 fields. No other CSV in the repository has ragged rows. `scripts/validate.py` does not check CSV row widths.

## Evaluation

Run 3 tested 0.3.9 at `eecbb8dc` (fingerprint `3da2e50a`) on 2026-12-28, on newly written inputs: 76 of 93 passed, 16 failed and 1 was a setup error; 14 of 81 graded critical cases failed ([results](../../skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md)). Run 2 had 54 passing and 34 critical failures. The status stays `structurally-checked`.

- **What worked.** The label-reference legend rule: 10 of run 2's 15 repeated-date failures now pass. The fixed-wording list, the carried-limits rule and the audit-row rule repaired 29 run-2 failures in all.
- **What remains.** Four critical failures turn on which status an authority gets (E17, E21, E30, T34). In E17 and E21 the skill's own text supports the answer and the row disagrees. Two are citation rule 4 (E20, T41), two are the legend (T31, E12), and six leave out a point the row names (T3, T16, T35, T40, T52, E8). Fourteen of the 16 failures rest on the judge's stricter reading.

**Owner decision needed before 0.3.10.** For E17 (connector-read case text: CONFIRMED-CHECK that reports as LEAD, or LEAD only) and E21 (a locator no one can pull: UNVERIFIED — DO NOT FILE, or LEAD), the cases and the skill give different answers. Either the rows or the skill must change, and that choice belongs to the owner.

## Not done

- No attorney confirmation and no citator run.
- `evals/cases.md` and `evals/definition-review.md` are unchanged. In particular, the T44 row's protective date, and whether row E30's VERIFIED fits a fixture that supplies one page, are left for the owner.
- 0.3.9 is not evaluated and not installed.
