# 0005 — The Dropbox AI skills folder is storage, not publication

- **Status:** accepted (owner statements quoted below)
- **Date:** 2026-10-31
- **Decided by:** owner. Owner messages in Claude session `session_01AbiQFHFPkSfuKkLZN4aStS`, 2026-10-31:
  1. "The Dropbox destination now exists. ChatGPT created and verified: /00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills … Do not create a competing location or ask me to select the destination again."
  2. "Clarification: the Dropbox AI skills folder is a storage and potential intelligence resource. Do not treat copying files there as publication or release. Do not require release tags or completed behavioral evaluation merely to store them. Store skill packages, supporting references, research, provenance, and evaluation evidence in the applicable category folders. Clearly distinguish candidates, drafts, structurally checked packages, and evaluated versions. Preserve versions and avoid overwrites. Other projects may inspect the stored materials and assess their usefulness. Storage does not automatically authorize installation, execution, adoption, or access to another engagement's confidential information. GitHub continues to hold the versioned development work. Any future Dropbox indexing or intelligence integration remains a separate implementation task."
- **Engagement:** firm-wide
- **Supersedes in part:** the Dropbox "published mirror" wording in FOUNDATION.md 1.1.0 ("Written only from a tagged release"), AUTHORIZATION.md 1.0.0 Tier 2 item 2 ("writing to the Dropbox published mirror"), and the Stage 2 publication requirements in INTEGRATIONS.md. Those texts are updated with this record.

## Context

FOUNDATION 1.1.0 described Dropbox as a published mirror written only from tagged releases. The owner named the folder (created by ChatGPT; this session did not create it) and then clarified that the folder is a storage and reference resource, not a publication channel.

## Decision

1. **Location (verified).** `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills`. Fresh non-recursive listing on 2026-10-31 (Claude session, Dropbox connector) showed 12 category folders, all empty, and no files: consulting, research, operations, skill-engineering, engineering, security, architecture, data, web, reliability, integrations, ai-engineering. No other location is used.
2. **Storage, not publication.** Copying material there is not publication or release. It needs no release tag and no completed behavioral evaluation.
3. **What is stored.** Skill packages, supporting references, research, provenance, and evaluation evidence, in the applicable category folder.
4. **Labels.** Every stored item states its stage: candidate, draft, structurally checked, or evaluated. Stored records also state that behavioral effectiveness is not established until evaluated, and that destination-host installation is not verified.
5. **Versions are preserved.** Each version lives in its own `<skill>@<version>` folder; nothing is overwritten. Moving, overwriting, or deleting anything there remains Tier 2 (AUTHORIZATION.md item 4).
6. **Storage grants nothing else.** Other projects may inspect stored materials and judge their usefulness. Storage does not authorize installation, execution, adoption, or access to another engagement's confidential information.
7. **GitHub stays authoritative** for versioned development work; when records disagree, GitHub `main` controls.
8. **Indexing is separate.** Any Dropbox indexing or intelligence integration is its own future task (BACKLOG B-046).

## Layout used

```
AI skills/
  WEAVERSKILLS-INDEX.md                 what is stored, with stage and source revision
  <category>/<skill-name>/
    <skill-name>@<version>/             exact package files at the source revision
    RECORDS/
      <skill-name>@<version>.md         stage, provenance, license, dependencies, evidence, SHA-256 per file
      <skill-name>@<version>.sha256     sha256sum format
      <evaluation or pilot evidence>
```

## Alternatives considered

- Keep the release-tag requirement before storing: rejected by the owner's clarification.
- Store only evaluated versions: rejected; the owner asked that stages be labeled, not that storage wait for evaluation.

## Consequences

- AUTHORIZATION.md: adding new files or new version folders to this folder, following this record, is Tier 1; overwriting, moving, or deleting there stays Tier 2.
- Release tags remain available for marking a revision, but are optional and separate from storage.
- First stored contents (2026-10-31): see Evidence.

## Evidence

- Stored 2026-10-31 by this Claude session (36 files, 15 folders created under the existing category folders; the 12 category folders were not modified):
  - `consulting/idea-assessment/idea-assessment@0.3.0/` from `f3863de2f10fd94dc889ffb10b8f28c1cca8a1ae` (branch `claude/weaverskills-foundation-byneh5`, PR #4, not yet on `main`)
  - `engineering/verification-before-completion/verification-before-completion@0.1.0/` from `885b53747992622e32a119d3c7fe58d9487e7ed8` (`main`)
  - `engineering/systematic-debugging/systematic-debugging@0.1.0/` from `885b53747992622e32a119d3c7fe58d9487e7ed8` (`main`)
  - a `RECORDS/` folder per skill, the pilot record as evaluation evidence (`consulting/idea-assessment/RECORDS/pilot-2026-10-31-three-skills.md`), and `WEAVERSKILLS-INDEX.md`.
- Byte verification: for all 36 files, the Dropbox `content_hash` reported by the connector equals the Dropbox content hash computed locally from the bundle built from the source revisions, and sizes match. One file was also downloaded and its SHA-256 compared directly (match).
- Package checks before storing: `python3 scripts/validate.py` OK; 52 unit tests OK; isolated package-copy check passed for the five boundary-bearing packages and for the three stored packages (links resolve inside each copy; no repository-governance references in working files).
- Release tags: three annotated tags were created locally before this clarification arrived. Pushing them was refused by this session's git access policy (HTTP 403), and they were deleted locally once the owner said storage needs no tags. No tag exists on GitHub.
- Empty `RELEASES` folders created under the earlier publication framing were renamed to `RECORDS` before any file was written.
