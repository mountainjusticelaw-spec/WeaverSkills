# Upstream record: anthropics/skills

- **URL:** https://github.com/anthropics/skills
- **Revision examined:** `ca45fc496a3436251f191354091d557da31c15b5` (branch `main`, commit date 2026-10-28)
- **Examined:** 2026-10-31, shallow clone, read-only, no scripts run
- **Root license:** none. The README states that many skills are Apache-2.0 open source and that the document skills (docx, pdf, pptx, xlsx) are source-available, not open source. **Each skill folder's own `LICENSE.txt` governs; a folder without one has no stated license.**
- **Spec:** `spec/agent-skills-spec.md` only points to https://agentskills.io/specification (see [agentskills-specification.md](agentskills-specification.md)).

## Skills examined

| Skill | Folder license | Register |
|---|---|---|
| `skills/skill-creator` | Apache-2.0 | [C-001](../candidates.md) |
| `skills/mcp-builder` | Apache-2.0 | [C-002](../candidates.md) |
| `skills/doc-coauthoring` | none stated | [C-003](../candidates.md) |
| `skills/webapp-testing` | Apache-2.0 | [C-004](../candidates.md) |

## Notes

- The firm's `skill-creation-improvement` draft was informed by the skill-creator guidance as loaded in a Claude session on 2026-10-31 (a synced copy whose revision was not recorded). No text was copied; ideas used are credited in that skill's references.
- Skills here change often. Re-pin to a new SHA at retrieval time and diff against this record.
