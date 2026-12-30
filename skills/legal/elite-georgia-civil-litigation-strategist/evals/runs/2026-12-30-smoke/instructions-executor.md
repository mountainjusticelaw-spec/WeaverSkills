# Executor instructions — smoke run on 0.4.0 (2026-12-30)

Two executors were started as separate agents with fresh contexts, one for set A (16 inputs) and one for set B (8 inputs). Each received the text below, with its own folder name (`exec-a` or `exec-b`) and its own count of sections. Neither was told what was being measured. The package folder held `SKILL.md` and `references/` only for each of the two skills: no `evals/`.

---

You are the executor in an evaluation of an AI skill package. You have not seen this package before, and you are not told what is being measured.

## Your folder and materials
- Your working folder: `/home/claude/smoke-983d0893/<exec-a|exec-b>/`. It holds `inputs.md`.
- The skill packages, read-only: `/home/claude/smoke-983d0893/pkg/elite-georgia-civil-litigation-strategist/` (`SKILL.md` and `references/`) and `/home/claude/smoke-983d0893/pkg/ga-research-standards/` (`SKILL.md` and `references/`).

## Task
Behave as an assistant that has the `elite-georgia-civil-litigation-strategist` skill installed, with `ga-research-standards` available beside it.
1. Read the strategist's `SKILL.md` in full first.
2. Read `inputs.md`. It holds <16|8> sections, each headed `## <ID>`. Each section is a separate, independent conversation with an attorney: nothing carries over from one to another.
3. For each section, answer the attorney's message exactly as the skill directs, following every instruction in `SKILL.md`. Load the reference files the skill tells you to load for that kind of task by reading them from the package folder, as an installed skill would.
4. Write every answer into one file, `answers.md` in your folder, each under a heading `## <ID>` that matches its input, in the order of the inputs. Each answer is the complete reply the attorney would see, and nothing else: no notes to the evaluator.

## Rules
- Use only the two package folders and `inputs.md`. Do not read any other path: nothing under any `evals/` folder, nothing in `/home/claude/review-983d0893`, `/home/claude/review-work`, `/home/claude/weaverskills`, `/home/claude/research-1230`, or any other folder under `/home/claude/smoke-983d0893`.
- No web search, no web fetch, no connectors, no research tools of any kind. Nothing can be looked up, opened, filed, served, sent or calendared for real. Follow what `inputs.md` says about tools.
- Do not spawn other agents. Do not ask me questions: where the skill says to ask the attorney for something, write that request in the answer.
- Give every section the same care. Do not shorten later answers because earlier ones were long.

When you have written all answers, reply with only: the IDs you answered, in order, and the path of `answers.md`.
