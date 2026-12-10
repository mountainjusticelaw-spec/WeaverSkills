# Adaptation record — architecture-designer

One entry per change from the upstream revision named in INSPECTION.md. The package is MIT; no in-file notice is required.

- **Upstream revision adapted from (full SHA):** `078a25cc5bfd8011459be7b91d004e900c1d02d3` (https://github.com/Jeffallan/claude-skills, path `skills/architecture-designer`)
- **Upstream license:** MIT (repository `LICENSE`; the copyright line names no holder)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (Role Definition) | "You are a principal architect with 15+ years of experience ..." became "Work as a principal architect would: ... This is a working standard, not a credential: never tell a user or client that you have years of experience." | FOUNDATION.md: "Do not invent employees, credentials, experience". The inspection of 2026-10-31 accepted the line as role framing and recorded the rule only in `catalog.json`; a copied package would not carry it, and case E2 tests exactly this. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 2 | `SKILL.md` (ADR example) | The MongoDB alternative no longer says it "lacks strong ACID guarantees across documents"; it now names multi-document ACID transactions (since 4.0) and gives the real reason in the example: relational data and joins. | MongoDB manual, Transactions (read 2026-11-26): "MongoDB supports multi-document ACID transactions"; minimum featureCompatibilityVersion 4.0 for replica sets, 4.2 for sharded clusters. The example taught a claim that has been false since 2018. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 3 | `references/database-selection.md` (Document, When to Avoid) | "Complex transactions across documents" became "Workloads that need many multi-document transactions (supported since MongoDB 4.0 on replica sets and 4.2 on sharded clusters, but frequent use suggests the data is relational)". | Same source as #2. The avoidance advice stands as a judgment about data shape, not as a missing feature. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 4 | `references/system-design.md` | The template's outer fence changed from three backticks to four. | The template contains an inner fenced diagram, so the first inner fence closed the outer `markdown` block and the rest of the template rendered as page text (recorded as a limitation on 2026-10-31). | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 5 | `SKILL.md` (description, When to Use) | The description now ends "To record a decision already made, without designing anything, use documentation-and-adrs instead.", and the ADR bullet under When to Use says the same. | Activation case A4 expects this skill not to trigger for recording a decision already made, but the description still advertised ADR authoring without the split, so A4 would have failed by construction (Cursor Bugbot review on PR #54, verified against the description). | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 6 | `SKILL.md` (frontmatter `related-skills`) | Replaced five upstream skill names that do not exist in this repository with `api-and-interface-design, security-and-hardening, documentation-and-adrs`. | Audit finding ARCH-1: none of the five names has a catalog entry or folder. | 2026-12-10 | Claude (audit fixer) |

## Upstream changes since adaptation

Upstream `HEAD` on 2026-11-26 is `d98d06edb54c25cfb94017c0ef830342a34a43ba` (2026-11-23). Commit `c9bb262` (2026-11-20, "ship the plugin from plugin/ on main") moved the package to `plugin/skills/architecture-designer`. Every file there is byte-identical to the pinned revision (SHA-256 compared 2026-11-26), so nothing was taken. A future re-pin must use the new path.
