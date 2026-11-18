# 0008 — Consolidate the owner's skill repositories into WeaverSkills

- **Status:** accepted (scope and destination). Archiving the source repositories is not approved.
- **Date:** 2026-11-17
- **Decided by:** owner, in a Claude working conversation. Asked "can you consolidate all of them into one repo", then given two choices, the owner picked "Skill repos only" for scope and "WeaverSkills" for destination.
- **Engagement:** firm-wide

## Context

Skill material was spread across five places:

1. About 130 Claude plugins enabled in the owner's account, which loaded about 1,150 skill descriptions into every session and added eight competing startup instructions.
2. `WeaverSkills`, the firm's governed catalog (31 packages).
3. `georgia-criminal-defense-elite`, the owner's Georgia criminal-defense skill and its supporting application.
4. `elite-georgia-civil-litigation-strategist`, the owner's Georgia civil-litigation skill with its authority ledger.
5. `weaverlawos-agent-28-skill-library-controlled-improvement`, a design README for a WeaverLawOS agent that governs skill promotion.

Earlier in the same conversation the owner approved a three-tier plan: a small always-on plugin set, folder-scoped bundles in local Claude Code, and a cold library of everything else reached through one router skill.

## Decision

1. WeaverSkills is the single repository for the owner's skills.
2. Content arrives under a new top-level `imported/` folder, verbatim, with each source's commit recorded in `imported/README.md`:
   - `imported/plugin-library/`: the cold library (1,084 skills from 129 plugins, duplicates removed; 1,002 copied, 9 replaced by pointers to the same skill in the firm catalog, 73 listed only for license reasons).
   - `imported/repos/<repository>/`: snapshots of the three other repositories.
3. Nothing under `imported/` is a catalogued firm skill. Bringing a package into `skills/` and `catalog.json` follows `foundation/EVALUATION.md` as usual.
4. One new firm skill, `skills/operations/skill-library`, routes to the cold library.
5. `scripts/validate.py` skips relative-link checks under `imported/plugin-library/library/` only. Those verbatim copies link to plugin files that were not copied. All other checks, including the credential scan, still apply there. Three files that the credential scan rejects (documentation placeholders) are left out and listed in `imported/plugin-library/OMITTED.md`.
6. The source repositories stay as they are. Archiving or deleting them is Tier 2 (access and deletion) and needs a separate, named approval.

## Alternatives considered

- **A new `skill-library` repository.** Not chosen by the owner. It would also have needed the owner to create the repository, because this session cannot.
- **Putting plugin skills straight into `skills/` with catalog entries.** Rejected. It contradicts "Select skills individually" in FOUNDATION.md. It would also need provenance records for 1,013 packages and would claim a status none of them has earned.
- **Including the 43 WeaverLawOS agent and practice design repositories.** Offered and not chosen.
- **Exempting the cold library from the credential scan.** Rejected. Leaving out three files keeps the scan strict.

## Consequences

- The repository grows by about 87 MB, mostly the plugin library.
- The owner can switch off most plugins in the Claude account. The router skill finds dormant skills on demand. Switch them off only after this branch is merged, because the synced plugin files are the library's refresh source.
- `elite-georgia-civil-litigation-strategist` and `georgia-criminal-defense-elite` each keep their own validator and CI configuration inside their snapshot. Those workflows do not run from a subfolder, so the snapshots are not tested by GitHub Actions here. Promoting either skill into `skills/` is backlog item B-060.
- Edits now go to WeaverSkills. The original repositories become stale copies until they are archived (B-061).

## Evidence

- Library build and license table: `imported/plugin-library/README.md`, `imported/plugin-library/LICENSES.md`.
- Source commits: `imported/README.md`.
- Validator change and tests: `scripts/validate.py` (`LINK_CHECK_EXEMPT`), `scripts/test_validate.py` (three new tests).
