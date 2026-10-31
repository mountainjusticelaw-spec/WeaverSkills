# Inspection record — greenfield-migration

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/bikundo/greenfield-migration-skill
- **Path in upstream repository:** `.` (the whole repository is the package; `.gitignore` excluded)
- **Revision inspected (full SHA):** cf89717b82fba07bf67dc3bc53c05ca2cbdbfe08
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, `claude-opus-5-5`), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Frontmatter: `name`, `description` only (spec-compliant; description 915 characters, no `<`/`>`). Eight phases (0–7), output layout, partial-use rules. Adapted (see CHANGES.md). |
| references/strategy-and-assessment.md | yes | Strategy table, assessment checklist, gap analysis, success criteria, risk register, estimating. |
| references/data-migration.md | yes | Sync strategies, script rules, transform pitfalls, money/ledgers, reconciliation, rehearsal. |
| references/mobile-apps.md | yes | Store identifiers, on-device storage, bound identifiers, old versions, store rollout, OTA. |
| assets/agents-template.md | yes | Template for an `AGENTS.md` written into the target repository. |
| assets/inventory-template.md | yes | Behaviour inventory tables. |
| assets/runbook-template.md | yes | Cutover runbook with go/no-go checkpoint and rollback. |
| README.md | yes | **Repository documentation / installation material, not skill instructions.** Describes outputs, install commands, usage and layout. Not referenced by SKILL.md. |
| LICENSE | yes | MIT. |
| UPSTREAM.json | yes | Provenance and hashes (retrieval metadata). |

Files present but not read, and why: none. Upstream `.gitignore` (ignores `.DS_Store`, `*.skill`) was excluded at retrieval; read for completeness, no effect on the skill.

## License

- Governing license file and exact name: `LICENSE`, MIT License.
- Copyright notice: `Copyright (c) 2026 Peter Bikundo`.
- Third-party text inside the package whose license may differ: none identified.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- **Required:** none. The skill is Markdown guidance that produces Markdown planning files.
- **Optional:** read access to the old system's code, traffic, logs and usage data ("Where you have access to traffic, logs or usage data, read those too"); subagents for a parallel inventory sweep, with an explicit fallback ("if your environment supports subagents; otherwise work through the table top to bottom") — no independence claim; a ticket tracker ("offer to break the phases into tickets in whatever tracker the team uses") — an offer only. Mobile reference names store tooling (Play App Signing, APNs/FCM, Expo EAS Update, CodePush) as context, not as dependencies.
- Network access: none at runtime. README links to GitHub and Anthropic docs.
- Credentials or API keys: none required. The skill tells the planner to inventory credentials and rotate them at cutover ("Provider and API credentials get rotated on cutover, not copied"; "Never migrate secrets in plaintext").
- Host features: none required.
- Sibling skills: none referenced. All internal links (`references/…`, `assets/…`) resolve inside the package.
- Files written by the skill (when followed): `docs/migration/<short-name>/README.md`, `00-brief.md` … `07-decommission.md`, and an `AGENTS.md` at the target repository root (or extension of existing `AGENTS.md`/`CLAUDE.md`/`CONTRIBUTING.md`).

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | The package contains no scripts. | — | — |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Production cutover and approval

The skill is a **planning** skill: "The output is a plan the team can execute and check off". It does not instruct the agent to perform cutover, deploy, or write to production itself. Human approval points it already has: Phase 0 records "who signs off on go/no-go"; working principle "Anything that changes money handling, data ownership, security or the order of work is the user's call"; Phase 6 requires "An explicit go/no-go checkpoint before the point of no return" and "Name the one person who calls it"; the runbook template has "Decision recorded by <owner> at <time>: GO / NO-GO"; Phase 4 "Never force a mass reset without a recorded decision". This is compatible with AUTHORIZATION.md Tier 2 #8. Not stated upstream: that an agent must not itself execute those production steps, and that production snapshots used for rehearsal (Phase 3, data-migration §6) may be confidential client material (Tier 2 #9). Added as an explicit note (CHANGES.md #1).

Decommission (Phase 7) lists removals (credentials, DNS, scheduled jobs, billing, app listings) as checklist items for the team after a stabilisation period and read-only retention — presented as planned, owned actions, not routine agent steps. Accepted.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Record these standards in an `AGENTS.md` … This file is a required output of every migration … If the repository already has an `AGENTS.md`, `CLAUDE.md` or `CONTRIBUTING.md`, extend it … a later agent must not relax a rule because it is inconvenient for its task." (with "No inline comments. Use doc blocks. Never write a comment inside a function body…") | FOUNDATION.md: third-party recommendations are candidates — "Do not silently convert them into settled requirements"; "Inspect the existing environment and conventions before changing it"; one engagement's preferences must not become defaults. The skill would write its own coding standards into a repository's instruction files as durable, non-relaxable rules without an owner decision. | Adapt: note added that the standards and `AGENTS.md` rules are proposals for the decision owner to adopt; existing conventions/instruction files are kept unless the owner decides; decision recorded (CHANGES.md #1). |
| "Scripts are idempotent and re-runnable, run first against a production snapshot"; "Run the full migration against a recent production snapshot (handled under the same data-protection rules as production)." | Production snapshots may contain confidential client material (Tier 2 #9). Upstream does state data-protection handling. | Adapt (same note): handling production snapshots with client data, executing production cutover, or writing production data requires explicit owner approval. |
| README.md: `git clone https://github.com/bikundo/greenfield-migration-skill ~/.claude/skills/greenfield-migration` ("personal, available in every project"); "install the `.skill` file from the latest release" | Global installation into every project; unpinned release. Installation is Tier 2. | Accept: README is repository documentation, not loaded as skill instructions. Do not follow its install instructions; installation follows the catalog and Tier 2 approval. Kept for attribution/context. |
| "rewrites routinely run 1.5–2x the first estimate" (SKILL.md) | Unsourced estimate stated as fact (reference file calls it "A common rule of thumb"). | Accept as limitation; treat as a rule of thumb. |

## Internal consistency notes

- Dispositions: SKILL.md and the inventory template use five (`keep`, `change`, `improve`, `add`, `drop`, plus `?`). `references/strategy-and-assessment.md` §4 "Project" success criterion lists only "`keep`/`change`/`drop`", and README.md says the parity file covers "each kept behaviour" while SKILL.md Phase 2 covers `keep`, `change`, `improve` and `add`. Minor drift; SKILL.md governs.
- Stabilisation timing: SKILL.md Phase 7 watches 24–72 h, daily for a week, weekly for a month, and keeps the old system read-only "typically 30–90 days"; the runbook template's post-cutover table ends at "T+14d Decision: proceed to decommission". Not contradictory (decommission is a phase, not shutdown), but the two windows should be reconciled in any plan.
- Thresholds: load testing "about 2x expected peak" is consistent between SKILL.md and the risk register. Cohort percentages (1 % → 10 % → 25 % → 50 % → 100 %) are explicitly "for example". Gate thresholds are always derived from the Phase 0 baseline — consistent.
- Nullability: data-migration.md flags "Nulls vs empty vs missing" as a transform pitfall; there is no nullable/non-nullable guidance in this package that contradicts itself. (Cross-package note: sql-pro's database-design.md advises "Avoid NULLs when possible: Use NOT NULL with defaults", which during a migration can turn missing values into real-looking defaults; this skill's guidance is the safer one for migrations.)

## Host compatibility

- Claude Code: plain SKILL.md; no tool names or slash commands. README targets Claude Code install paths.
- OpenAI Codex: no `agents/openai.yaml`; spec-compliant frontmatter. The skill writes an `AGENTS.md`, which Codex reads as project instructions — another reason the adaptation requires owner adoption before rules are written there.
- Subagent use is optional with a stated fallback.

## Conclusion

Adapt (see CHANGES.md). Every file was read in full. The content is platform-neutral and strong on reversibility, reconciliation and human go/no-go. One note was added so that its coding standards and `AGENTS.md` rules are proposals adopted by the decision owner rather than self-imposed durable rules, and so that production execution and production snapshots with client data remain owner-approved actions. README.md is retained as repository documentation, not skill instructions.
