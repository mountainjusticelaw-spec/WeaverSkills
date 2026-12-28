# Inspection record — api-and-interface-design

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/agent-skills
- **Path in upstream repository:** `skills/api-and-interface-design`
- **Revision inspected (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Hyrum's Law, one-version rule, contract first, consistent errors, validate at boundaries, additive change, naming, idempotency-key implementation, REST patterns, TypeScript interface patterns, Common Rationalizations, red flags, verification. |
| LICENSE | yes | MIT, upstream repository root. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. No references, scripts, assets or agent files.

Also checked (not imported): upstream file list for plugin manifests, hooks, slash commands and the `using-agent-skills` meta-skill; none is referenced. Upstream `evals/cases/api-and-interface-design.json` and fixture were not read or imported.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root).
- Copyright notice: "Copyright (c) 2025 Addy Osmani".
- Third-party text inside the package whose license may differ: none found. Hyrum's Law is quoted as a short well-known maxim.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: none to load the skill.
- Optional (when applied): TypeScript; a schema validator (zod-style `safeParse` in examples); a datastore with unique constraints for idempotency keys.
- Network access, credentials, host features: none.
- Sibling skills referenced: `deprecation-and-migration` (present at `skills/data/deprecation-and-migration`; referenced by plain name, resolves).
- Collection dependencies: none.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No scripts in the package. | n/a | n/a |

Scripts were not executed during inspection.

## Supplemental research claims checked

- "Anti-rationalization tables": present, as `## Common Rationalizations` (10 rows).
- "80/15/5"-style quotas: not present.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none found) | No approval requirements, subagent mandates, destructive steps, remote fetching, installs or production access. No relative file links. | n/a |

Note for users: guidance and examples are REST/TypeScript-centric (camelCase fields, UPPER_SNAKE enums); naming conventions are defaults, and an existing project convention should take precedence.

## Host compatibility

- Frontmatter: `name`, `description` only; no `<` or `>` in description.
- Claude Code and OpenAI Codex: host-neutral text, no tool names, slash commands, hooks, or `agents/openai.yaml`.

## Conclusion

Retain as-is. No broken paths, no conflicts, the only sibling reference resolves within this repository.

## Re-review 2026-12-24 (daily review)

Upstream `HEAD` `702dac3` (2026-12-22) changes the package once since `8bfcc1f`: `6ac6338`, which records a declined charge in the idempotency example. Taken, with the firm's tenant-scoped key (CHANGES.md #3). Two catalog limitations from the 2026-12-10 audit are answered with a paragraph each: RFC 9457 Problem Details and cursor pagination (CHANGES.md #4, #5). The idempotency draft is still an Internet-Draft (`-09`, 2026-11-21, WG Document; datatracker history read through a fetch agent); its text on 409 and 422 was not re-read. Record: [reviews/daily/2026-12-24.md](../../../reviews/daily/2026-12-24.md).
