# Inspection record — performance-optimization

- **Upstream URL:** https://github.com/addyosmani/agent-skills
- **Path in upstream repository:** skills/performance-optimization (plus repository-root references/performance-checklist.md)
- **Revision inspected (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude (lead agent of the import session). Note: the same agent adapted the package, so this is not an independent inspection.
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 267 lines |
| references/optimization-patterns.md | yes | 250 lines |
| references/performance-checklist.md | yes | 239 lines; from repository root |
| LICENSE | yes | MIT |

Files present but not read: none. Upstream evaluation fixtures for this skill were not retrieved or read.

## License

- Governing license file and exact name: `LICENSE` (copied from repository root), MIT License.
- Copyright notice: Copyright (c) 2025 Addy Osmani.
- Third-party text inside the package: none identified; code samples are short illustrations.
- Compatible with the firm's license policy: yes.

## Dependencies and environment

- Required: none to load or follow the method.
- Optional: Chrome DevTools or Chrome DevTools MCP; Lighthouse and Lighthouse CI, bundle analyzers, bundlesize via `npx` (unpinned third-party packages, run only with the host's normal command approval); the `web-vitals` library; an APM or query log; a non-production database for `EXPLAIN ANALYZE`.
- Network: only for optional tools and field-data sources (CrUX).
- Credentials: none required; database credentials only for a non-production database the user provides.
- Sibling skills: none referenced by name except itself. Related: `performance` and `core-web-vitals` (web front-end), `sql-pro` (query tuning), `observability-and-instrumentation` (regression guards).

## Scripts

None.

## Instruction conflicts and risks

| Quote | Conflict | Handling |
|---|---|---|
| "`EXPLAIN ANALYZE` is the measurement" and "Re-run `EXPLAIN ANALYZE` after" | Executes the statement; could touch production data | Adapted: non-production safeguard (CHANGES.md row 2) |
| "Set budgets and enforce them: JavaScript bundle: < 200KB ... Lighthouse Performance score: ≥ 90" | Fixed numbers could be read as mandatory firm policy | Adapted: labelled as example starting budgets (CHANGES.md row 3) |
| `../../references/performance-checklist.md` | Path outside the package | Adapted: file retrieved into the package and links fixed (rows 1 and 4) |
| "Neutral is a revert" | Applies to changes made in the current optimization attempt, not to existing work | Compatible; no change |
| `npx lighthouse ...`, `npx bundlesize`, `npx --package=@lhci/cli lhci autorun` | Unpinned third-party code | Accepted as a limitation; optional and subject to host approval |

## Relation to other imported skills

Its front-end half overlaps `performance` and `core-web-vitals` (addyosmani/web-quality-skills); use those for web front-end audits. Its distinct value is backend and database work (N+1 queries, plan-based indexing, connection pools, cache design and stampede protection) and the strict measure, keep-or-revert, and attempt-log discipline.

## Conclusion

Adapt (see CHANGES.md). Suitable as the firm's general and backend performance skill.
