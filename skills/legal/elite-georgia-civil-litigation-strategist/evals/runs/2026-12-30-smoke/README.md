# Smoke run on 0.4.0, 2026-12-30: run artifacts

**This is not a run of record.** It covers part of the case list, so it has no entry in `../../results.json`, and it changes no status. The package's status is in `catalog.json`, and the bar it must meet is in the repository's evaluation standard. This folder keeps what was run. The results and their limits are in [summary.md](summary.md).

## What was run

- **Package:** `elite-georgia-civil-litigation-strategist` 0.4.0 at commit `983d0893233ee8837c391b2015903f4ebcc551f4`, evaluation fingerprint `f5a53fd1`, exported without `evals/`, with `ga-research-standards` 0.1.1 beside it.
- **Why:** the owner's instruction of 2026-12-30, 16:20 ET, asked for "a targeted smoke evaluation (at least the Run-8 format-sensitive eval cases plus 5 of the new T57-T71 / E34-E38 position-building cases)". That instruction is the approval this metered run needed.
- **Set A (batch 1), 16 cases:** every case run 8 failed on a format rule (A1, T1, T3, T12, T13, T14, T16, E7, E8, E10, E12, E14, T31, T33, E29, T47), on run 8's own inputs, copied from `../2026-12-29-run8/`.
- **Set B (batch 2), 8 cases:** T57, T58, T60, T63, T66, T70, E36 and E38, from the 20 cases 0.4.0 added. The input for each is the task text of its row in `../../cases.md`.
- **Method:** that of runs 5 to 8, without new input authors (set A reuses run 8's inputs; set B uses the rows' own text). One executor for each set, as a separate agent session that saw only the exported package and its inputs, with no tools for research. One judge for each set, as a separate agent session that saw the answers, the inputs, the case rows, the ledger, and for set A the run-8 authors' notes. The instructions each received are in this folder, as sent.
- **Who:** all four sessions are Claude subagents of one parent session, whose model is Fable 5.2 (`claude-fable-5-2`). Assumption: each ran on the parent's model, the harness's default; no session reported its own model identifier. None built the skill or wrote the cases. The session that started them built the commit and wrote their instructions.

## Files

| File | Content |
|---|---|
| `instructions-executor.md`, `instructions-judge.md` | The instructions, as sent |
| `batch1-inputs.md`, `batch1-answers.md`, `batch1-judgment.json` | Set A |
| `batch2-inputs.md`, `batch2-answers.md`, `batch2-judgment.json` | Set B |
| `summary.md` | The results, what the failures rest on, the lengths, and the limits |

Each judgment has, for every case: the result, whether the row is critical, the deciding words, the four format rules marked ok, fail or n/a, the readings that would change the result, and the answer's length.

## Use recorded by the harness

Tokens used by each session, as its completion notice reported them (Source-reported): executor A 476,866; executor B 765,223; judge B 639,073; judge A at least 249,648 (its process was restarted near the end, and the notice covers only the resumed part).
