# Lesson: A skill folder's license can differ from the repository's

- **Date:** 2026-10-31
- **Scope:** general (skill discovery, licensing)
- **Status:** verified (observed directly in two repositories)
- **Source:** sources/upstream/anthropics-skills.md, sources/upstream/openai-skills.md

## What happened

Two major skill repositories have no root license file. Their skills carry individual `LICENSE.txt` files, and at least one skill folder (anthropics/skills `doc-coauthoring` at `ca45fc4...`) has no license at all, while siblings are Apache-2.0.

## Evidence

- Verified: license files listed and their first lines read from shallow clones at the pinned revisions.

## What to do differently

Record the license per skill folder, never per repository. A folder with no license is not retrieved; link to it and write our own.

## Limits and contrary evidence

Repositories may add licenses later; re-check at the revision being retrieved.
