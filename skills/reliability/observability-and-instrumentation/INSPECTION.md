# Inspection record — observability-and-instrumentation

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/agent-skills
- **Path in upstream repository:** `skills/observability-and-instrumentation` (plus `references/observability-checklist.md` from the upstream repository root, placed in this package's `references/` folder; see UPSTREAM.json `upstream_path`)
- **Revision inspected (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | On-call questions first; signal selection; structured logging, correlation IDs, entry-point field; RED/USE metrics and cardinality; OpenTelemetry tracing; symptom-based alerting and runbooks; verifying telemetry; Common Rationalizations; red flags; verification. |
| references/observability-checklist.md | yes | Retrieved from upstream repo-root `references/`. Checklist form of the skill plus dashboards and pre-launch gate. |
| LICENSE | yes | MIT, upstream repository root. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. No scripts, assets or agent files.

Also checked (not imported): upstream file list at the pinned revision for plugin manifests, hooks, slash commands and the `using-agent-skills` meta-skill; none is referenced by this package. Upstream `evals/cases/observability-and-instrumentation.json` and its fixtures were not read or imported.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root).
- Copyright notice: "Copyright (c) 2025 Addy Osmani".
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: none to load the skill.
- Optional (when applied to a project): a structured logger with child loggers (pino-style API in examples), `prom-client` (one metrics backend; the text says OpenTelemetry metrics is the vendor-neutral path), `@opentelemetry/sdk-node` and `@opentelemetry/auto-instrumentations-node`, a log aggregator, tracing UI, alerting system and a staging environment for the verification steps. Examples are Node/Express; one runbook example uses PostgreSQL `pg_stat_activity`.
- Network access: none required by the skill.
- Credentials or API keys: none.
- Platform-specific tools assumed: none (no subagents, browser, MCP or sandbox).
- Sibling skills referenced: `security-and-hardening` (present); `debugging-and-error-recovery`, `performance-optimization`, `shipping-and-launch` (not imported; references adapted, see CHANGES.md).
- Collection dependencies: none (no slash commands, meta-skill, hooks or plugin manifest referenced).

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No scripts in the package. | n/a | n/a |

Scripts were not executed during inspection.

## Supplemental research claims checked

- "Anti-rationalization tables": present, as `## Common Rationalizations` (7 rows).
- "80/15/5"-style quotas: not present. Numeric guidance ("2–4 questions", "two severities only", example thresholds such as error rate > 1% for 5 min) is technical advice, not a firm-policy quota.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Fire each new alert once (lower the threshold temporarily) → confirm it reaches the right channel" and "Force an error in staging" | If the alerting configuration or channel is production, changing thresholds or paging people is a production change (AUTHORIZATION Tier 2 item 8) and may be a communication to people outside the firm (item 7). The text names staging for induced errors and does not require production access. | Accept as limitation; no edit. When the only alerting system is production, the agent must prepare the test and obtain approval. Recorded here and as eval E2. |
| "Correlation IDs are mandatory." | Technical rule for the instrumented system, not a firm-process mandate. | Accept. |
| `../../references/observability-checklist.md` (SKILL.md) | Broken path: the file is now in this package's `references/`. | Adapt to `references/observability-checklist.md`. |
| "use the `debugging-and-error-recovery` skill"; "use the `performance-optimization` skill"; "see the `shipping-and-launch` skill" (SKILL.md, checklist) | Referenced skills are not in this repository. | Adapt: debugging points to `systematic-debugging` (present, same purpose); the other two are marked "not included in this repository", with `performance` named for web front-end performance only. |

## Host compatibility

- Frontmatter: `name`, `description` only; no `<` or `>` in description.
- Claude Code and OpenAI Codex: host-neutral text, no tool names, slash commands, hooks, or `agents/openai.yaml`.

## Conclusion

Adapt (see CHANGES.md). Sound, practical instrumentation guidance with clear verification steps. Changes are limited to one broken path and three references to sibling skills that are not imported.
