# Adaptation record — security-audit

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. The upstream license is MIT, which needs no per-file modification notice; the added section is still marked in place so readers can tell firm text from upstream text.

- **Upstream revision adapted from (full SHA):** c1c8a8c1471069fb0e188eeaff69b8e8db6564a8
- **Upstream license:** MIT (`LICENSE`, Copyright (c) 2025-2026 Cloudflare, Inc.)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Inserted a new section, "WeaverSkills availability gates", between "Operating modes" and "Platform terminology", with an HTML comment marking it as a WeaverSkills addition. Its first paragraph marks sandboxed execution (and parent-side evidence promotion) as unavailable unless the owner has recorded a named sandbox configuration with test evidence for every control; says how to tell (an agent's self-check cannot establish presence; network- or write-only restriction does not qualify); and requires source-only operation without `confirmed` verdicts until then. Its second paragraph marks full audit mode as written unavailable without delegated agents, permits a sequential single-agent run only after the user accepts it, and requires that run to be labelled incomplete and "not independent"; it also asks that same-model fresh agents be described as context-separated review. No upstream text was removed or reworded; the full-mode instructions remain and are gated. | Firm rules: sandbox-dependent modes must stay unavailable until enforcement exists, and WeaverSkills has no verified OS-enforced sandbox; upstream lets the agent itself judge whether controls can be enforced (`RECONNAISSANCE.md` Agent 1d item 6). Upstream requires delegated, "fresh", "independent" agents (`SKILL.md` "Never skip independent review", README "parallel sub-agents") with no stated fallback; FOUNDATION.md says role prompts alone do not establish independent verification. | 2026-10-31 | Claude (claude-opus-5-5), inspection subagent |
| 2 | `SKILL.md` (availability gates) | Made the gates portable: they apply wherever the skill is used; sandboxed execution is available only when the person who authorized the audit supplies the sandbox configuration and enforcement evidence (previously: a WeaverSkills decision or engagement record); independence wording no longer cites the firm's standard. | Owner repair brief (2026-10-31): a copied package must not depend on WeaverSkills records to keep its boundaries. | 2026-10-31 | Claude (lead), targeted repairs |

No other package file was changed. `LICENSE`, the domain companions, the phase files, `report-schema.json`, and the four `.cjs` files are byte-identical to upstream.

## Upstream changes since adaptation

None recorded. When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
