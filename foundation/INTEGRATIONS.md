# Integration Requirements

Version: 1.0.0 (incorporated into `main` through PR #2 on the owner's instruction of 2026-10-31, [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md); incorporation is not owner adoption of each item, see [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md))

Requirements for the three systems named in [FOUNDATION.md](FOUNDATION.md) "Repositories, Storage, and Connections". GitHub is in use. Dropbox and Supabase are **not connected to any WeaverSkills workflow yet**; this file documents what must be true before they are, and what was observed when they were checked.

Nothing here grants access. Changing access, scopes, keys, or credentials is Tier 2 ([AUTHORIZATION.md](AUTHORIZATION.md) item 5). Creating billable resources is Tier 2 item 6. Writing the Dropbox mirror is Tier 2 item 2.

## Summary

| System | Role | Stage | State on 2026-10-31 |
|---|---|---|---|
| GitHub `mountainjusticelaw-spec/WeaverSkills` | Authoritative source | 1 (now) | In use. Private. CI runs validator and tests on PRs. |
| Dropbox | Published mirror of releases | 2 (first release) | Connector reachable from a Claude session; target folder **not verified** (see below). |
| Supabase | Searchable index and operational records | 3 (on recorded trigger) | Connector reachable; **no WeaverSkills project exists**. |

## GitHub (Stage 1, in use)

- **Authority:** `main` controls when records disagree.
- **Access needed:** read/write to this one repository for agents doing Tier 1 work (branches, commits, PRs). Agents never need admin, settings, or other repositories.
- **CI:** [`.github/workflows/validate.yml`](../.github/workflows/validate.yml) runs on every PR and on pushes to `main`.
- **Recommended owner settings (Tier 2, owner action):** protect `main` (require PR and passing `validate` check; no force-push). This makes "never commit to main" enforceable rather than a convention.
- **Releases (Stage 2):** tag `<skill-name>/v<semver>` on `main` only, per FOUNDATION "Releases".

## Dropbox (Stage 2: published mirror)

### What was observed (2026-10-31, Claude session, read-only)

Method: Dropbox connector `who_am_i`, title-only searches for "skills" and "AI" under `/00_WeaverLawOS`, and non-recursive folder listings of the paths below. No file contents were opened and nothing was written. Client matter folders were not opened.

- **Verified:** the connector authenticates as the owner's account on a team account. `/00_WeaverLawOS` exists.
- **Verified:** no folder whose name contains "skills" exists under `/00_WeaverLawOS` (title search; folders named otherwise could still be the intended one).
- **Verified:** folders whose names contain "AI":
  - `/00_WeaverLawOS/06_Training/04_AI_Agent_Guides` (empty)
  - `/00_WeaverLawOS/05_WorkSpace/00d_AI_Drafts` (empty)
  - `/00_WeaverLawOS/LEGAL_INTELLIGENCE/GEORGIA_CIVIL_LITIGATION/10_RESEARCH_LEDGER_AND_HISTORY/AI_CAPABILITY_REGISTER` (law-office research record; not a skills folder)
- **Verified:** the owner's projects area `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects` exists and holds one unrelated project folder; no AI skills folder.
- **Observed, not read:** law-office practice folders contain `08_PROPOSED_SKILL_UPDATES` registers. These belong to the law-office engagement. They may become a feedback channel (FOUNDATION "Shared Skill Access") but were not imported.

**Re-check (2026-10-31, later the same day):** title-only folder searches for "skill" and "projects" across the account. Under `00_WeaverLawOS` the only projects area is `05_WorkSpace/01_George Weaver Jr/04_Projects` (one unrelated project folder, no skills folder); the only skill-named folders there are law-office `08_PROPOSED_SKILL_UPDATES` and `09_VERIFIED_SKILL_UPDATES` registers. Skill-named folders exist elsewhere in the account (outside `00_WeaverLawOS`, for example under the owner's personal folder and an admin portal); they are not the named destination and were not opened. Client matter folders that matched the search terms were not opened or recorded.

**Third check (2026-10-31, after the owner instructed publication):** title-only folder search for "skills" across the account. Results unchanged: under `00_WeaverLawOS` only the law-office skill-update registers match; the skill-named folders elsewhere (the owner's personal folder, a `WeaverLawOS-clean` copy, an admin portal standards folder) are outside the named destination and were not opened or written. Nothing was written to Dropbox.

**Conclusion:** the "existing AI skills folder" named in the instructions was not found. **Open question for the owner:** which folder is it? Options: (a) a folder not matched by these searches, (b) one of the empty AI folders above, (c) a new folder the owner names. Per FOUNDATION, no competing folder will be created; the answer gets recorded as a decision before Stage 2.

### Requirements before first publish

1. Owner confirms the exact folder path; record it in `decisions/`.
2. Access scope: write access limited to that folder if the platform allows; otherwise the publishing agent writes only there and each publish is Tier 2 approved.
3. Layout inside the confirmed folder (proposal):
   ```
   <AI skills folder>/
     CATALOG.md                      generated from catalog.json at the release revision
     <category>/<skill-name>/
       CURRENT.md                    which release is current, and its status
       <skill-name>@<version>/       exact copy of skills/<category>/<skill-name> at the tag
   ```
4. Publish only from a release tag; record in the release notes the source revision, status at release, and evaluation results relied on.
5. Never edit the mirror directly. Edits found there are treated as feedback and brought back through a PR.
6. Verification after publish: list the written folder and compare file names and sizes against the tag.

## Supabase (Stage 3: index and operational records)

### What was observed (2026-10-31, Claude session, read-only)

Method: Supabase connector `list_projects` only. No queries were run against any database.

- **Verified:** the connector reaches the owner's Supabase organization, which has two projects, both **inactive**, neither named for WeaverSkills. One belongs to an unrelated engagement and must not be reused for firm records.
- **Conclusion:** no WeaverSkills Supabase project exists. Creating one is Tier 2 (a new resource that may bill).

### Adoption trigger (from FOUNDATION staging)

Adopt when at least one is true and recorded in a decision: catalog search through `catalog.json` and repository search becomes impractical (rough guide: dozens of skills across several consuming projects); cross-skill dependency questions recur; or the improvement backlog from consuming projects outgrows `BACKLOG.md`.

### Requirements

1. **Derived only.** The database is rebuilt from `catalog.json` and repository records by a sync script. Nothing is authored there first. If it disagrees with GitHub `main`, GitHub wins and the sync overwrites.
2. **Dedicated project** for WeaverSkills (owner approval: creation, region, plan).
3. **Keys:** the service-role key lives only in a platform secret store (cloud-environment secret or CI secret), never in the repository, skill packages, or environment variables visible to other users. Read-only consumers use the publishable key with row-level security.
4. **Row-level security on every table**; consuming projects read only published records; engagement records readable only by the owner.
5. **No confidential client material**, same as the repository.
6. **Sync is a recorded act:** each sync logs the source commit SHA it was built from.

### Draft schema (proposal, not applied)

| Table | Key fields | Source in repo |
|---|---|---|
| `skills` | name, category, status, engagement, source_type, current_version | `catalog.json` |
| `skill_versions` | skill, version, git_tag, source_revision, status_at_release, released_at | release tags and notes |
| `skill_sources` | skill, upstream_url, revision, license | `catalog.json` source block |
| `evaluations` | skill, version, run_date, platform, model, judge, case_id, result, note | `evals/results.md` |
| `dependencies` | skill, depends_on, kind (skill, tool, connector, binary) | skill frontmatter or catalog (to add) |
| `engagements` | name, status, objective (no client facts) | `engagements/*/README.md` |
| `improvement_requests` | id, skill, requested_by_project, summary, status, linked_pr | `BACKLOG.md` or issues |
| `sync_log` | synced_at, source_commit, rows_written | written by sync script |

The sync script and its tests are backlog work for Stage 3, not now.

## Credentials (all systems)

- Never commit keys, tokens, or connection strings. `scripts/validate.py` scans for common key formats; it is a backstop, not a guarantee.
- Request the narrowest scope that does the job, and only when a task needs it.
- Connector authorizations are per platform and per session. Document which connector a step needs; do not assume the other platform has it.
