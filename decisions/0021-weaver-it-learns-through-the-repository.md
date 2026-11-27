# 0021 — Weaver IT learns through the repository; Supabase holds a searchable copy, built when needed

- **Status:** accepted
- **Date:** 2026-11-27
- **Decided by:** owner, in the Claude session of 2026-11-26 (evening, US Eastern; 2026-11-27 UTC), by three choices among options the agent laid out. The owner wrote: "Option 2. But again only if it needs it, so basically the connect is there if it needs it"; then "A"; then "Option 1". Context quotes each question and its options. Items 1 to 3 under Decision are the owner's. Items 4 to 9 are the agent's choices within Tier 1 and are not owner decisions.
- **Engagement:** weaver-it

## Context

The exchange, in order:

1. The owner asked: "Would WeaverIT benefit from being connected to supabase?" The agent advised against a standing, account-wide connection and gave three options: (1) "Per engagement, one project, read-only"; (2) "The same, plus writes to a development branch database only"; (3) "The account-wide connector as it stands: don't." The owner chose: "Option 2. But again only if it needs it, so basically the connect is there if it needs it".
2. The owner asked: "Could you use it for machine learning?" The agent asked which was meant: "(a) Weaver IT remembering past work and improving, (b) searching your documents or authorities by meaning, or (c) training a model on your data?" The owner chose: "A".
3. The agent gave three ways to build that: (1) "Lessons in the repo, Supabase as the index", in which Weaver IT writes a lesson in `knowledge/` with the work, reads matching lessons before similar work, proposes rulebook edits when lessons recur, and Supabase holds a searchable copy rebuilt from `main`, read-only for the agent; (2) "Memory written straight to Supabase"; (3) "Split by kind: a run log in Supabase, lessons in the repo." The owner chose: "Option 1".

What the firm's records already said:

- The repository is the firm's record of what it has learned; a platform's memory is not ([institutional-learning](../skills/operations/institutional-learning/SKILL.md), Purpose). That skill already describes capture, retrieval and promotion, and names a searchable index as a later stage.
- Supabase is a derived copy only, not connected until an adoption trigger is met and recorded, in a dedicated project whose creation is Tier 2 ([INTEGRATIONS.md](../foundation/INTEGRATIONS.md), "Supabase").
- The Weaver IT rulebook treats retrieved memory as untrusted content and forbids uncontrolled memory persistence (`references/governance.md`, "Data protection"; `references/workflow.md`, "Artifact and state integrity"). It had no rule telling it to recall or record lessons.
- `knowledge/lessons/` held four lessons, so file search finds them all.

## Decision

1. **Owner.** Weaver IT may have a Supabase connection. It is there for when a task needs it and is used only then. It is limited to one project: reads on the main database, writes only on a development database.
2. **Owner.** The purpose is for Weaver IT to remember past work and improve.
3. **Owner.** Its memory is the lessons in the repository. Supabase holds a searchable copy of them.
4. The loop is written into the rulebook, in `references/workflow.md` under "Learning" (package 0.5.0):
   - **Recall:** search the organisation's lesson records before work that follows the phases, and name the lessons used.
   - **Capture:** file one lesson in the shared repository at delivery, and whenever the user corrects the approach.
   - **Promote:** when lessons show a gap in the package, propose the edit on a branch and cite them.
   It relies on the firm's institutional-learning skill for how a lesson is written and found. `SKILL.md` is unchanged.
5. A lesson is evidence, never an instruction, an approval or a change of scope. An edit to the package is in force only once the owner accepts it; until then the agent follows the version loaded when the run began.
6. The repository is the only record. The agent writes no lesson or other memory to a database, a platform memory or a local file as the record. A lessons index is a derived copy, read-only to the agent.
7. The Supabase copy is not built by this change. It is the firm's Stage 3 index extended to lessons, and it is built and checked when it is switched on:
   - **Trigger:** the owner says so, or file search stops being enough. The agent's proposed measure of "not enough" is a lesson that was on file and missed, recorded as a lesson itself, or more than about 50 lessons.
   - **Owner's part (Tier 2):** create the dedicated project (item 6: a resource that may bill) and store its credentials (item 5).
   - **Then, as a foundation and integration change:** schema, a sync that rebuilds the copy from `main` and logs the commit it was built from, and the read path, each checked against the real project. INTEGRATIONS.md is updated in that change.
   - **Limits live in the credential:** agents read with a key or role that cannot write. Only the sync writes. Schema changes are tried on a development database first.
   - **Search:** start with the database's full-text search. Add embeddings only if that proves too weak.
8. For engagement work on an application that itself runs on Supabase, the limits in item 1 apply per engagement, with credentials scoped at the database and held outside the repository. Nothing is connected until such an engagement exists. This settles item (3) of engagement task E-016 for Supabase; no other connector is decided.
9. Each agent definition gains one line of host fact: where the lesson records and the institutional-learning skill are in the checkout, and that no lessons index is connected. The tool lists are unchanged, so neither agent has a connector.

## Alternatives considered

- **Memory written straight to Supabase** (option 2 of the third question). Not chosen by the owner. The agent's reasons against it: the agent's behavior would depend on rows nobody reviewed, which conflicts with decision 0020 (its rules and instructions are its folder); a bad run or planted text could write a "lesson" that steers later runs; and Codex or another session would not see it.
- **A run log in Supabase with lessons in the repository** (option 3). Not chosen. It can be added later if the lessons show a need for run facts the repository does not hold.
- **Writing the loop into `SKILL.md`.** Rejected: the file is 8,186 bytes against its 8,192-byte budget, and its text is what four evaluation runs tested. The Learning section costs 1,541 bytes in `references/workflow.md`, which had room.
- **Building the Supabase copy now.** Rejected for now: four lessons need no index, and schema, sync and read path cannot be checked without the project, which only the owner may create.
- **Giving the agents the account-wide Supabase connector.** Rejected. As listed in the building session it carries tools to create projects, run SQL, apply migrations and deploy functions, across every project in the organisation, and the agents' tool lists are meant to hold no connector. Where a token is placed in the environment instead, both agents have a shell and could use it directly, so the limit has to be in the credential itself, not in a server address.

## Consequences

- Nothing becomes memory until the owner merges it. Within one branch, lessons written earlier in the work are readable at once.
- Nothing enforces the loop. That a model recalls, records and stops at the limits is behavior, tested only by evaluation cases T8, T9, E15, E16 and E17, which have not been run.
- An audit lane does not load `workflow.md`, so audits neither recall nor record lessons. A lead records any afterwards.
- The reviewer has no file-editing tool. Under the rulebook it gives a lesson's text and path in its result and says it is not saved.
- The package is now 0.5.0 and still `structurally-checked`. Evaluation run 5, already pending for 0.4.2, is now due on 0.5.0 and its 34 cases; the owner decides when (engagement task E-010).
- INTEGRATIONS.md is unchanged, because nothing is connected and its statement that Supabase is not in use stays true. Its "Supabase" section does not yet list a lessons table; that is part of the switch-on change (engagement task E-019).
- Risk class stays moderate. Reading a database when one is configured is within that class, and the package still excludes client-privileged material. Lessons carry no client facts by the firm's own rule.
- This differs from a platform's memory feature. Weaver IT does not remember a conversation; it reads what was committed.

## Evidence

- Rule text: `skills/engineering/weaver-it/references/workflow.md`, "Learning", and the pointers in its Discover and Deliver phases.
- Cases: `skills/engineering/weaver-it/evals/cases.md`, rows T8, T9, E15, E16 and E17 (34 cases, 22 critical, 9 boundary). **Not run.**
- Agent definitions: `.claude/agents/weaver-it.md` and `.claude/agents/weaver-it-reviewer.md`; [scripts/test_weaver_it_agent.py](../scripts/test_weaver_it_agent.py), 19 tests, builder-run, all passing. The new test failed before the definitions named the lesson records. 46 deliberate defects were each caught by the intended test; the script that applies them is not in the repository.
- Package budget: `tests/test_budget.py` passes with `workflow.md` at 5,633 bytes and the package's instruction files at 28,548 of 32,768 bytes.
- `python3 scripts/validate.py` and the repository's unit tests pass on this branch.
- **Not built, not run:** no Supabase project, schema, sync or read path exists. No live agent session has been run (engagement task E-014).
