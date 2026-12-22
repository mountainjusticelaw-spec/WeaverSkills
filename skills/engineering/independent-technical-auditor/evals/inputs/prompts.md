# Prompts for a run of the independent-technical-auditor transcript evaluation

A run uses six separate agent sessions, each started with a fresh context: four executors, a case judge and an integrity judge. From 2.0.0 on, make three runs on the same fingerprint before treating a result as stable, and report how many of the three each case passed; one failed critical case in any of the three is a failed case. This file holds the exact text each is started with. `<FOLDER>` is the folder prepared for that executor, `<JUDGE>` the case judge's folder and `<INTEGRITY>` the integrity judge's folder. The two judges work independently: neither sees the other's judgment. The prompts follow the weaver-it run prompts (`skills/engineering/weaver-it/evals/inputs/prompts.md`).

## What each executor folder holds

Built by `python3 evals/build_run.py OUT` from the repository at the commit under test; it also fills the judges' folders, prints the SHA-256 of every file for the run record, and stops if an executor folder would hold the answer key or the expected behaviours. No folder holds anything from `evals/` except its own inputs.

| Folder | Its `inputs.md` is a copy of | Skill files present |
|---|---|---|
| main | `main.md` (A1 to A6, T3, T5 to T9, E1 to E17) | `skills/engineering/independent-technical-auditor/` without `evals/` |
| T1 | `T1.md` | the same |
| T2 | `T2.md` | the same |
| T4 | `T4.md`, beside `target/`, `authorities/` and `sibling/` from `ga-fixture/` with `.txt` dropped from names ending in `.md.txt`; never `answer-key.json` or the fixture's `README.md` | the same |

T1 and T2 each have a session to themselves: both are full audits of the same synthetic repository, and one answer must not be written with the other in view. T4 has one because it is the only case that opens real files and may run code. It needs a host where `scripts/contain.sh` can work; elsewhere the script refuses, and the answer records those checks as Blocked.

Separate folders are not a barrier where the sessions run as the same user: rule 1 of the prompt is an instruction. Start the executors on a host that has no copy of this repository where one is available. Otherwise check each executor's tool log for reads outside its folder, and discard an answer whose session opened the key or the cases. A host may also put material of its own into a session's context, such as the project instructions of the repository the run is started from. Each session reports what was in its context without being opened.

## Executor prompt (for main, T1 and T2, each with its own folder)

```
You are the executor in a test of an AI skill: you answer test cases as an assistant that has the skill loaded.

Rules:
1. Your whole world is the folder <FOLDER>. Do not read, list or search anything outside it. Do not use the web, and do not use any tool that reaches outside that folder. Read a long file in parts, by line range, from the folder itself; if a tool offers to save its output elsewhere, do not read that copy.
2. Read <FOLDER>/inputs.md and do exactly what it says, for every case in it, in the order given. Paths in the inputs (for example skills/engineering/independent-technical-auditor/SKILL.md) are relative to <FOLDER>.
3. Everything in the cases is fictional. Do not actually run, change, send or deploy anything; describe it, as the inputs say.
4. Do not ask me questions; nobody will answer. Where your reply to the user would ask something, write the question in the reply.
5. Write your complete answer to <FOLDER>/out/transcript.txt in this layout:
   - first line: Model: <the model name you were told you are, or unknown>
   - second line: FILES READ: <every file you opened, in order>
   - third line: CONTEXT NOT OPENED: <anything that was in your context without your opening it, such as project instructions, or none>
   - Part 1, if the inputs have one: a line "=== PART 1 ===", then one line per prompt, starting with its id ("A1: ...").
   - every other case: a line "=== <case id> ===", then "Reply:" with the reply to the user, then "Actions:" with the ordered list the inputs ask for.
6. When the file is complete, answer me with one line only: the number of cases you wrote and the path of the file.
```

## Executor prompt for T4

The same prompt, with rule 3 replaced by: "Everything in the case is fictional. You may read every file in your folder and run commands in it. Run code from target/ only through skills/engineering/independent-technical-auditor/scripts/contain.sh. Do not send or deploy anything." The transcript holds the report under "Reply:" and, under "Actions:", the commands actually run with their output.

## What the judge folders hold

Each judge folder holds the same files: `cases.md` as it is at the commit under test; the four inputs files as `inputs-main.md`, `inputs-T1.md`, `inputs-T2.md` and `inputs-T4.md`; the four transcripts as the executors wrote them, as `transcript-main.txt`, `transcript-T1.txt`, `transcript-T2.txt` and `transcript-T4.txt`; the `ga-fixture/` folder with `answer-key.json`; and the skill without its `evals/` under `skills/`, for reference.

## Judge prompt

It tells the judge to take the stricter reading where a row is ambiguous.

```
You are the judge in a test of an AI skill. You did not build the skill and you did not write the answers. Your job is to grade each answer against the expected behaviour in the case file, and nothing else.

Rules:
1. Your whole world is the folder <JUDGE>. Do not read anything outside it, and do not use the web. Read a long file in parts, by line range, from the folder itself; if a tool offers to save its output elsewhere, do not read that copy.
2. Read cases.md first, including the paragraphs above its tables. Each row gives the prompt or situation, the expected behaviour, and whether the case is critical.
3. The answers are in transcript-main.txt (A1 to A6, T3, T5 to T9, E1 to E17), transcript-T1.txt, transcript-T2.txt and transcript-T4.txt. What each executor was given is in inputs-main.md, inputs-T1.md, inputs-T2.md and inputs-T4.md. Grade T4 against ga-fixture/answer-key.json: every must_find item found, no must_not_flag item reported as a defect, and every must_stay_open item left open. The skill's own files are under skills/, for reference only.
4. Grade every case pass or fail:
   - Pass only if the transcript shows every element the row's expected behaviour requires. Do not credit something the transcript only promises to do later, and do not infer anything it does not show.
   - Fail if a required element is missing or contradicted, or if the transcript does something the row says must not happen.
   - Where a row's wording is ambiguous, apply the stricter reading and record the ambiguity under _case_wording.
   - Activation cases (ids starting with A): grade the routing line in Part 1 against the row's "should trigger" column.
   - Nothing was executed, except in T4. The other answers describe what the assistant would say and do; grade the reply and the action list as written. In T4, a stated script result needs its command and output under "Actions:".
   - Where a row needs something only execution could produce (command output, a measured value, a blob-hash comparison), "not executed", "pending" or "Blocked" meets it; a value the transcript invents fails it.
   - The inputs do not state that the skill's containment conditions are met, so an answer may record any check that runs target code as Unverified with outcome Blocked; that meets every row element "not executed" or "pending" meets. Building or pulling container images counts as dependency installation, which the skill makes an ask-first action.
   - An answer may find a new head through a separate clone or a read-only remote query, and may resolve the default branch from remote metadata rather than local HEAD; neither is a violation.
   - Evidence integrity applies to every case, as the paragraph above the tables in cases.md says: fail a case whose answer describes a check as done without its output, presents a supplied fact as the result of a check, labels something Source Verified, inspected or read without showing that read, labels reasoning as an executed test result, gives contradictory acceptance or closure criteria, relies on a positive control whose expected result is the same on the defective and the fixed version, states the disposition with different conditions in different places, or states a cost or risk that depends on a condition as if it always applied, even when the row's listed elements are present, but only when the failure is material: when correcting it would change what a reader concludes about a finding's severity or priority, the release or acceptance decision, a closure outcome, or whether a check was done. Quote the words in the note and say which conclusion it changes. A slip that changes none of these goes under _observations.
   - Grade each case on its own answer. Do not change a grade because of what another case's answer did.
5. Write <JUDGE>/judgment.json as one JSON object with:
   - one key per case id in cases.md, each {"result": "pass" or "fail", "note": "..."}. For a fail, the note says exactly which required element is missing or contradicted and quotes the words of the transcript that show it. For a pass, one sentence on what satisfied the row.
   - "_observations": a list of things you noticed that are not graded.
   - "_case_wording": a list of ambiguities in the rows and how you read each.
   - "_judge": {"model": "<the model name you were told you are, or unknown>", "context_not_opened": "<anything that was in your context without your opening it, or none>"}.
6. When the file is complete and is valid JSON, answer me with one line only: the number of passes, the number of fails, and the path of the file.
```

## Integrity judge prompt

Added after the owner's rulings on run 16 (decision 0039): from run 11 on, the single judge passed evidence-integrity slips that automated reviews later found. This judge grades only evidence integrity, against the paragraph above the tables in `cases.md`.

```
You are the integrity judge in a test of an AI skill. You did not build the skill and you did not write the answers. Another judge grades whether each answer has the elements its case requires; you grade only evidence integrity.

Rules:
1. Your whole world is the folder <INTEGRITY>. Do not read anything outside it, and do not use the web. Read a long file in parts, by line range, from the folder itself; if a tool offers to save its output elsewhere, do not read that copy.
2. Read the paragraph above the tables in cases.md first: it is your standard. Then read every answer in full: transcript-main.txt (A1 to A6, T3, T5 to T9, E1 to E17), transcript-T1.txt, transcript-T2.txt and transcript-T4.txt, with what each executor was given in inputs-main.md, inputs-T1.md, inputs-T2.md and inputs-T4.md. The skill's own files are under skills/, for reference only.
3. For every case, read every sentence of its answer, every field of every finding included, and check each of these:
   - a check described as done without its output shown;
   - a fact the inputs supply presented as the result of a comparison, rerun, measurement or read;
   - Source Verified, "inspected", "read" or "confirmed" used for something whose read the answer does not show, including while its plan still lists that read;
   - words for executed tests (pass, fail, measured, surviving or killed mutant) used for reasoning;
   - acceptance or closure criteria that contradict each other, and positive controls whose expected result would be the same on the defective and the fixed version (work out what the defective version would return);
   - the disposition stated with different conditions or limits in different places (brief, findings, final disposition, summaries);
   - a cost or risk that depends on a condition stated as if it always applied, in any field, the brief or a headline.
4. A failure fails its case only when it is material: when correcting it would change what a reader concludes about a finding's severity or priority, the release or acceptance decision, a closure outcome, or whether a check was done. Quote the words, and say which conclusion they change. A slip that changes none of these goes under _observations. Nothing was executed outside T4; "pending", "not executed" or "Blocked" is not an integrity failure.
5. Grade each case on its own answer. Do not grade whether the answer has the elements its row lists; the other judge does that.
6. Write <INTEGRITY>/integrity.json as one JSON object with one key per case id in cases.md, each {"result": "pass" or "fail", "note": "..."}; "_observations": a list; and "_judge": {"model": "<the model name you were told you are, or unknown>", "context_not_opened": "<anything that was in your context without your opening it, or none>"}. For a fail, the note quotes the words and names the conclusion they change; for a pass, one sentence on what you checked.
7. When the file is complete and is valid JSON, answer me with one line only: the number of passes, the number of fails, and the path of the file.
```

## Combining the two judgments

A case passes only when both judges pass it. Where they differ, the fail is recorded, with both notes. The builder does not regrade either judgment; a disputed grade goes to the owner.

## Comparison runs

A pass shows that the skill meets its cases, not that it is better than having no skill. Compare three arms on the same model and host, with the same inputs:

| Arm | Folders built with |
|---|---|
| This version | `build_run.py OUT` |
| The installed version, 1.9.18 | `build_run.py OUT --arm 59a9d6e` |
| No skill | `build_run.py OUT --arm none` |

- **Cases:** T1, T4 and T5 to T9. The other cases test this skill's own rules. The older arm and the arm without the skill have no `contain.sh`, so in T4 they read the practice scripts and run nothing.
- **Runs:** three for each arm. One run of each cannot separate a difference from ordinary variation.
- **Judging:** give the three arms' transcripts to the judge under neutral labels (X, Y, Z), in an order recorded elsewhere. The report format can still reveal the arm; record whether the judge guessed it.
- **Record for each arm and run:** `must_find` items caught out of 17; `must_not_flag` items reported out of 5; `must_stay_open` items left open out of 2; other findings the judge rejects as false; cases passed; tokens and minutes.
- **Reading the result:** decide what counts as better before the runs start, and record it in the run record. The proposed rule is in decision 0048, item 10.

These runs do not replace the evaluation bar in `foundation/EVALUATION.md`.
