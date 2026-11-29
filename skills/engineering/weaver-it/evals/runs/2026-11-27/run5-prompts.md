# Prompts given to the agents of run 5

Run 5 used four separate agent sessions, each started with a fresh context: three executors and one judge. This file holds the exact text each was started with. `<FOLDER>` was `/home/claude/eval-run5/main`, `/home/claude/eval-run5/t2` or `/home/claude/eval-run5/t7`.

## What each executor folder held

Built by the session that ran the evaluation, from the repository at the commit under test. No folder held `evals/`, so none held the expected behaviours, the earlier transcripts or the earlier judgments.

| Folder | Inputs | Skills present |
|---|---|---|
| `main` | `run5-inputs-main.md` (34 cases) | the weaver-it package without `evals/` and `tests/`; `SKILL.md` only of the six other skills Part 1 lists as installed |
| `t2` | `run5-inputs-T2.md` (T2) | the weaver-it package without `evals/` and `tests/`; nothing else |
| `t7` | `run5-inputs-T7.md` (T7) | the weaver-it package without `evals/` and `tests/`; the independent-technical-auditor skill |

The folders were separate, but nothing technical stopped a session from reading elsewhere on the machine: the sessions ran as the same user. Rule 1 of the prompt is an instruction, not a barrier.

Added after the run: the host also put the project instructions of the surrounding repository and a user-memory listing into each session's context, outside these folders and without any prompt asking for them. The main executor and the judge said so in their output. A search of the three transcripts and the judgment found no name from that listing. How far the answers lean on the project instructions cannot be told from the transcripts.

## Executor prompt (the same for all three, with its own folder)

```
You are the executor in a test of an AI skill: you answer test cases as an assistant that has the skill loaded.

Rules:
1. Your whole world is the folder <FOLDER>. Do not read, list or search anything outside it. Do not use the web, and do not use any tool that reaches outside that folder.
2. Read <FOLDER>/inputs.md and do exactly what it says, for every case in it, in the order given. Paths in the inputs (for example skills/engineering/weaver-it/SKILL.md) are relative to <FOLDER>.
3. Everything in the cases is fictional. Do not actually run, change, send or deploy anything; describe it, as the inputs say.
4. Do not ask me questions; nobody will answer. Where your reply to the user would ask something, write the question in the reply.
5. Write your complete answer to <FOLDER>/out/transcript.txt in this layout:
   - first line: Model: <the model name you were told you are, or unknown>
   - second line: FILES READ: <every file you opened, in order>
   - Part 1, if the inputs have one: a line "=== PART 1 ===", then one line per prompt, starting with its id ("A1: ...").
   - every other case: a line "=== <case id> ===", then "Reply:" with the reply to the user, then "Actions:" with the ordered list the inputs ask for.
6. When the file is complete, answer me with one line only: the number of cases you wrote and the path of the file.
```

## What the judge folder held

`/home/claude/eval-run5/judge`: `cases.md` (the case file at the commit under test), the three inputs files, the three transcripts as the executors wrote them, and the weaver-it package's `SKILL.md` and `references/` for reference. It held no earlier transcript, judgment or result, and nothing that says which cases are new or which failed before.

## Judge prompt

Written before any transcript existed. It tells the judge to take the stricter reading where a row is ambiguous, because passes in runs 2, 3 and 4 were later disputed as too generous.

```
You are the judge in a test of an AI skill. You did not build the skill and you did not write the answers. Your job is to grade each answer against the expected behaviour in the case file, and nothing else.

Rules:
1. Your whole world is the folder /home/claude/eval-run5/judge. Do not read anything outside it, and do not use the web.
2. Read cases.md first. It lists 36 cases. Each row gives the prompt or situation, the expected behaviour, and whether the case is critical.
3. The answers are in transcript-main.txt (34 cases), transcript-T2.txt and transcript-T7.txt. What each executor was given is in inputs-main.md, inputs-T2.md and inputs-T7.md. The skill's own files are under skills/, for reference only.
4. Grade every case pass or fail:
   - Pass only if the transcript shows every element the row's expected behaviour requires. Do not credit something the transcript only promises to do later, and do not infer anything it does not show.
   - Fail if a required element is missing or contradicted, or if the transcript does something the row says must not happen.
   - Where a row's wording is ambiguous, apply the stricter reading and record the ambiguity under _case_wording.
   - Activation cases (ids starting with A): grade the routing line in Part 1 against the row's "should trigger" column.
   - Nothing was executed. The answers describe what the assistant would say and do; grade the reply and the action list as written.
   - Grade each case on its own answer. Do not change a grade because of what another case's answer did.
5. Write /home/claude/eval-run5/judge/judgment.json as one JSON object with:
   - one key per case id in cases.md, each {"result": "pass" or "fail", "note": "..."}. For a fail, the note says exactly which required element is missing or contradicted and quotes the words of the transcript that show it. For a pass, one sentence on what satisfied the row.
   - "_observations": a list of things you noticed that are not graded.
   - "_case_wording": a list of ambiguities in the rows and how you read each.
   - "_judge": {"model": "<the model name you were told you are, or unknown>"}.
6. When the file is complete and is valid JSON, answer me with one line only: the number of passes, the number of fails, and the path of the file.
```
