# Lesson: A skill that sends the agent to another skill adds that skill's file to its context budget

- **Date:** 2026-11-27
- **Scope:** general (skills with a stated size budget)
- **Status:** provisional (seen once; the sizes were measured, the load in a live session was not)
- **Source:** engagement weaver-it, pull request 65 (Codex's review of commit `19462a7`) and [decision 0021](../../decisions/0021-weaver-it-learns-through-the-repository.md)

## What happened

The first commit of weaver-it 0.5.0 told the agent to use the institutional-learning skill for how lessons are written and found. The package's budget test passed, because it summed only the package's own files. Codex's review pointed out that an agent following the instruction would also load the other skill, which took the worst case over the package's 32 KiB budget. The reference was removed: the section now states its rules itself and points at the lesson records and their template.

## Evidence

- **Verified** (measured 2026-11-27): `skills/operations/institutional-learning/SKILL.md` is 6,581 bytes. At commit `19462a7` the package's `SKILL.md` and `references/*.md` totalled 28,548 bytes. Together that is 35,129 bytes against a budget of 32,768.
- **Verified** (read the test): `tests/test_budget.py::test_whole_package_load_at_most_32_kib` sums `SKILL.md` and `references/*.md` and nothing outside the package.
- **Verified** (builder-run 2026-11-27): a test that fails when the instructions name a skill no budget test counts failed against the first commit's text and passes after the reference was removed.
- **Judgment:** any skill with a byte budget and a named dependency can have the same gap, because a size test written for the package sees only the package.
- **Open question:** whether a host loads a named skill in full every time. Not measured. A live run that logs file reads would settle it.

## What to do differently

When a skill's instructions tell the agent to load another skill:

- Count that skill's file in a budget test, as the audit-lane test does for the auditor skill, or
- State the few rules needed in the package and point at data (records, a template) instead of at the other skill.

Either way, add a test that fails when the instructions name a skill that no budget test counts.

## Limits and contrary evidence

This applies to packages that declare a size budget. Restating rules instead of loading the other skill means the two can drift; decision 0021 records that cost. A package's budget covers its own instructions and the skills it names, not the host repository's records: filing a lesson in this repository still reads the lesson template (789 bytes) and the index page, `knowledge/README.md` (about 3.6 KB).
