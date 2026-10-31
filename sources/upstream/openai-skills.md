# Upstream record: openai/skills

- **URL:** https://github.com/openai/skills
- **Revision examined:** `49f948faa9258a0c61caceaf225e179651397431` (branch `main`, commit date 2026-06-23)
- **Examined:** 2026-10-31, shallow clone, read-only, no scripts run
- **Status:** the README states "This repository is deprecated" and points to https://github.com/openai/plugins and OpenAI's Codex "Build plugins" guide. The successor was **not** examined.
- **Root license:** none. The README says each skill's license is the `LICENSE.txt` in its own folder.
- **Structure:** `skills/.system/` (5 skills), `skills/.curated/` (39 skills). The README mentions `.experimental/`; it is absent at this revision.
- **Codex-specific packaging:** skills may carry `agents/openai.yaml` alongside `SKILL.md`.

## Skills examined

C-012 to C-014 in [the register](../candidates.md).

## Relevance

Shows that Codex consumes the same `SKILL.md` format (name, description frontmatter) with optional Codex metadata. Our skills stay platform-neutral; Codex-specific metadata can be added at packaging time if needed. Before relying on any Codex detail, examine the successor repository and current Codex documentation.
