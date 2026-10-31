# Handoff — Researched skills import

- **Status:** closed (2026-10-31: resumed by the same Claude session for the targeted repairs; remaining actions carried by handoffs/2026-10-31-targeted-repairs.md)
- **From → to:** Claude cloud session → owner (review, Tier 2 decisions), then ChatGPT/Codex or a later Claude session (evaluation, Codex check)
- **Date:** 2026-10-31

## Engagement and objective

Firm-wide. Turn the supplied research (two identical skills manifests, the remaining-skills manifest, the Aetherworks ZIP, and the enterprise catalog report) into usable, traceable skill packages without changing the firm's identity or adopting the research's recommendations as defaults.

## Scope

Retrieval, inspection, bounded adaptation, cataloguing, a deduplicated candidate register, a tools register, loading instructions, and structural verification. Out of scope: merging, releases, Dropbox writes, Supabase, installing skills in any consuming project, building proposed custom skills.

## Requirements and established decisions

- Owner brief "WeaverSkills — implement researched skills" (2026-10-31) and its path correction (`skills/<category>/<skill-name>/SKILL.md`).
- Decision 0001 (accepted); decision 0002 (proposed in PR #2).
- Lead-agent judgments recorded in package CHANGES.md files, notably: `code-review` renamed `two-axis-code-review` (collision with Claude Code's built-in `/code-review`); obra test-driven-development kept as primary TDD skill; systematic-debugging as primary debugging skill.

## Relevant sources and context

- Inputs, hashes, archive contradictions, and how the archive's four custom skills were reconciled: `sources/inputs/2026-10-31-research/README.md`.
- Register (52 candidates, dispositions and reasons): `sources/candidates.md`. Tools: `sources/tools.md`.
- Per-package evidence: `skills/VERIFICATION.md`; each package's `INSPECTION.md`, `CHANGES.md`, `UPSTREAM.json`.
- Loading: `skills/LOADING.md` (docs read 2026-10-31; Claude Code behavior observed).

## Locations

- Repository: https://github.com/mountainjusticelaw-spec/WeaverSkills
- Branch: `claude/weaverskills-foundation-byneh5` (draft PR #2)
- Base revisions: `main` at `030657d7ed959c747904d587c5895cf1b775d44a`; PR #2 head before this work `99bf8c17063c40e5e4194b3926ed7637a77d9874`
- Final revision: the PR head commit that adds this handoff (see PR #2)
- Commits in this work: `523480f` (tooling, inputs, tools register, reconciled firm skills), `4509295` (12 packages), `4895aa9` (9 packages and rename), `1630105` (performance-optimization), and the records commit adding this file
- Upstream clones used for retrieval (session scratch only, not persisted): re-create with `git clone --filter=blob:none` and the SHAs in `sources/candidates.md`

## Work completed and supporting evidence

- 22 upstream packages retrieved byte-for-byte at verified full SHAs with `scripts/upstream.py retrieve`; every reported SHA and path in the manifests verified; the approximate `eb07f19` resolved and found identical.
- Each package read in full by an inspector; nothing executed during inspection. 14 adapted (each change in CHANGES.md; `scripts/upstream.py diff` reproduces the comparison), 8 unchanged.
- Validator extended (provenance hashes, declared changes, license presence, evidence paths, block-scalar frontmatter); 29 tests pass; CI green on each pushed commit.
- Syntax-only checks pass for all 7 package scripts. security-audit's supplied tests: 65/65 pass on Node 22.23.4 (scratch copy).
- Claude Code 2.1.316 in scratch projects: flat copies of all 29 skills discovered; category-nested copies not discovered; `claude plugin validate` checks no skills (documented in LOADING.md and a lesson).
- Not done: no evaluation runs; no Codex test; no installation; no Dropbox write.

## Open questions and blockers

1. Dropbox: no "AI skills" folder exists under `00_WeaverLawOS` (re-checked); owner to name or create one, then approve a release and its publication (B-002).
2. Vercel skills state "MIT" without a license file or copyright notice: accept with attribution, or keep deferred (B-030).
3. CC BY-SA 4.0 share-alike reference material (Sentry security-review): allowed in distributed packages or not (B-034).
4. Persona lines in imported skills (B-035).
5. Decision 0002, especially catalog status for adapted upstream packages at `structurally-checked`.

## Expected next output

Evaluation results (B-003) for the six highest-use skills named in STATUS.md, and the Codex discovery check (B-008).

## Acceptance criteria

- Each evaluated skill's critical cases run on a named platform and model, judged by someone who did not build or adapt it; results recorded in `evals/results.md`; catalog status updated only where the bar is met.
- Codex check records discovery and `$name` invocation for at least two skills, and LOADING.md is updated with what was observed.
- `python3 scripts/validate.py` and the unit tests pass.

## Dependencies and responsibility

- Owner: PR review and merge; items 1-5 above; branch protection (B-005); setup script (B-004).
- Codex: a good independent judge for evaluations of Claude-adapted packages.

## Applicable authorization

The owner's brief authorized internal retrieval, inspection, packaging, adaptation, branch changes, and checks. No Tier 2 action was taken or approved: no merge, release, Dropbox write, installation into a consuming project, access change, or external communication. Model usage beyond the session itself: three headless Claude Code runs in scratch projects for the discovery check (one stopped at its turn limit; the two completed runs reported about $0.28 each).
