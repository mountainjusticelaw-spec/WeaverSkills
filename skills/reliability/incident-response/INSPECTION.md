# Inspection record — incident-response

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/anthropics/knowledge-work-plugins
- **Path in upstream repository:** engineering/skills/incident-response
- **Revision inspected (full SHA):** 2574e29377c7173d0cecffef29a6ecbd7f8ccb5d
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection sub-agent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Four phases (triage, communicate, mitigate, postmortem), SEV1–4 table, status-update and postmortem templates, connector hooks |
| LICENSE | yes (identified as the unmodified Apache License 2.0 text) | Repository-root license |
| UPSTREAM.json | yes | Provenance record |

Also read in the upstream clone (not in the package): `engineering/CONNECTORS.md` (in full), `engineering/.mcp.json` (in full), `engineering/.claude-plugin/plugin.json` (in full), `engineering/README.md` (first 60 lines).

Files present but not read, and why: none.

## License

- Governing license file and exact name: repository-root `LICENSE`, Apache License, Version 2.0. `engineering/` has no license file of its own; the root license governs.
- Copyright notice: none in the license file; plugin author "Anthropic" per `engineering/.claude-plugin/plugin.json`. No NOTICE file.
- Third-party text inside the package whose license may differ: none.
- Compatible with the firm's license policy (sources/README.md)? yes. Modified file carries the Apache-2.0 change notice; see CHANGES.md.

## Dependencies and environment

- Required: none. Works standalone from what the user provides.
- Optional connectors (`~~` placeholders, defined in the plugin-level `CONNECTORS.md`, not imported): `~~monitoring` (upstream default Datadog), `~~incident management` (PagerDuty; Opsgenie etc.), `~~chat` (Slack; Teams). The plugin's `.mcp.json` pre-configures remote MCP servers (Slack with an OAuth client id, PagerDuty, Datadog, and others); none of that is part of this package.
- Without connectors: the skill drafts status updates, timelines and postmortems from user input; connector steps are skipped (now stated in SKILL.md).
- Sibling skills: none referenced.
- Network / credentials: only through whatever MCP connectors the host has; none required.
- Host features: Claude Code slash-command form `/incident-response $ARGUMENTS` with modes `new`, `update`, `postmortem`.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | — | — | — |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| `argument-hint: "<incident description or alert>"` (top-level frontmatter) | Outside the Agent Skills spec. | Adapt: moved under `metadata:` as a string. |
| "see CONNECTORS.md" (relative link `../../CONNECTORS.md`) | Link to a plugin-level file outside the package (broken here). | Adapt: replaced with plain text explaining `~~` placeholders and the no-connector behaviour. Re-retrieving CONNECTORS.md is not recommended: it describes the upstream plugin's `.mcp.json`, which is not imported. |
| "Create or update incident in PagerDuty/Opsgenie", "Page on-call responders", "Post status updates to incident channel", "Create war room channel", "Draft customer communication" | Communication that leaves the firm is Tier 2 (AUTHORIZATION.md #7) when the incident belongs to a client or third party. | Adapt: added "Authority Boundaries" — draft first; send/post/page only with explicit approval naming the action. Drafting stays Tier 1. |
| "Phase 3: MITIGATE ✓ Document mitigation steps taken" | Skill does not itself instruct production changes, but does not say it must not. Production writes are Tier 2 (#8). | Adapt: boundary states the skill documents mitigation by people with access and takes no production action without explicit approval. |
| Severity table with response times ("Immediate", "Within 15 min", ...) | Generic numbers could be mistaken for the client's or firm's policy. | Adapt (one line): labelled as generic examples; use the organization's own policy. |
| Incident data generally | May contain confidential client material (Tier 2 #9). | Adapt (one line): keep it out of repositories and shared reports. |

## Host compatibility

- Claude Code: slash-command usage block (`/incident-response $ARGUMENTS`) and `metadata.argument-hint` (now nested under `metadata`; Claude Code may no longer display the hint — cosmetic, not verified).
- OpenAI Codex: no `agents/openai.yaml`; skill invoked by description or `$incident-response`; `$ARGUMENTS` substitution is Claude-Code-specific and is simply ignored text in Codex.
- Connectors are MCP-based; on hosts without them the skill operates standalone.

## Conclusion

Adapt (see CHANGES.md). The workflow and templates are practical and generic. Changes fix the frontmatter and the broken link, and add a short authority section so the skill never implies production write access or unapproved external communication.

## Addendum 2026-12-23: text appended to the upstream LICENSE (B-139)

Read today in full (`LICENSE`, 212 lines, sha256 `a6946284…` as pinned). After "END OF TERMS AND CONDITIONS" and the standard appendix, the file ends with eight lines that are not part of the Apache License: "Syntax-file, code seperations,code vault integeted with css definition. Pre-recordec, pre-tested, elements to capture elements into Packeted-User-Relations …". They came from upstream commit `d6c8015c2ff928e707a8119083d19be244a05215` (2026-04-28, "Update LICENSE with syntax-file and code integration (#193)", author Aromal A) and are still present at upstream `HEAD` `cda82fc` (2026-12-18). Plain ASCII; the hidden-text scanner was run on the package (result in the 2026-12-23 daily review).

- Effect on the license (Judgment): none. The terms end at "END OF TERMS AND CONDITIONS"; the added lines grant or restrict nothing and are not instructions to an agent. The package is still Apache-2.0.
- Handling: the file stays byte-identical to upstream, because `UPSTREAM.json` pins its hash and a license copy should not be edited. Reporting it upstream would be a message on a third-party repository; the daily review does not send one, and whether to report is left in B-139.
