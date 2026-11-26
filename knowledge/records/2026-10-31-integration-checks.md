# Integration checks and Dropbox storage log, 2026-10-31 to 2026-11-01

Moved word for word from `foundation/INTEGRATIONS.md` 1.0.0 on 2026-11-26 (decision 0014), so the foundation file holds rules only. These are dated observations, not rules; the rules are in [INTEGRATIONS.md](../../foundation/INTEGRATIONS.md). Current state: [STATUS.md](../../STATUS.md) "Integrations". Relative links below were adjusted for the new location; no other text changed.

## Dropbox

### Current state (2026-10-31)

- **Location (verified):** `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills`, created by ChatGPT on the owner's instruction (not by this session). A fresh non-recursive listing showed 12 empty category folders and no files.
- **Role:** storage and potential intelligence resource, not publication ([decision 0005](../../decisions/0005-dropbox-ai-skills-folder-is-storage.md)).
- **Layout and rules:** each version in its own `<category>/<skill>/<skill>@<version>/` folder, never overwritten; `RECORDS/` beside it holds the stage, provenance, license, dependencies, evidence, and SHA-256 per file; `WEAVERSKILLS-INDEX.md` at the top lists what is stored. List the target before writing. Label each item's stage (candidate, draft, structurally checked, evaluated).
- **Stored:**

  | Path under `AI skills/` | Source revision | Stage |
  |---|---|---|
  | `consulting/idea-assessment/idea-assessment@0.3.0/` | `f3863de2f10fd94dc889ffb10b8f28c1cca8a1ae` (on `main` since the PR #4 merge `0ed0dbc`) | structurally checked; behavioral effectiveness not established; destination-host installation not verified |
  | `engineering/verification-before-completion/verification-before-completion@0.1.0/` | `885b53747992622e32a119d3c7fe58d9487e7ed8` (`main`) | same |
  | `engineering/systematic-debugging/systematic-debugging@0.1.0/` | `885b53747992622e32a119d3c7fe58d9487e7ed8` (`main`) | same |
  | `consulting/idea-assessment/RECORDS/pilot-2026-10-31-three-skills.md` | `f3863de` copy of `knowledge/pilots/2026-10-31-three-skills/README.md` | pilot evidence (builder judge; not an evaluation) |

- **Repository versions have moved on:** idea-assessment is 0.3.1 in the repository since 2026-11-01 (B-048); the stored copy is 0.3.0 and stays labeled as 0.3.0. Storing newer versions is BACKLOG B-045.
- **Verification:** all 36 stored files match the source bundle (Dropbox `content_hash` equals the locally computed hash; sizes equal). Details in decision 0005.
- **Tooling:** written through the Dropbox connector's text-file tool, which keeps no file permissions; a script's executable bit must be restored after copying out (none of the stored scripts is executable in git). A repository script that builds storage bundles is BACKLOG B-009; indexing is B-046.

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

## Supabase

### What was observed (2026-10-31, Claude session, read-only)

Method: Supabase connector `list_projects` only. No queries were run against any database.

- **Verified:** the connector reaches the owner's Supabase organization, which has two projects, both **inactive**, neither named for WeaverSkills. One belongs to an unrelated engagement and must not be reused for firm records.
- **Conclusion:** no WeaverSkills Supabase project exists. Creating one is Tier 2 (a new resource that may bill).
