# Handoff — Foundation setup and first skills

- **Status:** closed (2026-10-31: resumed by the same Claude session for the researched-skills import; superseded by handoffs/2026-10-31-researched-skills-import.md)
- **From → to:** Claude cloud session → owner (review), then ChatGPT/Codex or a later Claude session (evaluation)
- **Date:** 2026-10-31

## Engagement and objective

Firm-wide. Establish the WeaverSkills operating foundation and the Skill Division's first skills, on top of the bootstrap already on `main` (merge commit `030657d`).

## Scope

Foundation documents, records and templates, candidate register, seven firm-built skills, validator spec checks. Out of scope: merging, releases, Dropbox writes, Supabase resources, installing skills anywhere.

## Requirements and established decisions

- Decision 0001 (accepted): structure, GitHub authority, staged storage.
- Decision 0002 (proposed): task files, session branches, candidate register, spec-based frontmatter checks, categories, status of firm-built drafts.

## Relevant sources and context

- sources/candidates.md and sources/upstream/: 14 candidates from four repositories, pinned to full SHAs; at most "examined".
- foundation/INTEGRATIONS.md: Dropbox and Supabase observations (read-only) and requirements.

## Locations

- Repository: https://github.com/mountainjusticelaw-spec/WeaverSkills
- Branch: `claude/weaverskills-foundation-byneh5`
- Revision: the head of that branch when the draft PR was opened (this handoff is part of that commit; see the PR for the SHA)
- Artifacts: all files listed in the PR

## Work completed and supporting evidence

- `python3 scripts/validate.py`: OK. `python3 -m unittest discover -s scripts -p "test_*.py"`: 21 tests OK (3 new for frontmatter spec rules).
- Separate structural check with a YAML parser over all seven skills: allowed keys only, name pattern and length, name equals folder, description 581-767 characters with no angle brackets, every reference file linked, no links outside the skill folder. All passed.
- Upstream candidates: examined from shallow clones; SHAs, license files, deprecation notice, and spec limits verified by the lead agent. No upstream script was executed. (An attempt to run Anthropic's `quick_validate.py` as a second check was blocked by the session's permission policy; the equivalent checks above were run instead.)
- **Not done:** no skill evaluation runs. No Codex session has opened the repository.

## Open questions and blockers

1. Which Dropbox folder is the "existing AI skills folder"? (owner; B-002)
2. Accept decision 0002 items as proposed, especially initial skills at `structurally-checked` rather than `drafted`? (owner)
3. Claude cloud environment setup script fails at session start (owner; B-004).

## Expected next output

Evaluation results for the seven skills (B-003), recorded in each `evals/results.md`, with catalog statuses updated accordingly.

## Acceptance criteria

- Each skill's critical cases run on a named platform and model, judged by the owner or an agent that did not build the skill.
- Every critical case passes, or the skill stays below `evaluated` with failures recorded.
- Validator and tests pass after the updates.

## Dependencies and responsibility

- Owner: review and merge (Tier 2), Dropbox folder, setup script, branch protection.
- Codex is a good independent judge for B-003, since Claude built the skills.

## Applicable authorization

No Tier 2 approvals were given or used. The work stayed Tier 1: branch commits, a draft PR, read-only inspection of connected Dropbox and Supabase accounts.
