# Upstream record: Agent Skills specification

- **URL:** https://github.com/agentskills/agentskills (published at https://agentskills.io/specification)
- **Revision examined:** `69ef37e9424c0a7ea9dd2293b559e43ec8176379` (branch `main`, commit date 2026-08-09), file `docs/specification.mdx`
- **Examined:** 2026-10-31, shallow clone, read-only
- **Licenses:** root `LICENSE` Apache-2.0; `docs/LICENSE` CC-BY-4.0 (the specification text); `skills-ref/LICENSE` Apache-2.0.

## Frontmatter rules (source-reported by the spec; the name and description limits were checked directly against the file)

| Field | Required | Constraint |
|---|---|---|
| `name` | yes | 1-64 characters; lowercase letters, digits, hyphens; no leading or trailing hyphen; no `--`; must match the parent directory name |
| `description` | yes | 1-1024 characters; says what the skill does and when to use it |
| `license` | no | License name or bundled license file name |
| `compatibility` | no | 1-500 characters; environment requirements |
| `metadata` | no | Map of string keys to string values |
| `allowed-tools` | no (experimental) | Space-separated tool list |

Body guidance: no format restrictions; keep `SKILL.md` under about 500 lines (under about 5000 tokens recommended); keep file references one level deep from `SKILL.md`.

## Validators compared (source-reported by the examiner)

- The reference validator in `skills-ref/` allows exactly the six fields above; its README calls it a demonstration.
- Anthropic's and OpenAI's `quick_validate.py` use ASCII `^[a-z0-9-]+$`, the 64/1024 limits; Anthropic's also rejects `<` and `>` in descriptions.

## How the firm applies it

`scripts/validate.py` enforces: name equals folder; name pattern and 64-character limit; description present, at most 1024 characters, no angle brackets; only the six spec fields in frontmatter; `compatibility` at most 500 characters. Attribution: constraints summarized from the Agent Skills specification (CC-BY-4.0).
