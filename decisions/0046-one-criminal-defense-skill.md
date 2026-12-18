# 0046 — One Georgia criminal defense skill

- **Status:** accepted
- **Date:** 2026-12-18
- **Decided by:** owner in the December 18 GitHub consolidation conversation. “consolidate all into elite and remove others” followed by “Yes, merge the tested changes into main” in response to the question about the affected repositories and preservation of history and software.
- **Engagement:** firm-wide

## Context

[Decision 0045](0045-criminal-defense-four-layer-structure.md) established the structure. Co-Counsel and the original Cursor package still had separate entry points.

## Decision

Use [Georgia Criminal Defense Elite](../skills/legal/georgia-criminal-defense-elite/SKILL.md) in WeaverSkills as the single general criminal defense skill. Consolidate the distinct resources and retire the competing GitHub entries. Merge the tested changes in WeaverSkills and the original Georgia Criminal Defense Elite repository.

## Alternatives considered

Keeping multiple generalist skills would leave conflicting verification and deadline practices. Deleting the repositories would also remove applications, tests and design work.

## Consequences

The implementation removes three duplicate entry files per repository, including the obsolete pointer. Reference material and tested runtime code remain. Specialist workflows retain their own scope. This decision does not authorize an installation, third-party account changes, release or deployment. Evaluating the legal work remains a separate task.

## Evidence

[Change record](../skills/legal/georgia-criminal-defense-elite/CHANGES.md), [archive](../imported/repos/georgia-criminal-defense-elite/README.md) and [source before retirement](https://github.com/mountainjusticelaw-spec/georgia-criminal-defense-elite/tree/3e45bcf556e64debc79f61fb3a3f53876277b0b5).

Revert the retirement merge in the original repository first, then revert the WeaverSkills consolidation merge if restoration is needed. Preserve later edits during any revert.
