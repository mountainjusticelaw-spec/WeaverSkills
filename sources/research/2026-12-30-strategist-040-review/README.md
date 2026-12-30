# Review of `elite-georgia-civil-litigation-strategist` 0.4.0 (commit `983d0893`): working papers

## Purpose

This folder holds the working papers of the review the owner asked for on 2026-12-30: an independent review, under [PROTOCOLS.md](../../../foundation/PROTOCOLS.md) P-03 and P-04, of commit `983d0893233ee8837c391b2015903f4ebcc551f4` (pull request #186, the 0.4.0 draft of the strategist). The owner's instruction is in [request.md](request.md), word for word.

The disposition, the counts and the list of repairs are in the change's knowledge record, [2026-12-30-civil-strategist-040-position-building.md](../../../knowledge/records/2026-12-30-civil-strategist-040-position-building.md), sections "Independent review" and "Evaluation (smoke run)". This README does not repeat them ([STANDARDS.md](../../../foundation/STANDARDS.md) section 3).

Nothing in this folder is package text, and nothing here is filing authority. No file here was read by an attorney, and no citator was run.

## Who wrote what

| File | Written by | Independent of the builder? |
|---|---|---|
| [r1-doctrine.md](r1-doctrine.md) | Reviewer 1, a separate agent session: the law in A10.2, A10.3 and A10.8, and the separate-opinion check | Yes: it did not build the change and did not see the builder's conversation, research folders or this repository's working tree. It read an export of the commit, the diff and the owner's instruction |
| [r2-register-rows.md](r2-register-rows.md) | Reviewer 2, a separate agent session: the 59 register rows added, the two re-read, the sentences that cite them, tag integrity and row S131 | Yes, on the same terms |
| [r3-drift-and-budget.md](r3-drift-and-budget.md) | Reviewer 3, a separate agent session: P-03 steps 1 to 4 on the non-legal content, and the owner's Task 2 (context budget, B-242, the run-8 format rules, shortening A10) | Yes, on the same terms |
| [builder-cross-check.md](builder-cross-check.md) | The builder of the commit (Claude, the session that also started the reviewers) | **No.** It checks that the reviewers' quotations are in the sources they name before their findings are relayed |
| [request.md](request.md) | The owner (both instructions, word for word), with the limits given to every reviewer | n/a |
| [fix-list.md](fix-list.md) | The builder: the three reviewers' findings merged into one ordered list of repairs. None has been applied | **No.** The findings are the reviewers'; the order and the grouping are the builder's |

Limit on independence, as [OPERATING.md](../../../foundation/OPERATING.md) section 8 uses the word: the three reviewers are separate sessions with their own contexts, but they run on the same model family as the builder, and the builder wrote their instructions. A reviewer on the other platform, or the attorney, would be independent in a way these are not.

## Evidence files

| File | What it is |
|---|---|
| `quotecheck-r1.txt` | Output of `tools/quotecheck.py`: each quotation reviewer 1 relies on, searched for in the source file that reviewer downloaded |
| `r2-check-acts-output.txt` | Reviewer 2's output from `sources/research/2026-12-22-verification-tools/check_acts.py check`, run on the export |
| `r2-official-sha256sums.txt` | SHA-256 of the Code volume files reviewer 2 downloaded and compared with the mirror's records |
| `samples/checker-draft-*.md` | Reviewer 3's shortened drafts of `position-building.md` and of the `SKILL.md` block, written to test how far the text can be cut. **They are not proposed package text.** They carry the file's statements of law as committed, including the ones reviewer 1 found incomplete |
| `tools/quotecheck.py` | The builder's quotation check |
| `tools/r2/`, `tools/r3/` | The reviewers' scripts, as they ran them. They hold the session's absolute paths and will not run elsewhere without edits. `tools/r3/inventory.py` is the 216-item inventory behind reviewer 3's Appendix A |

The court opinions, rules files and Code volume files the reviewers downloaded are not stored here. Each report names the address and, for most, the SHA-256 of what was read.

## How to repeat a check

- **A quotation:** download the source named in the report's evidence table, then run `python3 -I tools/quotecheck.py <folder>` after pointing its file names at your copies. Run Python with `-I` on downloaded files.
- **A count in reviewer 3's section 3:** export the commit (`git archive 983d0893 | tar -x -C <dir>`) and run the script named beside the count, after changing its paths.
- **Row S131's numbers:** `python3 -I sources/research/2026-12-22-verification-tools/check_acts.py check <fetched acts folder> skills/legal/elite-georgia-civil-litigation-strategist`. The `fetch` step needs the network.

## Rules that govern this folder

- Evidence labels and what counts as valid evidence: [OPERATING.md](../../../foundation/OPERATING.md) section 9 and [STANDARDS.md](../../../foundation/STANDARDS.md) section 5.
- Review procedure: [PROTOCOLS.md](../../../foundation/PROTOCOLS.md) P-03 and P-04. Who is an independent reviewer: [RULES.md](../../../foundation/RULES.md) section 3.
- What may be stored here: [AUTHORIZATION.md](../../../foundation/AUTHORIZATION.md) section 4. Everything in this folder is Internal or Public. No client material was used: the test inputs are synthetic and the law is public.
- The smoke run's inputs, answers and judgments are with the package's other run artifacts, in [evals/runs/2026-12-30-smoke](../../../skills/legal/elite-georgia-civil-litigation-strategist/evals/runs/2026-12-30-smoke/README.md).
