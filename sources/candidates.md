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
| K-43 | skill-creator (Anthropic) | P C-001 | anthropics/skills `skills/skill-creator` | — | `ca45fc4…` / Apache-2.0 | deferred | Eval tooling candidate (B-007) | — |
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

