# Integration Requirements

Version: 1.0.0 (incorporated into `main` through PR #2 on the owner's instruction of 2026-10-31, [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md); incorporation is not owner adoption of each item, see [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md))

Requirements for the three systems named in [FOUNDATION.md](FOUNDATION.md) "Repositories, Storage, and Connections". GitHub is in use. Dropbox is in use as a storage folder since 2026-10-31 ([decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md)). Supabase is **not connected to any WeaverSkills workflow yet**. This file documents requirements and what was observed when each was checked.

Nothing here grants access. Changing access, scopes, keys, or credentials is Tier 2 ([AUTHORIZATION.md](AUTHORIZATION.md) item 5). Creating billable resources is Tier 2 item 6. Adding new files or version folders to the Dropbox AI skills folder is Tier 1 under decision 0005; overwriting, moving, or deleting there is Tier 2 item 4.

## Summary

| System | Role | Stage | State on 2026-10-31 |
|---|---|---|---|
| GitHub `mountainjusticelaw-spec/WeaverSkills` | Authoritative source | 1 (now) | In use. Private. CI runs validator and tests on PRs. |
| Dropbox | Storage and reference resource (decision 0005) | 2 (begun 2026-10-31) | Folder verified; 30 versions of all 29 catalog packages stored with records, byte-verified except four security-audit files (see below). |
| Supabase | Searchable index and operational records | 3 (on recorded trigger) | Connector reachable; **no WeaverSkills project exists**. |

## GitHub (Stage 1, in use)

- **Authority:** `main` controls when records disagree.
- **Access needed:** read/write to this one repository for agents doing Tier 1 work (branches, commits, PRs). Agents never need admin, settings, or other repositories.
- **CI:** [`.github/workflows/validate.yml`](../.github/workflows/validate.yml) runs on every PR and on pushes to `main`.
- **Recommended owner settings (Tier 2, owner action):** protect `main` (require PR and passing `validate` check; no force-push). This makes "never commit to main" enforceable rather than a convention.
- **Releases (optional):** tag `<skill-name>/v<semver>`, per FOUNDATION "Releases". Not required for Dropbox storage (decision 0005). Cloud sessions may be unable to push tags (observed 2026-10-31: HTTP 403 from the session's git access policy); the owner can create a tag in GitHub instead.

## Dropbox (Stage 2: storage folder)

### Current state (2026-11-01)

- **Location (verified):** `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills`, created by ChatGPT on the owner's instruction (not by this session). Verified again before the 2026-11-01 batch.
- **Role:** storage and potential intelligence resource, not publication ([decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md)).
- **Layout and rules:** each version in its own `<category>/<skill>/<skill>@<version>/` folder, never overwritten; `RECORDS/` beside it holds the stage, provenance, license, dependencies, evidence, storage notes, and SHA-256 per file; `WEAVERSKILLS-INDEX.md` at the top lists what is stored, and earlier index versions are kept in the top-level `RECORDS/` folder. List the target before writing. Label each item's stage (candidate, draft, structurally checked, evaluated).
- **Stored (30 versions of 29 catalog packages; stage of all: structurally checked; behavioral effectiveness not established; destination-host installation not verified):**

  | Batch | Versions | Source revision |
  |---|---|---|
  | 2026-10-31 | idea-assessment 0.3.0; verification-before-completion 0.1.0; systematic-debugging 0.1.0; plus the first pilot record in `consulting/idea-assessment/RECORDS/` | `f3863de2f10fd94dc889ffb10b8f28c1cca8a1ae` (idea-assessment 0.3.0; on `main` since the PR #4 merge); `885b53747992622e32a119d3c7fe58d9487e7ed8` (the other two) |
  | 2026-11-01 (B-045) | the other 26 catalog packages at their catalog versions, and idea-assessment 0.3.1 beside 0.3.0 (27 versions, 226 package files, 54 record files) | `3417af01a9bce953227100e8b5969df8cd229052` (`main`) |

  Per-version paths, origins, licenses, and records: `WEAVERSKILLS-INDEX.md` in the folder.

- **Verification (2026-11-01 batch):** 276 of the 280 files written match their source exactly (Dropbox `content_hash` and size against hashes computed from the bundle built at `3417af0`), checked by the uploading agents, again by a separate verification agent over all 280 files, and by this session on 25 of them. The new index (11,908 bytes) and the security-audit note were also checked. The 36 files from 2026-10-31 were verified when written (decision 0005).
- **Incomplete: `security-audit@0.2.0`.** Four of its 26 package files are not stored correctly: `validate-findings.cjs` is stored with decoded escape sequences (28,782 bytes instead of 28,806), and `validate-coverage-ledger.cjs`, `validate-coverage-ledger.test.cjs`, and `validate-findings.test.cjs` are not stored. A note in its `RECORDS/` and the index say so; the repository copy is authoritative. Cause: the connector's text-file tool turns literal `\uXXXX` text into characters ([lesson](../knowledge/lessons/2026-11-01-dropbox-text-upload-decodes-unicode-escapes.md)). Completing it needs a byte-preserving route and the owner's approval to replace the mismatched file (BACKLOG B-054).
- **Storage notes in six records:** core-web-vitals and performance link to each other as siblings (install together; the links do not resolve inside the storage layout); accessibility's firm records quote a removed upstream link; engagement-handoff, institutional-learning, and skill-creation-improvement mention repository documents in plain text (B-040).
- **Not stored:** the candidate register and research inputs (B-045, remaining scope). No catalog package was skipped.
- **Other items in the folder:** `research/evidence-ingest/` and `research/evidence-ingest-legal/` were stored by the separate `skill/evidence-ingest` work stream (not merged into `main` on 2026-11-01). This batch did not read into or change them.
- **Tooling:** written through the Dropbox connector's text-file tool, which keeps no file permissions (none of the stored scripts is executable in git) and decodes literal `\uXXXX` sequences (see above). A repository script that builds storage bundles is BACKLOG B-009; indexing is B-046.

### Earlier checks (history)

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

**Conclusion at the time:** the "existing AI skills folder" was not found, and no competing folder was created. **Resolved** the same day: the owner had ChatGPT create the folder and named it (decision 0005).

### Original publication requirements (superseded in part by decision 0005)

Kept for history. Items 1, 3 (layout, now with `RECORDS/` instead of `CURRENT.md`), 5, and 6 still apply. Item 4 (publish only from a release tag) and the Tier 2 approval for each write in item 2 no longer apply to storage.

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
