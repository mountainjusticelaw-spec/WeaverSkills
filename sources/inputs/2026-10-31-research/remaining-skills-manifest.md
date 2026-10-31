# Remaining / Specialist Skills Manifest
## Deferred for Later Addition (after initial core bundle)

These skills were shortlisted during research but deferred from the initial 10+2 primary bundle. They cover secondary domains (documentation, observability, performance, migrations, etc.). Adopt as needed once the core process, review, security, and domain skills are in place. Research only; no installs performed.

### 1. documentation-and-adrs (docs primary)
- Exact skill name: documentation-and-adrs
- Purpose: Capture the “why” behind decisions via Architecture Decision Records (ADRs) and context documentation. Keeps technical decisions discoverable and justified.
- Repository URL: https://github.com/addyosmani/agent-skills
- Exact SKILL.md path: skills/documentation-and-adrs/SKILL.md
- Full commit SHA inspected: 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e (or pin at install)
- Applicable license: MIT
- Required references and scripts: ADR templates and examples in references/
- Tool/runtime dependencies: None
- Overlap with other selected skills: Complements architecture-designer; primary for documentation hygiene.
- Mandatory behavior, approval rules, and subagent requirements: Document context, decision, and consequences. No subagents required.
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

### 2. observability-and-instrumentation (reliability primary)
- Exact skill name: observability-and-instrumentation
- Purpose: Structured logs, RED/USE metrics, distributed tracing, and symptom-based alerting written alongside features. Focuses on production reliability signals.
- Repository URL: https://github.com/addyosmani/agent-skills
- Exact SKILL.md path: skills/observability-and-instrumentation/SKILL.md
- Full commit SHA inspected: 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e (or pin at install)
- Applicable license: MIT
- Required references and scripts: references/observability-checklist.md
- Tool/runtime dependencies: None (integrates with existing observability stacks)
- Overlap with other selected skills: Complements security-and-hardening and verification; primary for production monitoring.
- Mandatory behavior, approval rules, and subagent requirements: Instrument at feature boundaries; prefer symptom-based alerts. No subagents required.
- Recommendation: adopt unchanged
- Specific adaptations needed: Align with existing logging/metrics platforms if any.

### 3. core-web-vitals (frontend performance primary)
- Exact skill name: core-web-vitals
- Purpose: Evidence-led optimization of LCP, INP, and CLS using both field (CrUX) and lab data. Prioritizes user-centric performance metrics.
- Repository URL: https://github.com/addyosmani/web-quality-skills
- Exact SKILL.md path: skills/core-web-vitals/SKILL.md
- Full commit SHA inspected: afa8da942115f2961fdbfa80807ea0b232ff6c00 (or pin at install)
- Applicable license: MIT
- Required references and scripts: CWV checklists and patterns
- Tool/runtime dependencies: Optional Lighthouse, PageSpeed Insights, CrUX, or browser DevTools
- Overlap with other selected skills: Complements accessibility and frontend-design; primary for Core Web Vitals.
- Mandatory behavior, approval rules, and subagent requirements: Evidence-led measurements before and after changes. No subagents required.
- Recommendation: adopt unchanged
- Specific adaptations needed: Fall back to lab-only if field data unavailable.

### 4. performance (broader web performance)
- Exact skill name: performance
- Purpose: Evidence-led loading and runtime performance optimization covering critical rendering path, bundle size, caching, and runtime costs.
- Repository URL: https://github.com/addyosmani/web-quality-skills
- Exact SKILL.md path: skills/performance/SKILL.md
- Full commit SHA inspected: afa8da942115f2961fdbfa80807ea0b232ff6c00 (or pin at install)
- Applicable license: MIT
- Required references and scripts: Performance patterns and checklists
- Tool/runtime dependencies: Optional Lighthouse or browser profiling tools
- Overlap with other selected skills: Overlaps with core-web-vitals; use core-web-vitals for focused CWV work, this for broader optimization.
- Mandatory behavior, approval rules, and subagent requirements: Measure before optimizing. No subagents required.
- Recommendation: adopt or defer in favor of core-web-vitals unless broader needs exist
- Specific adaptations needed: None.

### 5. greenfield-migration (data migration / reconciliation / rewrite)
- Exact skill name: greenfield-migration
- Purpose: Plan and execute greenfield rewrites with full inventory, parity checks, data migration/reconciliation, identity mapping, cutover, and rollback strategies.
- Repository URL: https://github.com/bikundo/greenfield-migration-skill
- Exact SKILL.md path: SKILL.md
- Full commit SHA inspected: cf89717b82fba07bf67dc3bc53c05ca2cbdbfe08 (or pin at install)
- Applicable license: MIT
- Required references and scripts: Migration checklists and reconciliation patterns
- Tool/runtime dependencies: None (process guidance)
- Overlap with other selected skills: Complements architecture-designer and sql-pro for large rewrites.
- Mandatory behavior, approval rules, and subagent requirements: Inventory and parity before cutover; explicit rollback plan. Human approval for production cutover.
- Recommendation: adopt unchanged (or adapt for specific migration needs)
- Specific adaptations needed: Customize inventory templates to the source/target systems.

### 6. frontend-design (visual design — already noted as optional in core)
- Exact skill name: frontend-design
- Purpose: Distinctive intentional visual design (palette, typography, layout) avoiding generic AI aesthetics.
- Repository URL: https://github.com/anthropics/skills
- Exact SKILL.md path: skills/frontend-design/SKILL.md
- Full commit SHA inspected: ca45fc496a3436251f191354091d557da31c15b5
- Applicable license: Apache-2.0
- Required references and scripts: None
- Tool/runtime dependencies: None
- Overlap with other selected skills: Primary for visual design; complements accessibility.
- Mandatory behavior, approval rules, and subagent requirements: Two-pass plan/review then build; quality floor (responsive, focus, reduced motion).
- Recommendation: adopt unchanged
- Specific adaptations needed: None.

### 7. mcp-builder (integrations/tools — already noted as optional in core)
- Exact skill name: mcp-builder
- Purpose: Guide for high-quality MCP servers that enable LLMs to interact with external services.
- Repository URL: https://github.com/anthropics/skills
- Exact SKILL.md path: skills/mcp-builder/SKILL.md
- Full commit SHA inspected: ca45fc496a3436251f191354091d557da31c15b5
- Applicable license: Apache-2.0
- Required references and scripts: reference/mcp_best_practices.md, language guides, evaluation.md
- Tool/runtime dependencies: MCP SDKs (TypeScript/Python), Node/Python for building.
- Overlap with other selected skills: Primary for MCP/tool integrations; complements api-and-interface-design.
- Mandatory behavior, approval rules, and subagent requirements: 4 phases (research, implementation, review/test, evaluations).
- Recommendation: adopt when needed
- Specific adaptations needed: None.

## Notes on Gaps
- RAG evaluation, retrieval quality, and prompt evaluation skills: no single strong primary inspected in the initial research pass. Custom skill or further research recommended if needed.
- Cloud-provider-specific skills (AWS/GCP/Azure patterns): none selected; pair domain skills with official provider docs or custom skills.
- Identity / auth deep-dive beyond security-and-hardening: covered at high level; specialist skill would be custom if required.

## Recommended Addition Order (after core bundle)
1. documentation-and-adrs (low risk, high documentation value)
2. observability-and-instrumentation
3. core-web-vitals (or performance)
4. greenfield-migration (when a rewrite or data migration is planned)
5. frontend-design and mcp-builder as project needs arise

Installation note: Prefer `npx skills add <repo> --skill <name>`. Pin SHAs for reproducibility. Firm policies and mission remain in project instructions; these skills supply technical methods only.
