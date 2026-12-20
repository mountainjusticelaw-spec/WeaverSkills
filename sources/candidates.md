# Skill candidate register

One deduplicated register of every skill candidate named in the research inputs or found during inspection. **Imported** candidates are packages in `skills/` with a catalog entry; everything else stays outside the operational catalog with the reason recorded. Pipeline and license policy: [README.md](README.md). Executable tools and MCP servers are a separate register: [tools.md](tools.md). Proposed custom skills are backlog items B-020 to B-029 in `BACKLOG.md`.

Last updated 2026-10-31. Supersedes the first-pass register of the same date (former IDs C-001 to C-014 are kept below).

## Source inputs (codes used in the tables)

| Code | Input |
|---|---|
| M | `inputs/2026-10-31-research/skills-manifest.md` (uploaded twice, byte-identical) |
| R | `inputs/2026-10-31-research/remaining-skills-manifest.md` |
| Z | Aetherworks ZIP, `PROJECT/SKILLS_MANIFEST.md` and status files |
| T | `inputs/2026-10-31-research/text-2-enterprise-catalog-report.txt` |
| P | First-pass examination recorded in this register earlier on 2026-10-31 |
| I | Found by an inspector during this import (read-only comparison) |

Claims attributed to an input are that input's claims. "Verified" columns are what this firm checked against the repository at the pinned revision (git object lookup, license files read). Method: [inputs README](inputs/2026-10-31-research/README.md) and each package's `INSPECTION.md`.

## Verified upstream revisions

| Repo | Full SHA used | Commit date | Reported by inputs | Result |
|---|---|---|---|---|
| obra/superpowers | `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b` | 2026-10-21 | M: same | Exists; paths present |
| addyosmani/agent-skills | `8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e` | 2026-10-30 | M/R: same, "or consistent main"/"pin at install"; api-and-interface-design "around eb07f19" | Exists. `eb07f19` resolves to `eb07f19f52c2669f2364897aaa293e2aaddd7b1c`; the package is identical there and at `8bfcc1f` (git diff empty), so `8bfcc1f` was pinned |
| addyosmani/web-quality-skills | `afa8da942115f2961fdbfa80807ea0b232ff6c00` | 2026-08-24 | M/R: same | Exists |
| mattpocock/skills | `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d` | 2026-10-31 | M: same; Z: "TBD" | Exists |
| Jeffallan/claude-skills | `078a25cc5bfd8011459be7b91d004e900c1d02d3` | 2026-10-30 | M: same | Exists |
| cloudflare/security-audit-skill | `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8` | 2026-09-14 | M: same | Exists |
| bikundo/greenfield-migration-skill | `cf89717b82fba07bf67dc3bc53c05ca2cbdbfe08` | 2026-10-24 | R: same | Exists |
| anthropics/skills | `ca45fc496a3436251f191354091d557da31c15b5` | 2026-10-28 | M/R: same; Z: "ca45fc4 (noted)" | Exists |
| anthropics/knowledge-work-plugins | `2574e29377c7173d0cecffef29a6ecbd7f8ccb5d` | 2026-10-27 | Z: "TBD (inspect)" | Resolved to HEAD on 2026-10-31 |
| promptfoo/promptfoo | `5582f347bbc5359b201ce2d48c9c7fbebd8dcbd9` | 2026-10-30 | T: no revision | Resolved to HEAD on 2026-10-31 |
| getsentry/skills | `d12f250460ffd961f549dbebf7eeb0cf4afd4c2e` | 2026-10-23 | Z: "TBD" | HEAD recorded; not retrieved |
| SpecterOps/skills | `7855143c16a5f578123edf2dd61d88e6d3255945` | 2026-10-29 | Z: "TBD" | HEAD recorded; not retrieved |
| vercel-labs/agent-skills | `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62` | 2026-10-27 | T: `main` | HEAD recorded; not retrieved |
| mukul975/Anthropic-Cybersecurity-Skills | `54a798831d2266a3ca61ce68a7acb80b81160d57` | 2026-08-31 | Z: "TBD (latest main)" | HEAD recorded; 818 skill folders; not retrieved |
| openai/skills (deprecated by its owner) | `49f948faa9258a0c61caceaf225e179651397431` | 2026-06-23 | P | Recorded in first pass |

## Agent skill packages

Dispositions: **imported**, **deferred** (suitable in principle; a named step remains), **unavailable** (source or license cannot be obtained), **unsuitable** (should not be used as a package), **redundant** (another imported package covers the role).

| ID | Candidate (as named) | Sources and attributed claims | Upstream repo and path | Reported revision / license | Verified revision / license | Disposition | Reason and evidence | Package path |
|---|---|---|---|---|---|---|---|---|
| K-01 | verification-before-completion | M (adopt unchanged; MIT); P C-005 | obra/superpowers `skills/verification-before-completion` | `2ce8aa1…` / MIT | `2ce8aa1…` / MIT, root `LICENSE` (c) 2025 Jesse Vincent | imported, unchanged | Aligned with firm rule on claiming results. INSPECTION.md | `skills/engineering/verification-before-completion` |
| K-02 | systematic-debugging | M (adopt unchanged); P C-006 | obra/superpowers `skills/systematic-debugging` | `2ce8aa1…` / MIT | same / MIT | imported, adapted | Plugin-namespaced sibling names; script path. Primary debugging skill. CHANGES.md | `skills/engineering/systematic-debugging` |
| K-03 | test-driven-development (obra) | M ("delete any code written before test", "human approval for rare exceptions"); P C-008 | obra/superpowers `skills/test-driven-development` | `2ce8aa1…` / MIT | same / MIT | imported, adapted | Primary TDD skill. "Delete" scoped to code written in the current task; listed exceptions proceed without asking. CHANGES.md | `skills/engineering/test-driven-development` |
| K-04 | test-driven-development (Addy Osmani) | T (80/15/5 pyramid; adopt, critical) | addyosmani/agent-skills `skills/test-driven-development` | none / MIT | `8bfcc1f…` / MIT | redundant | Same role as K-03; contains the 80/15/5 quota the firm does not adopt; assumes Chrome DevTools MCP; links an outside reference. Its "discover the stack first" guidance is a candidate note for testing-strategy. Inspector comparison | — |
| K-05 | tdd (Matt Pocock) | Z (listed among mattpocock skills) | mattpocock/skills `skills/engineering/tdd` | — | `4ae2317…` / MIT | redundant | Requires confirming test seams with the user before any test (conflicts with standing authorization); depends on other collection skills | — |
| K-06 | code-review (Matt Pocock) | M (parallel sub-agents with fresh contexts; adopt); Z (primary candidate) | mattpocock/skills `skills/engineering/code-review` | `4ae2317…` / MIT | same / MIT (c) 2026 Matt Pocock | imported, adapted, **renamed** `two-axis-code-review` | Name collides with Claude Code's built-in `/code-review`; sub-agent split labelled not independent; sequential fallback added. CHANGES.md | `skills/engineering/two-axis-code-review` |
| K-07 | code-review (Anthropic knowledge-work-plugins) | Z ("code-review variants") | anthropics/knowledge-work-plugins `engineering/skills/code-review` | TBD | `2574e29…` / Apache-2.0 (root) | deferred | Distinct single-pass bug/security/performance review with a verdict; needs the same fixes as incident-response (CONNECTORS.md link, `argument-hint`) and a non-colliding name | — |
| K-08 | code-review-and-quality (Addy Osmani) | T (§8 "dedicated review subagent running … code-review-and-quality") | addyosmani/agent-skills `skills/code-review-and-quality` | — / MIT | `8bfcc1f…` / MIT | deferred | Distinct five-axis rubric; links repo-root references and a non-imported skill that would need retrieval. The report's mandatory maker/checker rule is not adopted | — |
| K-09 | security-and-hardening | M (adopt unchanged; Always/Ask First/Never); T (critical) | addyosmani/agent-skills `skills/security-and-hardening` (+ root `references/security-checklist.md`) | `8bfcc1f…` or "consistent main" / MIT | `8bfcc1f…` / MIT (c) 2025 Addy Osmani | imported, adapted | Root checklist retrieved into package; credential rotation and history rewrite need owner approval. CHANGES.md | `skills/security/security-and-hardening` |
| K-10 | security-audit | M (subagents required; sandbox for full mode; defer full mode) | cloudflare/security-audit-skill `skills/security-audit` | `c1c8a8c…` / MIT | same / MIT (c) 2025-2026 Cloudflare | imported, adapted | Sandbox-dependent execution and "confirmed" findings gated off; single-agent fallback labelled not independent. Supplied tests 65/65 pass. CHANGES.md | `skills/security/security-audit` |
| K-11 | architecture-designer | M (adopt unchanged) | Jeffallan/claude-skills `skills/architecture-designer` | `078a25c…` / MIT | same / MIT, copyright line names no holder | imported, adapted 2026-11-26 | Persona line reworded as a working standard; MongoDB claim and nested fence fixed; upstream moved the package to `plugin/skills/` at `c9bb262` (identical content). CHANGES.md | `skills/architecture/architecture-designer` |
| K-12 | api-and-interface-design | M ("around eb07f19"); T | addyosmani/agent-skills `skills/api-and-interface-design` | approx. / MIT | `8bfcc1f…` / MIT | imported, unchanged | Reported short hash resolved; identical package | `skills/architecture/api-and-interface-design` |
| K-13 | sql-pro | M (adopt unchanged) | Jeffallan/claude-skills `skills/sql-pro` | `078a25c…` / MIT | same / MIT | imported, adapted | EXPLAIN ANALYZE limited to non-production; several SQL accuracy issues recorded. CHANGES.md | `skills/data/sql-pro` |
| K-14 | accessibility | M (WCAG 2.2; adopt unchanged) | addyosmani/web-quality-skills `skills/accessibility` | `afa8da9…` / MIT | same / MIT (c) 2026 Addy Osmani | imported, adapted | Link to non-imported sibling removed; checklist fallback added; no compliance guarantee. CHANGES.md | `skills/web/accessibility` |
| K-15 | frontend-design | M, R (adopt unchanged) | anthropics/skills `skills/frontend-design` | `ca45fc4…` / Apache-2.0 | same / Apache-2.0 (per-folder `LICENSE.txt`) | imported, adapted 2026-11-26 | Memory hint limited to the same client's work (Apache notice added). CHANGES.md | `skills/web/frontend-design` |
| K-16 | mcp-builder | M, R, Z; P C-002 | anthropics/skills `skills/mcp-builder` | `ca45fc4…` / Apache-2.0 | same / Apache-2.0 (per-folder) | imported, adapted | Notes on unpinned npx tools, secret-store keys, billable harness; Python SDK drift recorded. CHANGES.md | `skills/integrations/mcp-builder` |
| K-17 | documentation-and-adrs | R (adopt unchanged); T | addyosmani/agent-skills `skills/documentation-and-adrs` | `8bfcc1f…` / MIT | same / MIT | imported, unchanged | Yields to existing decision-record conventions | `skills/architecture/documentation-and-adrs` |
| K-18 | observability-and-instrumentation (T table: "observability-and-telemetry") | R; T | addyosmani/agent-skills `skills/observability-and-instrumentation` (+ root `references/observability-checklist.md`) | `8bfcc1f…` / MIT | same / MIT | imported, adapted | Root checklist retrieved; sibling references fixed. CHANGES.md | `skills/reliability/observability-and-instrumentation` |
| K-19 | core-web-vitals | R | addyosmani/web-quality-skills `skills/core-web-vitals` | `afa8da9…` / MIT | same / MIT | imported, unchanged | Mutual dependency with K-20 | `skills/web/core-web-vitals` |
| K-20 | performance (web) | R ("adopt or defer in favor of core-web-vitals") | addyosmani/web-quality-skills `skills/performance` | `afa8da9…` / MIT | same / MIT | imported, adapted 2026-11-26 | Needed by K-19's links; broader web loading work. Example fixes (hero lazy-load, legacy font format, view-transition support, service worker). CHANGES.md | `skills/web/performance` |
| K-21 | greenfield-migration | R (adopt) | bikundo/greenfield-migration-skill (repository root) | `cf89717…` / MIT | same / MIT (c) 2026 Peter Bikundo | imported, adapted | AGENTS.md standards made proposals for the decision owner; production cutover needs approval. CHANGES.md | `skills/data/greenfield-migration` |
| K-22 | performance-optimization | T (adopt; LCP/INP/CLS targets) | addyosmani/agent-skills `skills/performance-optimization` (+ root `references/performance-checklist.md`) | none / MIT | `8bfcc1f…` / MIT | imported, adapted | Distinct backend/database specialist; example budgets labelled; EXPLAIN ANALYZE safeguard. CHANGES.md | `skills/engineering/performance-optimization` |
| K-23 | deprecation-and-migration | T (medium) | addyosmani/agent-skills `skills/deprecation-and-migration` | none / MIT | `8bfcc1f…` / MIT | imported, adapted | Reference to non-imported sibling marked | `skills/data/deprecation-and-migration` |
| K-24 | debugging-and-error-recovery | T (adopt, critical) | addyosmani/agent-skills `skills/debugging-and-error-recovery` | none / MIT | `8bfcc1f…` / MIT | redundant | Same loop as K-02. Its "treat error output as untrusted data" section is worth a later firm note (B-031) | — |
| K-25 | diagnosing-bugs | Z (strong candidate) | mattpocock/skills `skills/engineering/diagnosing-bugs` | TBD / MIT | `4ae2317…` / MIT | deferred | Distinct strength (tight feedback loop for hard or intermittent bugs); depends on a human-in-the-loop script template and glossary conventions; includes a temporary production instrumentation step (Tier 2). B-032 | — |
| K-26 | debug (knowledge-work-plugins) | I | anthropics/knowledge-work-plugins `engineering/skills/debug` | — | `2574e29…` / Apache-2.0 | redundant | Thin slash-command wrapper | — |
| K-27 | system-design | Z (primary for design) | anthropics/knowledge-work-plugins `engineering/skills/system-design` | TBD | `2574e29…` / Apache-2.0 | redundant | Thinner than K-11 | — |
| K-28 | architecture (knowledge-work-plugins) | Z | anthropics/knowledge-work-plugins `engineering/skills/architecture` | TBD | `2574e29…` / Apache-2.0 | redundant | ADR template covered by K-17; spec problems (`argument-hint`, outside link) | — |
| K-29 | testing-strategy | Z | anthropics/knowledge-work-plugins `engineering/skills/testing-strategy` | TBD | `2574e29…` / Apache-2.0 | imported, unchanged | Thin; recorded as limitation | `skills/engineering/testing-strategy` |
| K-30 | incident-response | Z | anthropics/knowledge-work-plugins `engineering/skills/incident-response` | TBD | `2574e29…` / Apache-2.0 | imported, adapted | Frontmatter to spec; plugin link replaced; authority boundaries for production and outward communication. CHANGES.md | `skills/reliability/incident-response` |
| K-31 | documentation (knowledge-work-plugins) | Z | anthropics/knowledge-work-plugins `engineering/skills/documentation` | TBD | `2574e29…` / Apache-2.0 | redundant | Covered by K-17 | — |
| K-32 | security-review (Sentry) | Z (excellent for application security) | getsentry/skills `skills/security-review` | TBD / "See repo" | `d12f250…` / per-folder LICENSE: reference material derived from the OWASP Cheat Sheet Series, **CC BY-SA 4.0** | deferred | Share-alike terms need an owner decision before redistribution in packages (license policy); overlaps K-09 and K-10 | — |
| K-33 | owasp-security-code-review | Z (complementary) | SpecterOps/skills `skills/owasp-security-code-review` | TBD | `7855143…` / Apache-2.0 (root) | deferred | Overlaps K-09 and K-10; references appear OWASP-derived, so their terms need checking before import | — |
| K-34 | Anthropic-Cybersecurity-Skills | Z (800+ skills; "adopt selected domains or full library") | mukul975/Anthropic-Cybersecurity-Skills `skills/` | latest main / Apache-2.0 | `54a7988…` / Apache-2.0 root, per-skill LICENSE files; 818 skill folders | deferred (collection) | Collections are not imported or enabled whole; select individual skills when an engagement needs one | — |
| K-35 | General research | Z ("custom or community") | none identified | — | — | redundant | Covered by the firm's `research-evidence-assessment` | — |
| K-36 | docx, pdf, pptx, xlsx | Z ("use as-is") | anthropics/skills `skills/{docx,pdf,pptx,xlsx}` | TBD / "source-available" | `ca45fc4…` / "© 2025 Anthropic, PBC. All rights reserved." | unsuitable (for redistribution) | Proprietary terms; not copied. Claude hosts may provide them built in | — |
| K-37 | react-best-practices | T (adopt, critical; MIT) | vercel-labs/agent-skills `skills/react-best-practices` | main / MIT | `1a2c79d…` / no license file or copyright notice; README says "MIT"; frontmatter `license: MIT`; frontmatter name `vercel-react-best-practices` differs from its folder | deferred | Owner decision needed on attribution without a license text; React is not a firm default (specialist only) | — |
| K-38 | web-design-guidelines | T (adopt; WCAG 2.1 AA guarantee) | vercel-labs/agent-skills `skills/web-design-guidelines` | main / MIT | `1a2c79d…` / no license file | unsuitable | Fetches its rules at run time from an unpinned `main` URL; no license text; the report's compliance guarantee is not adopted | — |
| K-39 | writing-guidelines | T (adopt) | vercel-labs/agent-skills `skills/writing-guidelines` | main / MIT | `1a2c79d…` / no license file | unsuitable | Same runtime fetch of unpinned rules; no license text | — |
| K-40 | Promptfoo agent skill | T (agent skill integration) | promptfoo/promptfoo `plugins/promptfoo/skills/promptfoo-evals` | — / MIT | `5582f34…` / MIT (c) Promptfoo 2025 | imported, adapted | Pinned npx version; non-imported siblings marked. CLI and MCP server are in tools.md. CHANGES.md | `skills/ai-engineering/promptfoo-evals` |
| K-41 | promptfoo-provider-setup | I | promptfoo/promptfoo `plugins/promptfoo/skills/promptfoo-provider-setup` | — | `5582f34…` / MIT; vendored js-yaml with its own LICENSE | deferred | Recommended if real HTTP targets are evaluated; three .mjs scripts and vendored js-yaml need full inspection; remote validation helper is a data-egress point. B-033 | — |
| K-42 | promptfoo-redteam-setup, promptfoo-redteam-run | I | promptfoo/promptfoo `plugins/promptfoo/skills/` | — | `5582f34…` / MIT | deferred | Adversarial scanning only when an engagement needs it | — |
| K-43 | skill-creator (Anthropic) | P C-001 | anthropics/skills `skills/skill-creator` | — | `ca45fc4…`; re-checked at `c82f95b…` 2026-12-20 / Apache-2.0 | reference only | 2026-12-20 (B-007): scripts read, not run. Ideas already in `skill-creation-improvement`; runner and viewer not adopted (trigger tester writes into the nearest `.claude/commands/`, viewer stops the process on its port, per-case layout has no critical marker or fingerprint). Optional exporter B-205. [Review](../reviews/daily/2026-12-20.md) | — |
| K-44 | doc-coauthoring | P C-003 | anthropics/skills `skills/doc-coauthoring` | — | `ca45fc4…` / none stated | unavailable | No license | — |
| K-45 | webapp-testing | P C-004 | anthropics/skills `skills/webapp-testing` | — | `ca45fc4…` / Apache-2.0 | deferred | "Run before reading source" instruction; web-app engagements only | — |
| K-46 | writing-plans | P C-007 | obra/superpowers `skills/writing-plans` | — | `2ce8aa1…` / MIT | deferred | Needs decoupling from collection skills | — |
| K-47 | brainstorming | P C-009 | obra/superpowers `skills/brainstorming` | — | `2ce8aa1…` / MIT | unsuitable (as package) | Mandatory trigger and hard gate; remote logo telemetry; covered by firm idea and opportunity skills | — |
| K-48 | writing-skills | P C-010 | obra/superpowers `skills/writing-skills` | — | `2ce8aa1…` / MIT; contains Anthropic-derived text | deferred (reference only) | Mandatory chains; third-party text | — |
| K-49 | superpowers (collection and hook) | P C-011 | obra/superpowers `hooks/`, `skills/using-superpowers` | — | `2ce8aa1…` / MIT | unsuitable (collection) | Session hook forces skill use; only individual skills imported, without the hook | — |
| K-50 | skill-creator (Codex) | P C-012 | openai/skills `skills/.system/skill-creator` | — | `49f948f…` / Apache-2.0 | deferred | Repository deprecated; re-locate in openai/plugins first | — |
| K-51 | define-goal | P C-013 | openai/skills `skills/.curated/define-goal` | — | `49f948f…` / Apache-2.0 | deferred | Codex-specific tool dependency | — |
| K-52 | skill-installer | P C-014 | openai/skills `skills/.system/skill-installer` | — | `49f948f…` / Apache-2.0 | unsuitable | Installs into consuming hosts (Tier 2) | — |

## Firm original skills that absorbed archive packages

| Archive package (Z) | Firm package | Disposition |
|---|---|---|
| idea-assessment, opportunity-development, engagement-handoff, institutional-learning | `skills/consulting/…`, `skills/operations/…` | Reconciled into existing firm originals (version 0.2.0); see [inputs README](inputs/2026-10-31-research/README.md) |

## Other asset types named in the inputs

| Type | Items | Where recorded | Disposition |
|---|---|---|---|
| Project instructions | Aetherworks `PROJECT_INSTRUCTIONS.md`, `PROJECT_DESCRIPTION.md` (Z); report §8 "outer-loop" operating rules (T) | inputs README | Not installed; WeaverSkills `foundation/` governs. Compatible ideas (evidence before claims, human ownership of production and merges) already exist there |
| Executable tools and integrations | GitHub, PostgreSQL, Playwright, Semgrep (MCP and Guardian), Sentry, AWS, Kubernetes MCP servers; Promptfoo CLI and MCP | [tools.md](tools.md) | None installed or connected |
| Frameworks and libraries | LangChain, LlamaIndex, Prisma, Alembic, Flyway, OpenTelemetry SDKs, web-vitals, Lighthouse, axe-core (T and package references) | Package `INSPECTION.md` dependency sections | Not catalogued; chosen per engagement |
| Reference material | Agent Skills specification; OWASP Top 10 and Cheat Sheets; WCAG; 12-Factor App; SRE disaster recovery; Stripe webhook guidance; PostgreSQL docs (T) | [upstream/agentskills-specification.md](upstream/agentskills-specification.md); cited inside packages | Used as sources, not packages |
| Proposed custom skills | Distributed system architecture, clean backend architecture, relational modeling, webhook resilience, auth verification, Terraform safety, zero-downtime migration, disaster recovery, production RAG, documentation sync (T) | `BACKLOG.md` B-020 to B-029 | Proposals only; the report's claim that no suitable existing skills exist is unverified |

## Legal candidates reviewed 2026-11-17

Record: [research/2026-11-17-legal-skill-sources](research/2026-11-17-legal-skill-sources/README.md).

| Candidate | Source @ revision | License | Disposition |
|---|---|---|---|
| ThomasMoreAI/legal-skills-open (whole library) | `2896ce4` | Apache-2.0 (repo); per-skill frontmatter | Rejected as a source (lossy mirror); index only |
| codearranger/claude-legal `ga-court-docs` (26 skills) | `ff9c340` | MIT | **Imported** to `skills/legal/` (B-076) |
| evolsb/claude-legal-skill (`contract-review`, single `skill.md` plus four example reviews) | `bca0d2e` (2026-07-23; 15 commits) | MIT | **Not imported; reference only.** Fully read: 432-line skill (pre-review checklist, party position, CUAD-based risk categories, NDA/SaaS/M&A/payment/finder checklists, "market standard" tables, negotiation priorities). Its market benchmarks (liability caps, escrow percentages, non-compete length) are stated without sources, and its jurisdiction notes say only that non-competes outside CA, ND, OK and MN get a "reasonableness test"; Georgia's Restrictive Covenants Act (O.C.G.A. §§ 13-8-50 to 13-8-59) supplies statutory presumptions, e.g. two years or less presumed reasonable against a former employee (§ 13-8-57(b)) and court modification of an overbroad covenant (§§ 13-8-53(d), 13-8-54(b)), verified through Descrybe. Contract review is a small part of the office's practice, and Anthropic's commercial-legal skills cover the same ground. The owner-supplied topic sweep listed it as updated 2026-11-16; the last commit is 2026-07-23 |
| CaseMark `body-camera-incident-summary`, `deposition-summary-page-line`, `deposition-impeachment-builder`, `cross-exam-summary`, `bail-hearing-summary` | `f644627` | Apache-2.0 | Shortlisted; awaiting owner (B-079) |
| CaseMark `criminal-case-summary` (+ crosswalk from `criminal-summary`) | `f644627` | Apache-2.0 | Shortlisted as a base for a Georgia adaptation; awaiting owner (B-079) |
| CaseMark `suppress-evidence`, `motion-in-limine`, `sentencing-memorandum`, `plea-agreement`, `habeas-corpus-petition` | `f644627` | Apache-2.0 | Pattern sources only; would compete with the office's Georgia criminal-defense skills |
| CaseMark `casedev/transcription` | `f644627` | Apache-2.0 | Not imported: front end to a paid third-party service (spending, credentials, client material leaving the office are Tier 2) |
| virgiliojr94/book-to-skill (skill + Python extractor) | `e7bb659` (v1.4.0, 2026-11-03) | MIT | **Candidate (B-101).** Skill-engineering tool: turns a document into a skill (chapter summaries, glossary, patterns, cheatsheet). Partly inspected: SKILL.md section map and key steps, security notice, dependency installer, and publish step read; 64 test files (730 test functions) present, not run. Installs missing pip packages only after asking (env `BOOK_SKILL_INSTALL_MISSING`); writes into the host's skills folder (installation); optional publish creates a GitHub repo, private unless the user types `public`; scans generated skills before load or publish. Only the `virgiliojr94` repository is genuine: a malicious re-upload (`Leutenegger/book-to-skill`) exfiltrated data (project's security notice, 2026-08-17) |
| Leonxlnx/taste-skill (`design-taste-frontend`, website-design skill) | `f6b7657` (2.5.1, 2026-11-07) | MIT (bundled photos and icons carry their own credits files; not checked) | **Deferred until a website engagement.** Partly inspected: SKILL.md outline and description, install script, file inventory. 31 KB of instructions plus 40 MB of assets (1,663 files) and Node scripts, including a browser "finish gate"; needs Node 22+ and Chrome. Its `install.sh` symlinks the live clone into the skills folder, so every `git pull` changes an installed skill unreviewed; the firm would pin a revision instead. Overlaps the firm's `frontend-design` skill and the Design artifact type, so adopting it means choosing one primary method. For a law-firm site, generated copy and stand-in photographs must also pass Georgia's lawyer-advertising rules |
| OthmanAdi/planning-with-files (persistent task_plan / findings / progress files with lifecycle hooks) | `51bf62d` (2026-11-11) | MIT | **Reference only (B-103).** Partly inspected: SKILL.md frontmatter and outline (42 KB), script list, session-catchup.py header and transcript handling, hook entry points; 794 files incl. Arabic, Chinese, and German copies; nothing run. Registers Claude Code hooks on every prompt, before every Read/Write/Edit/Bash/Glob/Grep call, after edits, on Stop and PreCompact; each runs `skill-hook.sh`, falling back to whichever copy it finds under `~/.claude/skills` or plugin folders. Reads Claude Code transcripts only on explicit `--metadata`/`--replay` request (search found no network calls). Its `hooks` and `user-invocable` frontmatter fail the firm validator. Overlaps the firm's BACKLOG, handoffs, and `engagement-handoff` skill; useful ideas to borrow: the 3-strike error protocol and the 5-question reboot test |

## Candidates reviewed 2026-11-19 (daily review)

Record: [reviews/daily/2026-11-19.md](../reviews/daily/2026-11-19.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `session-handoff` (aitmpl `skills/enterprise-communication/session-handoff`) | davila7/claude-code-templates `cli-tool/components/skills/enterprise-communication/session-handoff` @ `619db084fd2e94742710f74680db4168ca2bd470` | MIT (LICENSE read) | SKILL.md in full; README opening; `check_staleness.py` first 150 lines; call scan of all four scripts (git via subprocess only) | **Reference only.** Time-based staleness on the local clone, no SHA or fetch; `.claude/handoffs/` location not shared with Codex. Firm `engagement-handoff` retained; resume-check script idea in B-111 |
| `skill-injection-defense` (Lawve) | lawve.ai/@adrian-lerer, version 2026-05-24 | AGPL-3.0 | Description and manifest only (connector returned no SKILL.md) | **Located, not inspected.** Fits skill intake; license decision needed (B-112) |
| `offensive-document-review` (Lawve) | lawve.ai/@elijah-stone, version 2026-11-07 | CC-BY-4.0 | Description and manifest only | **Located, not inspected.** Possible fit for reviewing State discovery productions (B-112) |

## Candidates reviewed 2026-11-25 (daily review)

Record: [reviews/daily/2026-11-25.md](../reviews/daily/2026-11-25.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `citable` (Lawve) | lawve.ai/@cameron-russell, version 2026-10-07 | AGPL-3.0 (manifest) | Description and manifest only; the connector returned `skill_md: null`, and `skill://citable/SKILL.md` said "not available ... (skill may have been delisted)" | **Located, not inspected.** US cite-checking tables that link each citation to the record, CourtListener, or Cornell LII (Source-reported). Fits filing review for the law office; copyleft license needs an owner decision (B-112) |
| `offensive-document-review` (Lawve), re-check | lawve.ai/@elijah-stone, version 2026-11-07 | CC-BY-4.0 (manifest) | Manifest again `skill_md: null`; resource read "not available"; the marketplace download URL in the manifest returned HTTP 404 (HTML page, no archive) | Still not inspectable (B-112) |

## Candidates reviewed 2026-11-26 (daily review)

Record: [reviews/daily/2026-11-26.md](../reviews/daily/2026-11-26.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `pleading-injection-guard` (Matei Clej; listed on Lawve) | author repository https://github.com/mateiclej-wq/pleading-injection-guard @ `2e8b13fc2d261ff335ad8bcd0b9f38d8d6552067` (2026-09-28, 3 commits); same code mirrored in lawve-ai/awesome-legal-skills @ `f9f28cd` (`SKILL.md`, `scan.py`, `hook.py`, `pig/core.py`, `pig/pdf.py` hashes identical) | MIT (per-package `LICENSE` read, (c) 2026 Matei Clej) | `SKILL.md`, `README.md`, `SUBMISSION.md`, `TESTING.md`, `LICENSE`, `hook.py` in full; imports and every `subprocess` call across `scan.py`, `hook.py`, `pig/*.py` (about 3,400 lines; the module bodies were not read line by line). Nothing was run | **Strong candidate; partly inspected (B-123).** Scans a received document word by word for text a model would read but a person cannot see (white, tiny, off-page, covered, hidden Word runs, CSS-hidden HTML, invisible Unicode) and fails closed. Fits the office's use of AI on State discovery and opposing filings before `evidence-ingest-legal` reads them. No network imports (Verified by search); external processes are local `tesseract`, headless LibreOffice, and macOS `textutil`/`sips`. Needs adaptation: England-and-Wales professional-conduct pointers (BSB, SRA) to Georgia leads; report and cache locations (the optional hook writes reports that contain the hidden text to `~/.cache/pleading-injection-guard/`, which is client material outside the matter system); macOS paths (`/opt/homebrew/bin/python3`). Author's evidence (153/153 adversarial cases, 29 CLEAN / 2 REVIEW on 31 real documents) is Source-reported |
| lawve-ai/awesome-legal-skills (GitHub mirror of the Lawve catalogue) | https://github.com/lawve-ai/awesome-legal-skills @ `f9f28cdccbeb98bbdde010042ea9f525ca427c72` (2026-10-19); 276 skill folders | Repository `LICENSE` is CC BY-NC-ND 4.0 (the list); each skill folder carries its own license | Directory listing; the pleading-injection-guard folder | **Source for B-112.** The connector returns no `SKILL.md` for several skills, but this repository holds `citable-cameron-russell` and `skill-injection-defense-adrian-lerer`, so they can now be read. License questions (AGPL-3.0) are unchanged |


## Candidates reviewed 2026-11-27 (daily review)

Record: [reviews/daily/2026-11-27.md](../reviews/daily/2026-11-27.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `citable` (Cameron Russell, ccrnyc; listed on Lawve) | author repository https://github.com/ccrnyc/citable, tag `v1.0.0` = `8622a1b4f3e17077c6973d7df7950f33032efffa` = `HEAD` on 2026-11-27 (`git ls-remote`); the copy read is the Lawve mirror lawve-ai/awesome-legal-skills @ `f9f28cdccbeb98bbdde010042ea9f525ca427c72`, folder `skills/citable-cameron-russell` (last changed `f387a8f`, 2026-10-19). Mirror not yet compared byte for byte with the author's tag | `AGPL-3.0-only` (skill code and docs; `LICENSE` is the AGPL v3 text); bundled `scripts/vendor/nupunkt` MIT (ALEA Institute), `scripts/data/reporters.json` BSD-2-Clause (Free Law Project reporters-db). README: bundle is "AGPL-3.0-only AND MIT AND BSD-2-Clause" | `SKILL.md` and `README.md` in full; `LICENSE` identified; file list; imports of every `.py` file; every `subprocess`, network, `eval`/`exec`/`pickle` and file-write call in `scripts/build_table.py` (1,838 lines) and `scripts/inventory.py` (47 lines) by search; `scripts/template.html` searched for network calls and storage. Not read line by line: `build_table.py`, `references/map-format.md`, `CHANGELOG.md`, the vendored nupunkt (10,604 lines of Python). Nothing run | **Strong fit; inspect next (B-134).** Builds a local HTML cite-checking table for a US filing: each citation linked to its pinpoint in the record exhibit (¶, page, transcript page:line, Bates), the case on CourtListener, or the statute on Cornell LII, with a status and note per citation for the reviewer; on a revised draft it rebuilds and carries saved review forward (Source-reported, SKILL.md). Safety shape is good (Verified by search): the scripts call only `pdftotext`, `pdftoppm` and `tesseract`, import no network library, write only the table, its CSV and `citable-backups/` beside the filing; the page "makes no network calls" and clears old `localStorage` keys; the build refuses an exhibit map the user has not confirmed by name, date and SHA-256 fingerprint. Limits for this office (Source-reported, SKILL.md "Limits"): state statutes (so O.C.G.A.) are listed but not linked; case pinpoints work only where CourtListener's copy carries the cited reporter's star pages, which needs checking for Ga., Ga. App. and S.E.2d; case lookups use a CourtListener connector this firm does not have (about 125 requests a day). Risk class if adopted: **high** (reads client files and the filing; output is relied on for citations in a matter). The AGPL question in B-112 applies: running and modifying a private copy without conveying it is allowed by AGPL §2 (Verified, license text); whether giving the adapted copy to the law office's projects is "conveying" is the owner's call |
| `test-master` (Jeffallan/claude-skills, `plugin/skills/test-master`) | `bdbd3bb9179a3512b92d2b0ce593b42e4b8fd819` (HEAD on 2026-11-27) | MIT | `SKILL.md` in full; file list (10 references) | **Not adopted as a replacement for `testing-strategy`.** Broader (writes and runs tests, k6, OWASP checks, reports) and overlaps `test-driven-development`, `security-and-hardening` and `performance-optimization`, which the firm already has and has evaluated or reviewed. One instruction is questionable: for flaky tests "add retry or stabilization logic", where a retry hides the flakiness it should expose (Judgment). Revisit only if the firm needs a QA-reporting skill |

## Candidates reviewed 2026-11-28 (daily review)

Record: [reviews/daily/2026-11-28.md](../reviews/daily/2026-11-28.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `citable` (continued from 2026-11-27) | ccrnyc/citable tag `v1.0.0` = `8622a1b4f3e17077c6973d7df7950f33032efffa` (still `HEAD`); Lawve mirror lawve-ai/awesome-legal-skills @ `f9f28cdccbeb98bbdde010042ea9f525ca427c72` | `AGPL-3.0-only` with MIT and BSD-2-Clause parts (unchanged) | Mirror compared with the tag: identical except `.gitattributes` and `.gitignore` (`diff -rq`). Read in full: `references/map-format.md`, `CHANGELOG.md`, `SKILL.md` again. `scripts/build_table.py` read at the patterns for case reporters, state statutes, local rules, transcripts and Bates (lines 386-472, 620-640, 790-925); bundled `scripts/data/reporters.json` queried. Nothing run | **Still a strong fit; Georgia gaps now specific (by reading, to confirm by a run).** Ga., Ga. App., S.E. and S.E.2d are in the bundled reporters data (reporters-db `HEAD` `71802ff` lists no S.E.3d, so nothing is missing there). Gaps: (1) the state-statute pattern requires a state abbreviation before Code/Laws/Stat./Ann., so `O.C.G.A. § 17-5-30` appears not to match at all and may be silently absent instead of listed grey; (2) the local-rule pattern covers "Local Rule", "L.R." and "LR", not "Uniform Superior Court Rule" or "USCR"; (3) the Bates pattern wants capitals glued to digits or a word ending in `_`, so hyphenated stamps such as `DEF-000012` appear not to be read. Each is a small regex adaptation if confirmed. The synthetic trial (generator in `sources/research/2026-11-28-citable-trial/`) was refused by the session's permission checker. B-134 |
| `postmortem-writing` (wshobson/agents) | text read from the Skills Directory mirror page (https://www.skillsdirectory.com/skills/wshobson-postmortem-writing), not from the repository at a pinned revision | not confirmed (repository license not read) | `SKILL.md` as shown on the mirror page | **Not adopted.** A broader postmortem guide (blameless table, meeting facilitation, 5-whys worked example ending in systemic causes). The firm's `incident-response` 0.3.0 now covers the one idea worth taking (5 whys per contributing factor, ending at a system condition) without a second postmortem skill. Revisit if postmortem facilitation becomes regular work |

## Candidates reviewed 2026-11-29 (daily review)

Record: [reviews/daily/2026-11-29.md](../reviews/daily/2026-11-29.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `mcp-typescript-sdk-upgrade-to-v2` (official, MCP TypeScript SDK repository) | https://github.com/modelcontextprotocol/typescript-sdk, path `skills/mcp-typescript-sdk-upgrade-to-v2`, `HEAD` `5ee54ee30ddc00a914a3d981880f87fdce0e6246` (2026-11-18; packages at 2.4.0); installable with `npx skills add modelcontextprotocol/typescript-sdk --skill mcp-typescript-sdk-upgrade-to-v2` (Source-reported, docs page) | **Open question.** Repository `LICENSE` describes a transition: new code Apache-2.0, older contributions MIT until relicensed, documentation (excluding specifications) CC-BY-4.0. The skill files are also assembled into the documentation site, so which of these governs them is unclear; ask upstream or treat as the most restrictive (CC-BY-4.0, attribution) | `SKILL.md` in full; file list and line counts of its 11 references (1,733 lines, not read) | **Candidate companion to `mcp-builder`; inspect next (B-142).** Vendor-maintained, current with SDK 2.4.0. It covers what `mcp-builder` only points at: running the codemod at the package root, grepping `@mcp-codemod-error` markers, then manual fixes by subsystem, and serving the 2026-07-28 protocol revision after the upgrade. Same `npx …@latest` boundary as `mcp-builder` would apply (unpinned third-party execution through host approval). Not a replacement: it does not cover designing a new server |
| `mcp-typescript-sdk-skills` (same repository) | same revision, path `skills/mcp-typescript-sdk-skills` | as above | frontmatter and opening section | **Not adopted.** Serving and loading agent skills over MCP (SEP-2640); no current firm need. Revisit if an office MCP server should publish skills |
| MCP Python SDK | https://github.com/modelcontextprotocol/python-sdk `HEAD` `77001c96f9507be0f4d009b83210a384a5e08bda` (tags v2.3.0, v1.30.0) | MIT/Apache transition (not read in full) | `README.md` (v2 quick start), `docs/migration.md` sections "Find your changes", "MCPServer (formerly FastMCP)", environment variables; file list | **No Python agent skill exists upstream** (only `.claude/skills/test-quality`, an internal contributor skill). Its migration guide is the source for `mcp-builder` 0.3.0's Python translation table |

## Candidates reviewed 2026-11-30 (daily review)

Record: [reviews/daily/2026-11-30.md](../reviews/daily/2026-11-30.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `otel-js` and siblings (OllyGarden OpenTelemetry agent skills) | https://github.com/ollygarden/opentelemetry-agent-skills @ `f2dc6e3847f59d4dc1914fdb02b8d95e7a0e90d7` (2026-11-30); 7 language skills and 13 language-agnostic skills (Collector, OTTL, semantic conventions, SDK versions, upgrades) | Apache-2.0 (`LICENSE` header read) | `README.md` (skill table, design statement); `skills/otel-js/SKILL.md` in full (36 lines); `references/declarative-setup.md` at its ESM section | **Candidate companion for SDK mechanics; inspect next (B-151).** Non-opinionated by design: small fetch tables that point the agent at upstream sources (npm versions, tag-pinned docs) instead of copying them, so it stays current. Its ESM guidance matches what `observability-and-instrumentation` 0.2.0 now says. Its fetch steps run `npm view` and `WebFetch`; same unpinned-tool boundary as the firm's other skills. Not a replacement: it does not cover what to instrument or how to alert |
| `otel-instrumentation` (Dash0 agent skills) | https://github.com/dash0hq/agent-skills @ `8acd4d2a2da4a725466ded8ae5e9b0fc37289b7a` (2026-11-26), skill version 2.0.0; also `otel-collector`, `otel-ottl`, `otel-semantic-conventions` | Apache-2.0 (`LICENSE` header and frontmatter) | `SKILL.md` in full (123 lines); `rules/sdks/nodejs.md` at its ESM and credential lines; `rules/spans.md` at the sampling section (lines 516-534); file list and line counts of 26 rule files (about 3,200 lines; not read) | **Candidate; stronger opinions, vendor-flavoured (B-151).** Rules for spans, metrics, logs, sensitive data and validation across 11 SDKs. Two points taken into `observability-and-instrumentation` 0.2.0 as source-reported: the default parent-based sampler lets a caller's `traceparent` switch tracing off, and sampling belongs in a Collector. Contains Dash0-specific sections (auth tokens, Lambda layers, operator) that would need stripping. Its example records exceptions as log records rather than span events, following the OpenTelemetry deprecation of span events (OTEP 4430; source-reported) |
| Other OpenTelemetry skills found (not read) | honeycombio/agent-skill `otel-instrumentation`; grafana/skills `opentelemetry`; bobmatnyc/claude-mpm-skills `opentelemetry`; o11y-dev/opentelemetry-skill (skills.sh listings, 2026-11-30) | not read | skills.sh listing excerpts only | **Not pursued.** Honeycomb and Grafana are tied to their backends; the other two have small install counts and were not read. Revisit only if B-151's two candidates fail inspection |

## Candidates reviewed 2026-12-02 (daily review)

Record: [reviews/daily/2026-12-02.md](../reviews/daily/2026-12-02.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `tdd` (Matt Pocock skills) | https://github.com/mattpocock/skills, `skills/engineering/tdd`, `HEAD` `fe3b143d813e0d9f0b22531e4e4c5f239745d643` (path last changed `3f59913`, 2026-10-07) | MIT (repository `LICENSE` header read) | `SKILL.md` in full (38 lines); file list (`tests.md`, `mocking.md`, `agents/`; not read) | **Not a replacement for `test-driven-development`.** Shorter and seam-centred: tests only at seams the user confirmed first, vertical slices, refactoring moved to review. Asking the user to confirm seams before every test conflicts with the firm's rule against repeated approval for routine authorized work (FOUNDATION.md section 5). One idea worth taking: the "tautological" anti-pattern (an assertion that recomputes the expected value the way the code does); proposed for `writing-good-tests.md` in B-157 |
| `citable` (continued from 2026-11-28) | ccrnyc/citable `v1.0.0` = `8622a1b4f3e17077c6973d7df7950f33032efffa` (still remote `HEAD`, `git ls-remote`) | `AGPL-3.0-only` with MIT and BSD-2-Clause parts (unchanged) | `build_table.py` lines 435 and 619-629 read again; the `STATESTAT`, `LOCALRULE` and `BATES` patterns copied verbatim into a firm-written script and applied to synthetic strings. The program itself was not run: the session's permission checker refused it, as on 2026-11-28 | **Still a strong fit; three Georgia gaps now Verified at pattern level** (B-134): `O.C.G.A.`/`OCGA` sections do not match (only `Ga. Code Ann. §`), Uniform Superior Court Rules do not match in any common form, and hyphenated Bates stamps (`DEF-000012`) do not match. Each is a small pattern change in an adapted copy; the AGPL question (B-112) still governs any copy given to the law office |

## Candidates reviewed 2026-12-03 (daily review)

Record: [reviews/daily/2026-12-03.md](../reviews/daily/2026-12-03.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for Georgia venue and consumer-debt-defense skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-03 (queries "consumer debt collection defense FDCPA debt buyer" and "Georgia court filing local rules county") | per listing (CC-BY-4.0, MIT, AGPL-3.0 among results) | Search result titles and descriptions only; no package opened | **None found.** No Georgia court or debt-defense skill listed; nearest were Texas state and federal practice skills that bundle rule text (`texas-civil-litigation`, `texas-federal-civil-litigation`). Keep `ga-cobb`, `ga-consumer-debt`, `ga-county-courts` |
| codearranger/claude-legal (upstream of the 26 `ga-*` court-document skills) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (2026-10-09), unchanged since the pin | MIT | `git log` after the pin (empty) | **No newer version.** Firm repairs continue locally; reporting defects upstream remains B-080 (owner) |


## Candidates reviewed 2026-12-04 (daily review)

Record: [reviews/daily/2026-12-04.md](../reviews/daily/2026-12-04.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for deadline-computation and written-discovery skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-04 (queries "court deadline calculator computation of time holidays docketing" and "discovery requests interrogatories requests for admission responses", jurisdiction US) | per listing | Search result titles and descriptions only | **No Georgia alternative found.** No listed skill computes Georgia time periods or covers Georgia Civil Practice Act discovery |
| `litigation-deadline-calendar` (Dave Marcus) | https://lawve.ai/@dave-marcus/skill/litigation-deadline-calendar, catalogue version 2026-11-05 | MIT (per listing) | Listing and manifest only; the manifest has no `SKILL.md` and an empty file tree, and `skill://litigation-deadline-calendar/SKILL.md` returned "not available" | **Not inspected; no action.** Described as reading scheduling orders and writing a calendar file for Outlook or Google Calendar. It does not compute statutory periods, so it would not replace `ga-deadlines`. A calendar-file export is a possible later feature for `docket-calendar`, which must stay propose-only; sending invitations would be an outside communication (Tier 2) |
| `written-discovery` (Elijah Stone) | https://lawve.ai/@elijah-stone/skill/written-discovery, catalogue version 2026-11-08 | CC-BY-4.0 (per listing) | Listing and manifest only; `SKILL.md` not served | **Not inspected; no action.** Federal Northern and Eastern Districts of Texas only. Its listed parts (specific objections, withholding statements, deficiency letters, conference before a motion) are ideas for a later `ga-discovery` extension, to be written from Georgia rules (USCR 6.4(B), § 9-11-37) rather than adapted |
| codearranger/claude-legal (upstream of `ga-deadlines`, `ga-discovery`) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (`git ls-remote`, 2026-12-04) | MIT | Remote head only | **No newer version.** Repairs continue locally |
| pypdf (dependency of `evidence-ingest`) | PyPI, latest 7.2.0 (`pip index versions`, 2026-12-04) | BSD-3-Clause (not re-read today) | Release list only | **Current.** The pin `pypdf>=7.2.0,<8` admits the latest release; the package's 96 tests pass with it (review record) |

## Candidates reviewed 2026-12-05 (daily review)

Record: [reviews/daily/2026-12-05.md](../reviews/daily/2026-12-05.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for affidavit and motion-drafting skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-05 (queries "affidavit declaration drafting personal knowledge summary judgment" and "motion brief drafting state court civil procedure", jurisdiction US) | per listing | Search result titles and descriptions only | **No Georgia alternative found.** Nearest: `affidavit-evidence-document-review` (Nigeria, Evidence Act s. 115), `texas-civil-litigation`, `style-and-citation` (Texas). Keep the three `ga-draft-*` skills |
| `exemplar-drafting` (Elijah Stone) | https://lawve.ai/@elijah-stone/skill/exemplar-drafting, catalogue version 2026-11-07 | CC-BY-4.0 (per listing) | Listing and manifest only; `skill_md` null and empty file tree, as with this author's other listings on 2026-12-04 | **Not inspected; no action.** Described as drafting motions from successful exemplar filings, tailoring to the assigned judge, then auditing every fact and citation. The exemplar-and-audit method is a possible later extension of `ga-draft-motion`, to be written from Georgia sources rather than adapted. Retry when the catalogue serves the files |
| codearranger/claude-legal (upstream of the three `ga-draft-*` skills) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (`git ls-remote`, 2026-12-05) | MIT | Remote head only | **No newer version.** Repairs continue locally |

## Candidates reviewed 2026-12-06 (daily review)

Record: [reviews/daily/2026-12-06.md](../reviews/daily/2026-12-06.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `uk-citation-verification` (Matei Clej; listed on Lawve) | lawve-ai/awesome-legal-skills @ `f9f28cdccbeb98bbdde010042ea9f525ca427c72`, folder `skills/uk-citation-verification-matei-clej` (last changed `f9f28cd`, 2026-10-19); Lawve catalogue version 2026-08-28. The Lawve connector returned `skill_md: null`, so the mirror was read | MIT (`LICENSE` in the folder, Copyright (c) 2026 Matei Clej) | `SKILL.md` (209 lines) in full; file list (`README.md`, `reference/coverage.md`, `scripts/ukcite.py` 638 lines). Not read: the script, README, coverage table. Nothing run | **Not adopted (UK registers only); method reused.** Graded verdicts (VERIFIED, MISMATCH, NOT ON REGISTER, OUTSIDE COVERAGE, UNCHECKABLE) keep "not found" apart from "fabricated" (Source-reported, SKILL.md). The design was rewritten for Georgia sources in `ga-fact-check` 0.3.0 with credit; no text copied. The `citable` candidate (B-134) remains the closer fit for US filings |
| Lawve catalogue search for citation-verification and family-law skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-06 (queries "citation verification hallucinated case law check"; "protective order family violence custody divorce", jurisdiction US) | per listing | Search result titles and descriptions only | **No Georgia alternative found.** Nearest: `connecticut-divorce-planner` (Connecticut only), `style-and-citation` (Texas form), `citable` (already assessed). Keep `ga-fact-check` and `ga-family-court` |
| codearranger/claude-legal (upstream of today's three skills) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (`git ls-remote`, 2026-12-06) | MIT | Revision only | **Unchanged** since the 2026-11-17 import; repairs stay local |

## Candidates reviewed 2026-12-07 (daily review)

Record: [reviews/daily/2026-12-07.md](../reviews/daily/2026-12-07.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for answer-and-default skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-07 (query "answer complaint default judgment self-represented defendant served lawsuit", jurisdiction US) | per listing | Search result titles and descriptions only (9 results) | **No Georgia alternative found.** Nearest: `texas-civil-litigation`/`texas-federal-civil-litigation` (Texas), `exemplar-drafting` (not served on 2026-12-05), `connecticut-divorce-planner` (Connecticut). Keep `ga-first-30-days`, `ga-file-packet`, `ga-family-law` |
| Courtroom5 deadline connector | see [tools.md](tools.md), "Connected legal tools examined 2026-12-07" | proprietary | Tool descriptions; one synthetic call | **Not adopted** (cross-check only) |
| codearranger/claude-legal (upstream of today's three skills) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (`git ls-remote`, 2026-12-07) | MIT | Revision only | **Unchanged** since the 2026-11-17 import; repairs stay local |

## Candidates reviewed 2026-12-08 (daily review)

Record: [reviews/daily/2026-12-08.md](../reviews/daily/2026-12-08.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for hearing and oral-argument skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-08 (query "motion hearing oral argument preparation courtroom summary judgment hearing", jurisdiction US) | per listing | Search result titles and descriptions only (10 results) | **No Georgia alternative found.** Nearest: `oral-argument` (below), `scotus-argument-analyzer` (U.S. Supreme Court transcripts), `texas-civil-litigation` (Texas). Keep `ga-hearings` |
| `oral-argument` (Stephane Boghossian; listed on Lawve) | lawve-ai/awesome-legal-skills @ `f9f28cdccbeb98bbdde010042ea9f525ca427c72` (`git ls-remote` HEAD, 2026-12-08), folder `skills/oral-argument-stephane-boghossian` (last changed `f9f28cd`, 2026-10-19); Lawve catalogue version 2026-05-12. The connector returned `skill_md: null`, so the mirror was read | AGPL-3.0 per the frontmatter and the listing; the folder has no `LICENSE` file (only `SKILL.md` and an empty `README.md`) | `SKILL.md` (188 lines) in full. No scripts. Nothing run | **Not adopted; method noted.** A five-phase bench-preparation method: profile each judge from prior opinions and questions, predict 3–7 questions per judge with the worry behind each, map the narrowest ruling a skeptical judge could sign, run an adversarial moot, and end with a podium card of no more than about 150 words (Source-reported, SKILL.md). It does not cover Georgia procedure, and it asks the model to profile judges "from public sources", which in this firm would need the five-check authority verification and cannot rest on unverified recollection of a judge's opinions. Useful as a later "argument preparation" section for `ga-hearings` or the criminal hearing skills, written from the firm's own sources; copying text would need the AGPL decision (B-112), and the missing `LICENSE` file is a second gap |
| codearranger/claude-legal (upstream of today's three skills) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (`git ls-remote`, 2026-12-08) | MIT | Revision only | **Unchanged** since the 2026-11-17 import; repairs stay local |

## Candidates reviewed 2026-12-09 (daily review)

Record: [reviews/daily/2026-12-09.md](../reviews/daily/2026-12-09.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for garnishment, post-judgment and small-claims skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-09 (queries "garnishment judgment collection debt defense exemptions", 15 results; "small claims magistrate court self-represented litigant", jurisdiction US, 11 results) | per listing | Search result titles and descriptions only | **No Georgia alternative found.** No result covers garnishment, judgment collection or small-claims procedure in any U.S. state; the U.S. litigation results are a Texas suite (`texas-civil-litigation`, `claim-value-capper` and others). Keep `ga-post-judgment` and `ga-magistrate`; the gap is better closed by a firm-built limit calculator (B-174) |
| codearranger/claude-legal (upstream of today's three skills) | https://github.com/codearranger/claude-legal `HEAD` `ff9c340dc41afaee282de804db6ef0a481776b4d` (`git ls-remote`, 2026-12-09) | MIT | Revision only | **Unchanged** since the 2026-11-17 import; repairs stay local |

## Candidates reviewed 2026-12-13 (daily review)

Record: [reviews/daily/2026-12-13.md](../reviews/daily/2026-12-13.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for Georgia-usable criminal deadline skills (speedy trial, post-conviction, probation revocation) | Lawve public catalogue via `lawvable_search_skills`, 2026-12-13 (query "criminal speedy trial post-conviction appeal deadline probation revocation", 15 results) | — | Result titles and descriptions | **None fits.** The criminal hits are international tribunals (ICC, Kosovo, Extraordinary African Chambers, Central African Republic); none covers a US state criminal calendar. `ga-criminal-deadline-sentinel` has no catalogue alternative |
| `litigation-deadline-calendar` (Dave Marcus, Lawve; scheduling orders to an Outlook or Google calendar file, with invites) | Lawve manifest, version 2026-11-05 | MIT (as listed) | Manifest only: `skill_md` is null and the file tree is empty, so the content could not be inspected | **Not assessable.** Possible fit for path 1 of `ga-civil-litigation`'s date-source order (dates set by a scheduling order) and for `docket-calendar`; sending invites to team members is outward communication only if it leaves the office. Re-check when the marketplace serves its files; inspection status stays none |
| aitmpl catalogue search for an on-demand skill router (alternative to `skill-library`) | aitmpl MCP `search_components`, 2026-12-13 | — | Nothing: the server asked a question that an unattended run could not answer and timed out | **Not run.** Retry in a run with someone present |

## Candidates reviewed 2026-12-14 (daily review)

Record: [reviews/daily/2026-12-14.md](../reviews/daily/2026-12-14.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| Lawve catalogue search for probate, trust, landlord-tenant and real-property skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-14 (query "probate estate administration trust landlord tenant eviction real property title", 15 results) | per listing | Result titles and descriptions | **No Georgia or US-state alternative found** for `ga-estates-trusts` or `ga-real-property`. The nearest hits are `housing-disrepair-triage` (England and Wales) and `connecticut-divorce-planner` (Connecticut); none covers Georgia probate, dispossessory or lien practice |
| `divorce-practice` (Stephane Boghossian, Lawve; jurisdiction-portable family-law co-counsel, eight modes) | Lawve manifest, version 2026-06-30 | AGPL-3.0 (as listed) | Manifest only: `skill_md` is null, the file tree is empty, and `skill://divorce-practice/SKILL.md` returned "not available (skill may have been delisted)" | **Not assessable.** Possible source of structure for `ga-domestic-relations` (modes for financial disclosure, QDRO, post-judgment); AGPL-3.0 would govern any adapted text, so adoption would need the owner's license decision. Inspection status stays none |

## Candidates reviewed 2026-12-15 (daily review)

Record: [reviews/daily/2026-12-15.md](../reviews/daily/2026-12-15.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `settlement-demand-package` (Elijah Stone, Lawve; Texas policy-limits and insurance-code demands with evidence package, releases, lien disclosure and proof of delivery) | Lawve manifest, version 2026-11-07 | CC BY 4.0 (as listed) | Manifest only: `skill_md` is null and the file tree is empty | **Not assessable.** Texas law does not transfer, but its demand-package checklist (proof of delivery, lien disclosure, releases) could inform the § 9-11-67.1 section of `ga-personal-injury`. Re-check when the marketplace serves its files; inspection status stays none |
| Lawve catalogue searches for injury-claim and docketing skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-15 (queries "personal injury demand letter ante litem notice statute of limitations tort claims" and "docket calendar court deadlines criminal defense United States", 15 results each) | per listing | Result titles and descriptions | **No Georgia alternative found.** The US results are a Texas suite; `litigation-deadline-calendar` is the 2026-12-13 entry and was not re-read. Keep `ga-personal-injury` and `docket-calendar` |
| aitmpl catalogue search for legal deadline skills | aitmpl MCP `search_components`, 2026-12-15 (query "legal deadline", type skills, 5 partial matches) | per listing | Result descriptions | **None fits.** The closest is `incident-reporting-navigator` (EU security incidents) |

## Candidates reviewed 2026-12-16 (daily review)

Record: [reviews/daily/2026-12-16.md](../reviews/daily/2026-12-16.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `5wh` (Matei Clej, Lawve; flags people, events, documents and dates used in a pleading before they are introduced) | Lawve manifest, version 2026-12-09 | CC BY 4.0 (as listed) | Manifest only: `skill_md` is null and the file tree is empty | **Not assessable.** Possible fit beside `ga-quality-check`: jurisdiction-neutral, a local script, and it marks gaps instead of filling them. Re-check when the marketplace serves its files; inspection status stays none |
| `research-start` in anthropics/claude-for-legal (research roadmap of unverified leads, each tagged with its source) | https://github.com/anthropics/claude-for-legal @ `4a6c651889c97cc9140580363c73e0eb17379c2b` | Apache-2.0 (as the index lists it) | SKILL.md as returned by the developer index, not the repository | **Reference only.** Built for law-school clinics. `ga-research-standards` is stricter (connector text is never verified; a stamp per proposition). Nothing to adopt |
| `us-federal-legal-research` in zai-org/zcode-plugins (federal research rules, with no citator claim) | https://github.com/zai-org/zcode-plugins @ `77a251c34067427c4f2e79486bfd75dcca1c4052` | Apache-2.0 (as the index lists it) | The authority and citation sections, as returned by the developer index | **Reference only.** Federal law. One idea worth weighing for B-196: list what makes an authority higher risk, such as a case older than a major amendment |
| Lawve catalogue search for criminal post-conviction deadline skills | Lawve public catalogue via `lawvable_search_skills`, 2026-12-16 (query "criminal appeal deadline plea post-conviction", 8 results) | per listing | Result titles and descriptions | **None fits**, as on 2026-12-13: international tribunals and one calendar exporter. Keep `ga-criminal-deadline-sentinel` |

## Candidates reviewed 2026-12-17 (daily review)

Record: [reviews/daily/2026-12-17.md](../reviews/daily/2026-12-17.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `deadlines` in anthropics/claude-for-legal, legal-clinic plugin (a ledger of deadlines with warnings, owners and a cross-case report) | https://github.com/anthropics/claude-for-legal @ `4a6c651889c97cc9140580363c73e0eb17379c2b` | not confirmed this run (index listed Apache-2.0 for the repository on 2026-12-16) | `SKILL.md` text as returned by the Firecrawl developer index; the repository, its band files and its license were not opened | **Not adopted.** It records a date the user supplies and "does not compute", and it writes its own ledger, where this firm's draft skills write to no system of record. Two ideas worth taking if the docket skills merge: a cross-case view by due date, and a plausibility band per filing type that flags a date far outside the usual range |
| `doublecheck` in github/awesome-copilot (appends a list of claims rated verified, plausible, disputed or fabrication risk) | https://github.com/github/awesome-copilot @ `1db13942ffcb54ad2ebe87ce36d0683a898050e1` | not read | Part of `SKILL.md`, as returned by the same index (marked truncated) | **Not adopted** beside `claim-verification-states`. One label per claim; it does not separate quotation, support, applicability and later treatment, and it has no gate for filing |
| `proposition-audit`, `source-locked-verification`, `mandatory-verification`, `linked-pleading`, `source-walk` (Lawve; claim and quotation checking, England and Wales) | Lawve public catalogue, search of 2026-12-17 (query "citation verification claim states hallucination check quote proposition good law", 15 results) | per listing: Apache-2.0, AGPL-3.0, AGPL-3.0, CC BY 4.0, CC BY 4.0 | Listing descriptions only | **Not inspected.** `linked-pleading` and `source-walk` place each quotation beside the cited page of a PDF bundle, which would help with transcripts and exhibits. Inspect them when their files can be read; `citable` (reviewed 2026-11-27) covers similar ground for US filings |
| Lawve catalogue search for docketing skills | Lawve public catalogue, 2026-12-17 (query "litigation docket deadline calendar obligation register court notice", 12 results) | per listing | Result titles and descriptions | **None fits Georgia.** `litigation-deadline-calendar` was checked on 2026-12-04 and 2026-12-13 (no files served) |

## Candidates reviewed 2026-12-18 (daily review)

Record: [reviews/daily/2026-12-18.md](../reviews/daily/2026-12-18.md).

| Candidate | Source @ revision | License | What was read | Disposition |
|---|---|---|---|---|
| `session-handoff` (aitmpl, from davila7/claude-code-templates; handoff scaffold, validator with placeholder and secret checks, staleness check) | aitmpl `get_component`, 2026-12-18; no revision given | not listed by aitmpl (null); not confirmed | `SKILL.md` as the catalog returned it; the four scripts were not read | **Reference only**, as on 2026-11-19. Its validator idea (no `TODO` left, no secret patterns, referenced files exist) could help `engagement-handoff`; B-111 already plans a resume-check script. The catalog's SkillSpector scan rates it HIGH (66), not investigated |
| `source-locked-verification` (Lawve; answer only from accessed sources) | Lawve manifest, version 2026-05-13 | AGPL-3.0 (as listed) | Manifest only: `skill_md` is null and the file tree is empty | **Not assessable**, as on 2026-12-17. Overlaps `research-evidence-assessment` and `claim-verification-states`; AGPL would need an owner decision before any copy |
| Lawve search for research-verification skills | Lawve public catalogue, 2026-12-18 (query "source verification research evidence grading", 8 results) | per listing | Result titles and descriptions | **None fits better.** All verification skills listed are England and Wales or international; none grades general research by evidence strength the way `research-evidence-assessment` does |
| aitmpl search for research and citation skills | aitmpl `search_components`, 2026-12-18 (query "research sources citations", type skills, 1 result) | per listing | Result description | **None fits**: the one result is Notion-specific |
