# Skills Selection Manifest

## Core Process Skills

### systematic-debugging
- Exact skill name: systematic-debugging
- Purpose: 4-phase root-cause debugging (investigation, pattern analysis, hypothesis/testing, implementation). Iron law: no fixes without root-cause investigation first.
- Repository URL: https://github.com/obra/superpowers
- Exact SKILL.md path: skills/systematic-debugging/SKILL.md
- Full commit SHA inspected: 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- Applicable license: MIT
- Required references and scripts: root-cause-tracing.md, defense-in-depth.md, condition-based-waiting.md (same directory)
- Tool/runtime dependencies: None (pure Markdown). Helpful: git/diff.
- Overlap with other selected skills: Complements TDD and verification; primary for debugging.
- Mandatory behavior, approval rules, and subagent requirements: Complete Phase 1 before any fix; single hypothesis; one change at a time. No subagents required. No special approvals.
- Recommendation: adopt unchanged
- Specific adaptations needed: None (or minimal if host lacks basic tools).

### test-driven-development
- Exact skill name: test-driven-development
- Purpose: Strict red-green-refactor. Iron law: no production code without a failing test first (must watch it fail).
- Repository URL: https://github.com/obra/superpowers
- Exact SKILL.md path: skills/test-driven-development/SKILL.md
- Full commit SHA inspected: 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- Applicable license: MIT
- Required references and scripts: writing-good-tests.md
- Tool/runtime dependencies: Project's test runner (e.g., npm test, pytest).
- Overlap with other selected skills: With verification skills; primary for implementation.
- Mandatory behavior, approval rules, and subagent requirements: Watch fail then pass; delete any code written before test. Human approval for rare exceptions. No subagents.
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

### verification-before-completion
- Exact skill name: verification-before-completion
- Purpose: Evidence-before-claims. Fresh verification command output required before any success or completion assertion.
- Repository URL: https://github.com/obra/superpowers
- Exact SKILL.md path: skills/verification-before-completion/SKILL.md
- Full commit SHA inspected: 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- Applicable license: MIT
- Required references and scripts: None
- Tool/runtime dependencies: None
- Overlap with other selected skills: Complements TDD; primary for verification.
- Mandatory behavior, approval rules, and subagent requirements: Iron law on fresh evidence. No subagents required.
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

## Review, Security, Architecture

### code-review
- Exact skill name: code-review
- Purpose: Two-axis review (Standards vs Spec) of diff since fixed point, via parallel sub-agents with fresh contexts.
- Repository URL: https://github.com/mattpocock/skills
- Exact SKILL.md path: skills/engineering/code-review/SKILL.md
- Full commit SHA inspected: 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d
- Applicable license: MIT
- Required references and scripts: Supporting agents/ metadata (where present)
- Tool/runtime dependencies: git. Parallel subagents required. Optional issue tracker setup.
- Overlap with other selected skills: Primary for code review.
- Mandatory behavior, approval rules, and subagent requirements: Pin fixed point; spawn parallel Standards and Spec sub-agents. Human judgment on findings.
- Recommendation: adopt unchanged (or lightly adapt for team standards)
- Specific adaptations needed: Host-specific subagent invocation if required.

### security-and-hardening
- Exact skill name: security-and-hardening
- Purpose: Threat-model-first (STRIDE) hardening against OWASP, injection, auth, secrets, LLM risks, privacy.
- Repository URL: https://github.com/addyosmani/agent-skills
- Exact SKILL.md path: skills/security-and-hardening/SKILL.md
- Full commit SHA inspected: 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e (or consistent main)
- Applicable license: MIT
- Required references and scripts: references/hardening-patterns.md, security-checklist.md
- Tool/runtime dependencies: None
- Overlap with other selected skills: Primary for daily security/hardening; complements security-audit.
- Mandatory behavior, approval rules, and subagent requirements: Threat model first; three-tier boundaries (Always/Ask First/Never). Human approval for auth changes, new sensitive data. No subagents.
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

### security-audit
- Exact skill name: security-audit
- Purpose: Six-phase structured audit with coverage ledger, independent verification, machine-readable findings. Guidance mode by default; full audit only on explicit request.
- Repository URL: https://github.com/cloudflare/security-audit-skill
- Exact SKILL.md path: skills/security-audit/SKILL.md
- Full commit SHA inspected: c1c8a8c1471069fb0e188eeaff69b8e8db6564a8
- Applicable license: MIT
- Required references and scripts: HUNTING.md, RECONNAISSANCE.md, attack-class files, Node.js validators, schema
- Tool/runtime dependencies: Node.js for validators. Parallel subagents. OS-enforced sandbox for target code execution.
- Overlap with other selected skills: Primary for dedicated full audits.
- Mandatory behavior, approval rules, and subagent requirements: Independent verification; only confirmed boundary violations get severity. Explicit user request for full mode. Subagents required.
- Recommendation: adopt unchanged (defer full mode without sandbox)
- Specific adaptations needed: Sandbox config if supported.

### architecture-designer
- Exact skill name: architecture-designer
- Purpose: High-level system design, ADRs, patterns, NFRs, scalability, trade-offs.
- Repository URL: https://github.com/Jeffallan/claude-skills
- Exact SKILL.md path: skills/architecture-designer/SKILL.md
- Full commit SHA inspected: 078a25cc5bfd8011459be7b91d004e900c1d02d3
- Applicable license: MIT
- Required references and scripts: references/architecture-patterns.md, adr-template.md, database-selection.md, nfr-checklist.md, etc.
- Tool/runtime dependencies: None
- Overlap with other selected skills: Primary for architecture.
- Mandatory behavior, approval rules, and subagent requirements: Document ADRs with context and trade-offs. No subagents.
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

## Domain Skills

### api-and-interface-design
- Exact skill name: api-and-interface-design
- Purpose: Contract-first API and interface design, error semantics, boundary validation.
- Repository URL: https://github.com/addyosmani/agent-skills
- Exact SKILL.md path: skills/api-and-interface-design/SKILL.md
- Full commit SHA inspected: consistent with main (e.g., around eb07f19f52c2669f2364897aaa293e2aaddd7b1c)
- Applicable license: MIT
- Required references and scripts: Supporting patterns in references/
- Tool/runtime dependencies: None
- Overlap with other selected skills: Primary for general APIs; complements mcp-builder.
- Mandatory behavior, approval rules, and subagent requirements: Contract and boundary validation first. No subagents.
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

### sql-pro
- Exact skill name: sql-pro
- Purpose: SQL optimization, schema design, EXPLAIN/ANALYZE, indexing, dialect differences.
- Repository URL: https://github.com/Jeffallan/claude-skills
- Exact SKILL.md path: skills/sql-pro/SKILL.md
- Full commit SHA inspected: 078a25cc5bfd8011459be7b91d004e900c1d02d3
- Applicable license: MIT
- Required references and scripts: Optimization and design patterns in references/
- Tool/runtime dependencies: None
- Overlap with other selected skills: Primary for database work.
- Mandatory behavior, approval rules, and subagent requirements: Analyze plans; prefer set-based operations. No subagents.
- Recommendation: adopt unchanged
- Specific adaptations needed: Pair with stack-specific skills later if needed.

### accessibility
- Exact skill name: accessibility
- Purpose: Evidence-led WCAG 2.2 audit and improvement (POUR principles) using Lighthouse/axe-style checks.
- Repository URL: https://github.com/addyosmani/web-quality-skills
- Exact SKILL.md path: skills/accessibility/SKILL.md
- Full commit SHA inspected: afa8da942115f2961fdbfa80807ea0b232ff6c00
- Applicable license: MIT
- Required references and scripts: references/A11Y-PATTERNS.md, WCAG.md
- Tool/runtime dependencies: Optional Chrome DevTools MCP, Lighthouse CLI, or axe.
- Overlap with other selected skills: Primary for accessibility; complements frontend-design.
- Mandatory behavior, approval rules, and subagent requirements: Evidence-led when rendered page available. No subagents.
- Recommendation: adopt unchanged
- Specific adaptations needed: Fall back to checklist if live tools unavailable.

## Optional / Secondary
### frontend-design
- Exact skill name: frontend-design
- Purpose: Distinctive intentional visual design (palette, typography, layout) avoiding generic AI aesthetics.
- Repository URL: https://github.com/anthropics/skills
- Exact SKILL.md path: skills/frontend-design/SKILL.md
- Full commit SHA inspected: ca45fc496a3436251f191354091d557da31c15b5
- Applicable license: Apache-2.0
- Required references and scripts: None
- Tool/runtime dependencies: None
- Overlap with other selected skills: Primary for visual design.
- Mandatory behavior, approval rules, and subagent requirements: Two-pass plan/review then build; quality floor (responsive, focus, reduced motion).
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

### mcp-builder
- Exact skill name: mcp-builder
- Purpose: Guide for high-quality MCP servers that enable LLMs to interact with external services.
- Repository URL: https://github.com/anthropics/skills
- Exact SKILL.md path: skills/mcp-builder/SKILL.md
- Full commit SHA inspected: ca45fc496a3436251f191354091d557da31c15b5
- Applicable license: Apache-2.0
- Required references and scripts: reference/mcp_best_practices.md, language guides, evaluation.md
- Tool/runtime dependencies: MCP SDKs (TypeScript/Python), Node/Python for building.
- Overlap with other selected skills: Primary for MCP/tool integrations.
- Mandatory behavior, approval rules, and subagent requirements: 4 phases (research, implementation, review/test, evaluations).
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

## Unresolved Compatibility Questions
- Target host(s) and exact install path (global vs project; skills CLI vs plugin vs manual copy into ~/.claude/skills/ or .agents/skills/).
- Subagent support (required for code-review and security-audit).
- Sandbox availability and configuration for security-audit full mode.
- Availability of git, test runners, Node, and optional browser/MCP tools.
- Progressive disclosure behavior on the specific agent.

## Recommended Implementation Order
1. Core process: verification-before-completion, systematic-debugging, test-driven-development.
2. Daily security: security-and-hardening.
3. Code review: code-review.
4. Architecture: architecture-designer.
5. Domain: api-and-interface-design, sql-pro, accessibility (and frontend-design if visual work frequent).
6. Specialist: security-audit (full audits) and mcp-builder (tool integrations).

Installation note: Most support `npx skills add <repo> --skill <name>`. Pin inspected SHA for reproducibility. Portable instructions; host-specific only in install and tool examples. Firm mission/policies stay in project instructions.
