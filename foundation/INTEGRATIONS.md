# Systems Integration and Credential Standard

| Document control | |
|---|---|
| Document ID | WS-STD-002 |
| Document type | Standard |
| Version | 2.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Implements | [FOUNDATION.md](FOUNDATION.md) "Repositories, Storage, and Connections"; [AUTHORIZATION.md](AUTHORIZATION.md) |
| Review cycle | Annual, and when a system is connected, disconnected or changes role |
| Next scheduled review | 2027-11-26 |
| Adoption status | As recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md) and [decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md); format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |
| Controls | INT-01 to INT-06, REL-01 to REL-02, INF-02 in [CONTROLS.md](CONTROLS.md) |

## 1. Purpose and scope

This standard sets the requirements for the systems named in [FOUNDATION.md](FOUNDATION.md) "Repositories, Storage, and Connections" and for credentials used to reach them. Current state (what is connected, what is stored) is in [STATUS.md](../STATUS.md) "Integrations"; dated observations are in [knowledge/records/2026-10-31-integration-checks.md](../knowledge/records/2026-10-31-integration-checks.md).

Nothing in this standard grants access. Changing access, scopes, keys, or credentials is Tier 2 ([AUTHORIZATION.md](AUTHORIZATION.md) item 5). Creating billable resources is Tier 2 item 6. Which Dropbox writes are Tier 1 and which are Tier 2 is set in AUTHORIZATION.md.

## 2. System summary

| System | Role | Storage stage |
|---|---|---|
| GitHub `mountainjusticelaw-spec/WeaverSkills` | Authoritative source | 1 |
| Dropbox AI skills folder | Storage and reference resource (decision 0005) | 2 |
| Supabase | Searchable index and operational records | 3, on a recorded trigger |

## 3. GitHub

- **Authority:** `main` controls when records disagree.
- **Access needed:** read/write to this one repository for agents doing Tier 1 work (branches, commits, PRs). Agents never need admin, settings, or other repositories for this work and SHALL NOT request them.
- **CI:** [`.github/workflows/validate.yml`](../.github/workflows/validate.yml) is configured to run on every PR and on pushes to `main`. A configured workflow is not merge enforcement until the repository settings require it.
- **Recommended owner settings (Tier 2, owner action):** protect `main` (require PR and passing `validate` check; no force-push). This makes "never commit to main" enforceable rather than a convention.

### 3.1 Releases

- Release identifier: `<skill-name>@<semver>` (example: `contract-review@1.2.0`). Git tag: `<skill-name>/v<semver>`.
- Each release SHALL record the source revision, status at release, and evaluation results it relied on.
- A release is optional and separate from Dropbox storage: storing a version in Dropbox needs neither a tag nor completed evaluation (decision 0005).
- Cloud sessions may be unable to push tags (observed 2026-10-31: HTTP 403 from the session's git access policy); the owner can create a tag in GitHub instead. Creating a release tag is Tier 2 (AUTHORIZATION.md item 2).

## 4. Dropbox

- **Location:** `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills` ([decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md)). Write only inside it; do not create a competing location.
- **Role:** storage and reference resource, not publication or release. Storage does not authorize installation, execution, adoption, or access to another engagement's confidential information.
- **Layout:** category subfolders (categories may evolve); each version in its own `<category>/<skill>/<skill>@<version>/` folder; a `RECORDS/` folder beside it holding the stage, provenance, license, dependencies, evidence, and SHA-256 per file; `WEAVERSKILLS-INDEX.md` at the top listing what is stored.
- **Before writing:** list the target folder.
- **Never overwrite** a stored version; a new version gets a new folder. Label each item's stage (candidate, draft, structurally checked, evaluated).
- **After writing:** compare the written files' names, sizes and hashes against the source revision.
- **Edits made in Dropbox** are feedback, not changes: bring them back through a PR. Nothing there is recognized until it is in GitHub.
- **Connector behavior:** the Dropbox connector's text-file tool keeps no file permissions; restore a script's executable bit after copying it out. A 2026-11-01 observation also found literal Unicode escapes decoded; screen such payloads and use a byte-preserving route ([lesson](../knowledge/lessons/2026-11-01-dropbox-text-upload-decodes-unicode-escapes.md)).
- **Historical storage evidence:** [2026-11-01 package batch](../knowledge/records/2026-11-01-dropbox-package-storage.md); current storage summaries remain in STATUS, separate from these requirements.

## 5. Supabase

- **Not connected** to any WeaverSkills workflow until the adoption trigger below is met and recorded. Creating a project is Tier 2 (a new resource that may bill).
- A Supabase project that belongs to another engagement SHALL NOT be reused for firm records.

### 5.1 Adoption trigger (from FOUNDATION "Staging")

Adopt when at least one is true and recorded in a decision: catalog search through `catalog.json` and repository search becomes impractical (rough guide: dozens of skills across several consuming projects); cross-skill dependency questions recur; or the improvement backlog from consuming projects outgrows `BACKLOG.md`.

### 5.2 Requirements

1. **Derived only.** The database is rebuilt from `catalog.json` and repository records by a sync script. Nothing is authored there first. If it disagrees with GitHub `main`, GitHub wins and the sync overwrites.
2. **Dedicated project** for WeaverSkills (owner approval: creation, region, plan).
3. **Keys:** the service-role key lives only in a platform secret store (cloud-environment secret or CI secret), never in the repository, skill packages, or environment variables visible to other users. Read-only consumers use the publishable key with row-level security.
4. **Row-level security on every table**; consuming projects read only published records; engagement records readable only by the owner.
5. **No confidential client material**, same as the repository.
6. **Sync is a recorded act:** each sync logs the source commit SHA it was built from.

### 5.3 Draft schema (proposal, not applied)

| Table | Key fields | Source in repo |
|---|---|---|
| `skills` | name, category, status, engagement, source_type, current_version | `catalog.json` |
| `skill_versions` | skill, version, git_tag, source_revision, status_at_release, released_at | release tags and notes |
| `skill_sources` | skill, upstream_url, revision, license | `catalog.json` source block |
| `evaluations` | skill, version, run_date, platform, model, judge, case_id, result, note | `evals/results.json` |
| `dependencies` | skill, depends_on, kind (skill, tool, connector, binary) | skill frontmatter or catalog (to add) |
| `engagements` | name, status, objective (no client facts) | `engagements/*/README.md` |
| `improvement_requests` | id, skill, requested_by_project, summary, status, linked_pr | `BACKLOG.md` or issues |
| `sync_log` | synced_at, source_commit, rows_written | written by sync script |

The sync script and its tests are backlog work for Stage 3, not now.

## 6. Credentials

- Keys, tokens, and connection strings SHALL NOT be committed. `scripts/validate.py` scans for common key formats; it is a backstop, not a guarantee.
- Request the narrowest scope that does the job, and only when a task needs it.
- Connector authorizations are per platform and per session. Document which connector a step needs; do not assume the other platform has it.

## 7. Compliance

Controls under this standard are listed in [CONTROLS.md](CONTROLS.md). Exceptions are governed by [RULES.md](RULES.md) section 10; the prohibition on credentials in the repository cannot be waived.
