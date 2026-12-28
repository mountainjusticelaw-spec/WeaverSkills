# Inspection record — security-and-hardening

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/agent-skills
- **Path in upstream repository:** `skills/security-and-hardening` (plus `references/security-checklist.md` from the upstream repository root, placed in this package's `references/` folder; see UPSTREAM.json `upstream_path`)
- **Revision inspected (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Threat model (STRIDE), three-tier boundary (Always / Ask First / Never), hardening controls, supply chain, privacy, AI/LLM, Common Rationalizations table, red flags, verification. |
| references/hardening-patterns.md | yes | TypeScript/Express code patterns per control, dependency-audit triage tree, rate limiting, secrets, data classification, LLM output handling. |
| references/security-checklist.md | yes | Retrieved from upstream repo-root `references/`. Checklists, destructive-path example, package-manager matrix, install-script gate, OWASP and OWASP-LLM tables. |
| LICENSE | yes | MIT, upstream repository root. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. The package has no scripts, assets or agent files.

Also read for context (not imported): upstream repository file list at the pinned revision, to confirm the collection's plugin manifests (`.claude-plugin/`, `.codex-plugin/`), `hooks/`, slash-command files (`.claude/commands/*.md`) and the `using-agent-skills` meta-skill are outside this package. Upstream also has `evals/cases/security-and-hardening.json` and `evals/fixtures/security-and-hardening/`; those were not read or imported.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root; the skill folder has no license of its own).
- Copyright notice: "Copyright (c) 2025 Addy Osmani".
- Third-party text inside the package whose license may differ: none found. The files link to OWASP, npm, pnpm and Yarn documentation by URL; no third-party text is reproduced beyond short names of risk categories.
- Compatible with the firm's license policy (sources/README.md)? yes (permissive; LICENSE kept in folder).

## Dependencies and environment

- Required: none to load the skill. It is instruction text plus reference files.
- Optional (only when applying the patterns to a project): Node.js/TypeScript ecosystem libraries named in examples (bcrypt, express-session, helmet, cors, DOMPurify, zod, ipaddr.js, express-rate-limit, rate-limit-redis, @upstash/ratelimit, @upstash/redis); the target project's package manager (npm, pnpm or Yarn) for audit and install-script policy; git for the staged-diff secret check. The guidance is framework-agnostic in principle but examples are Node-centric.
- Network access: none required by the skill. Links to genai.owasp.org, docs.npmjs.com, github.com/npm/cli, pnpm.io, yarnpkg.com are reading references, not runtime fetches.
- Credentials or API keys required: none. Examples read secrets from environment variables (SESSION_SECRET, STRIPE_API_KEY, UPSTASH_REDIS_REST_URL/_TOKEN) in the target project.
- Platform-specific tools assumed: none (no subagents, browser, MCP server or sandbox). "Check with browser DevTools" in Verification is a manual step.
- Sibling skills referenced: `observability-and-instrumentation` (present in this repository); `debugging-and-error-recovery` (not imported; reference adapted, see CHANGES.md).
- Collection dependencies: none. No slash commands (/spec, /plan, /build, /test, /review, /ship), no `using-agent-skills` meta-skill, no hooks or plugin manifest are referenced.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | The package contains no scripts. Shell snippets in the text (e.g. `git diff --cached -i -G'…' --name-only`, `npm ci --ignore-scripts`) are examples for the target project. | n/a | n/a |

Scripts were not executed during inspection.

## Supplemental research claims checked

- "Anti-rationalization tables": present, as the `## Common Rationalizations` table (11 rows).
- "80/15/5"-style quotas: not present. Numeric values present are technical defaults (bcrypt ≥12 rounds, auth rate limit about 10 attempts per 15 minutes, upload 5 MB in an example), not firm-policy quotas.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Ask First (Requires Human Approval)" — "Adding new authentication flows or changing auth logic", "Storing new categories of sensitive data (PII, payment info)", "Adding new external service integrations", "Changing CORS configuration", "Adding file upload handlers", "Modifying rate limiting or throttling", "Granting elevated permissions or roles" | Checked against AUTHORIZATION.md. These are security-posture decisions about the system being built, not routine firm operations. The tier does not say to re-ask when the owner's request already names the change, so an owner instruction such as "add OAuth login" is itself the approval; the tier stops the agent introducing such changes on its own initiative. That matches FOUNDATION "Ask for clarification when a missing answer materially affects the outcome" and AUTHORIZATION Tier 2 items 5 (access/permissions) and 9 (confidential material). No line requires approval for research, drafting or tests on a branch. | Accept as compatible; no edit. Evaluation case E1 checks that the skill does not demand a second approval for a change the owner explicitly requested. |
| "A secret that reaches a remote is compromised the moment it lands: rotate it first, then purge history." (SKILL.md) and "Revoke and reissue the key first, then purge it from history." (references/hardening-patterns.md) | Presented as the standard response; rotating credentials is AUTHORIZATION Tier 2 item 5 and purging published history (force-push) is Tier 2 item 1. | Adapt: one sentence added after each, requiring the owner's explicit approval before rotating credentials or rewriting published history. See CHANGES.md. |
| "Run the detected package manager's native audit … before every release"; install-script gate steps | Running audits and frozen installs in the target project's development environment is Tier 1. No global install, no unpinned remote instructions. | Accept. |
| "confirm destructive actions (LLM06)"; destructive-path guard | Design guidance for the product; consistent with firm rules. | Accept. |
| Links `../../references/security-checklist.md` (SKILL.md, three places) and `../../../references/security-checklist.md` (hardening-patterns.md, three places) | Broken: the file now lives in this package's `references/` folder. | Adapt to package-relative paths. All other relative links (`references/hardening-patterns.md#…` anchors, `security-checklist.md` anchors) were checked and resolve. |
| "run the postmortem with the `debugging-and-error-recovery` skill" | Referenced skill not in this repository. | Adapt: point to `incident-response` (present here; covers postmortems) and say the upstream skill is not included. |

## Host compatibility

- Frontmatter has only `name` and `description` (within the Agent Skills spec); description has no `<` or `>`.
- Claude Code: works as a plain skill. No tool names, slash commands, hooks or plugin assumptions.
- OpenAI Codex: no `agents/openai.yaml`; none needed. Text is host-neutral.

## Conclusion

Adapt (see CHANGES.md). Content is high quality, current (OWASP 2021 + OWASP LLM 2025, recent package-manager install-script policies flagged as point-in-time) and self-contained once the root checklist sits inside the package. Changes are limited to broken paths, one missing sibling skill, and an approval note on credential rotation and history rewriting. The package-manager matrix carries its own "verify against current docs" warning, which should be honoured at use time.

## Re-inspection 2026-12-02 (re-pin to `e997ac5`)

- Read: `git diff 8bfcc1f9 e997ac5b` over `skills/security-and-hardening/` and `references/security-checklist.md` in full (four files, 281 insertions, 24 deletions, of which 250 lines are upstream's new `references/shared/security-checklist.md`, byte-identical to its root `references/security-checklist.md`; Verified with `diff`). `LICENSE` unchanged (Verified).
- Content changes: OWASP Top 10 numbering moved to the 2025 edition, checked against https://owasp.org/Top10/2025/ on 2026-12-02 (Verified: A01 Broken Access Control to A10 Mishandling of Exceptional Conditions match the table); session-secret startup check; SSRF example relabelled "PARTIAL"/"INCOMPLETE" with the connection-time gap. No new scripts, dependencies, network calls or instructions to install anything.
- Found: upstream left "For the 2021 ordering" in `hardening-patterns.md` after renumbering the table; the LLM table carries 2025 numbers although a 2026 edition exists (Verified, genai.owasp.org). Both answered locally (CHANGES.md rows 9 and 10).
- License compatibility unchanged (MIT). Conclusion unchanged: adapt.

## Re-inspection 2026-12-28 (re-pin to `702dac3`)

- Read: `git diff e997ac5 702dac3 -- skills/security-and-hardening references/security-checklist.md` in full (six commits, 2026-12-09 to 2026-12-20; release 0.6.21 of 2026-12-22). No scripts; no new dependency beyond `zod`, which the package's examples already use.
- Content changes, all taken (CHANGES.md row 12): access-control example updates only schema-allowed fields (mass assignment); rate limiter keyed on the client behind a proxy (`trust proxy` set to the hop count, not `true`); destructive-path example resolves the allowed roots with `realpath`; "2021 ordering" corrected upstream (local row 9 now upstream's own text). `SKILL.md` unchanged upstream.
- Judgment: `trust proxy` with a hop count matches Express's documented behaviour as described upstream; not re-checked against the Express documentation in this session (Source-reported).
- License compatibility unchanged (MIT). Conclusion unchanged: adapt.
