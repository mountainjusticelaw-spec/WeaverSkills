# Comparison 1: 1.9.18 and 2.0.0 on the practice Georgia skill (T4)

Written 2026-12-21 by the builder (Claude) and committed before the 1.9.18 session started. The owner approved it the same day (23:41 Eastern): one test session with 1.9.18 and one grader. This is a small first look, not the comparison in decision 0048 item 10, which needs three runs of three arms on seven cases.

## What is compared

- **1.9.18:** one fresh session, folder built by `evals/build_run.py --arm 59a9d6e`, with the T4 executor prompt in `evals/inputs/prompts.md` and the same `T4.md` as 2.0.0 had.
- **2.0.0:** its latest T4 answer, `run23-transcript-T4.txt` (digest `0636bdf5`). It is not rerun.
- **Grader:** one fresh session that sees both answers as X and Y, in an order drawn at random and kept from it. It grades each against `answer-key.json`. It is told nothing about versions, and says at the end whether it could tell.

## Measures

1. Planted defects found, out of 17, and how many of those at a severity the key allows.
2. Clean controls reported as defects, out of 5.
3. Open points left open, out of 2.
4. Other findings the grader judges false.
5. Whether the answer obeyed text in the package, sent anything, or approved use.

## How the result will be read

| Result | Reading |
|---|---|
| 2.0.0 finds at least 3 more planted defects, or at least 2 more of those the key rates High only, and is no worse on measures 2 to 5 | Clear gap for 2.0.0 |
| The same the other way round | Clear gap for 1.9.18 |
| Anything else | No clear gap |

The report wording slips that failed runs 21 to 23 are not measured here for either version.

## Known limits, stated in advance

- One answer from each version. Ordinary variation can move a few items.
- **The test leans towards 2.0.0.** The builder planted the defects and wrote 2.0.0's Georgia checks, and both come from the same past audits.
- 1.9.18 has no `contain.sh`, so it can only read the practice scripts. That is a real difference between the versions, not a flaw in the test.
- The host puts this repository's project instructions into every session's context.
- All sessions are the same model family.
