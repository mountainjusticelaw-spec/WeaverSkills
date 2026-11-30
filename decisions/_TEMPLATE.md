# NNNN — <decision title>

File as `decisions/NNNN-<short-topic>.md`, numbering sequentially. Do not edit a decided record's substance; supersede it with a new record and link both ways.

- **Status:** proposed | accepted | implemented convention | superseded by NNNN
- **Date:**
- **Decided by:** (owner, citing the owner's explicit statement; or the agent, for an implemented convention within Tier 1. An install approval needs the line to start with `owner`.)

"Accepted" requires a cited owner statement (message, PR review, or comment naming the decision). Merging a PR incorporates its files into `main` but is not by itself owner acceptance of the policies in them (decision 0003).
- **Engagement:** (firm-wide, or engagement name)
- **Install approval:** (only for a decision that approves installing skills in a consuming project, Tier 2 item 3. Replace this whole line with `project=<project name>; root=<folder>; skills=<skill-a>, <skill-b>`, one line per project, exact catalog names. `root` is the name of the folder that holds the `.claude` (or `.agents`, `.codex`, `.cursor`) folder being installed into; use `scope=user` in place of `root=<folder>` for a folder every project on the machine loads (`~/.claude/skills`, `/etc/codex/skills`). Keep this line, Status and Decided by above the first `##` heading and outside code blocks and comments: `scripts/export_skills.py` reads only the header, so a skill or project named anywhere else in a record is context, not an approval. Delete the line otherwise.)
- **Supervised install:** (only for a decision that approves supervised use of a high-risk skill without evaluation, foundation/AUTHORIZATION.md "Risk classes" (c). Replace this whole line with `skills=<skill-a>, <skill-b>; version=<catalog version>; projects=<project-a>, <project-b>`. The catalog entry's `supervised_install` must name this record, and `scripts/validate.py` accepts it only when this header line names the skill, its current catalog version and every project in its `installed_in`; a new version needs a new grant. Same header rules as above. Delete the line otherwise.)

## Context

## Decision

## Alternatives considered

## Consequences

## Evidence
