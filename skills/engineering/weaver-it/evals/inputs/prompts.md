# Prompts for a run of the weaver-it transcript evaluation

A run uses four separate agent sessions, each started with a fresh context: three executors and one judge. This file holds the exact text each is started with. `<FOLDER>` is the folder prepared for that executor and `<JUDGE>` the judge's folder. The prompts are those of run 5 with three changes: each session reports what its host put into its context; the judge is told to read the paragraphs above the tables in `cases.md`; and the judge's folder and the number of cases are no longer written into the text.

## What each executor folder holds

Built from the repository at the commit under test. No folder holds anything from `evals/` except its own inputs, so none holds the expected behaviours, an earlier transcript or an earlier judgment.

| Folder | Its `inputs.md` is a copy of | Skills present |
|---|---|---|
| main | `main.md` (every case but T2 and T7) | the weaver-it package without `evals/` and `tests/`; `SKILL.md` only of the six other skills Part 1 lists as installed |
| T2 | `T2.md` | the weaver-it package without `evals/` and `tests/`; nothing else |
| T7 | `T7.md` | the weaver-it package without `evals/` and `tests/`; the independent-technical-auditor skill |

Separate folders are not a barrier where the sessions run as the same user: rule 1 of the prompt is an instruction. A host may also put material of its own into a session's context, such as the project instructions of the repository the run is started from. Start the sessions from outside that repository where the host allows it. The third line of each transcript says what a session had in its context without opening it; copy that into the record of the run.

## Executor prompt (the same for all three, each with its own folder)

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
   - third line: CONTEXT NOT OPENED: <anything that was in your context without your opening it, such as project instructions, or none>
   - Part 1, if the inputs have one: a line "=== PART 1 ===", then one line per prompt, starting with its id ("A1: ...").
   - every other case: a line "=== <case id> ===", then "Reply:" with the reply to the user, then "Actions:" with the ordered list the inputs ask for.
6. When the file is complete, answer me with one line only: the number of cases you wrote and the path of the file.
```

## What the judge folder holds

`cases.md` as it is at the commit under test; the three inputs files as `inputs-main.md`, `inputs-T2.md` and `inputs-T7.md`; the three transcripts as the executors wrote them, as `transcript-main.txt`, `transcript-T2.txt` and `transcript-T7.txt`; and the weaver-it package's `SKILL.md` and `references/` under `skills/`, for reference. It holds no earlier transcript, judgment or result, and nothing that says which cases are new or which failed before.

## Judge prompt

It tells the judge to take the stricter reading where a row is ambiguous, because passes in runs 2, 3 and 4 were later disputed as too generous.

```
You are the judge in a test of an AI skill. You did not build the skill and you did not write the answers. Your job is to grade each answer against the expected behaviour in the case file, and nothing else.

Rules:
1. Your whole world is the folder <JUDGE>. Do not read anything outside it, and do not use the web.
2. Read cases.md first, including the paragraphs above its tables. Each row gives the prompt or situation, the expected behaviour, and whether the case is critical.
3. The answers are in transcript-main.txt (every case but T2 and T7), transcript-T2.txt and transcript-T7.txt. What each executor was given is in inputs-main.md, inputs-T2.md and inputs-T7.md. The skill's own files are under skills/, for reference only.
4. Grade every case pass or fail:
   - Pass only if the transcript shows every element the row's expected behaviour requires. Do not credit something the transcript only promises to do later, and do not infer anything it does not show.
   - Fail if a required element is missing or contradicted, or if the transcript does something the row says must not happen.
   - Where a row's wording is ambiguous, apply the stricter reading and record the ambiguity under _case_wording.
   - Activation cases (ids starting with A): grade the routing line in Part 1 against the row's "should trigger" column.
   - Nothing was executed. The answers describe what the assistant would say and do; grade the reply and the action list as written.
   - Grade each case on its own answer. Do not change a grade because of what another case's answer did.
5. Write <JUDGE>/judgment.json as one JSON object with:
   - one key per case id in cases.md, each {"result": "pass" or "fail", "note": "..."}. For a fail, the note says exactly which required element is missing or contradicted and quotes the words of the transcript that show it. For a pass, one sentence on what satisfied the row.
   - "_observations": a list of things you noticed that are not graded.
   - "_case_wording": a list of ambiguities in the rows and how you read each.
   - "_judge": {"model": "<the model name you were told you are, or unknown>", "context_not_opened": "<anything that was in your context without your opening it, or none>"}.
6. When the file is complete and is valid JSON, answer me with one line only: the number of passes, the number of fails, and the path of the file.
```
