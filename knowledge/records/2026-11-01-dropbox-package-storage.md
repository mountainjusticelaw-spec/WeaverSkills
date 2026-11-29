# Dropbox package storage — 2026-11-01

Historical batch record carried forward from PR #8. Source revision: `3417af01a9bce953227100e8b5969df8cd229052`. The observations below were reported by the original uploading sessions; this integration did not re-read Dropbox or repeat their measurements. Counts describe the 2026-11-01 catalog, not the current catalog. Storage is not evaluation, installation or release.

- **Location (verified):** `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills`, created by ChatGPT on the owner's instruction (not by this session). Verified again before the 2026-11-01 batch.
- **Role:** storage and potential intelligence resource, not publication ([decision 0005](../../decisions/0005-dropbox-ai-skills-folder-is-storage.md)).
- **Layout and rules:** each version in its own `<category>/<skill>/<skill>@<version>/` folder, never overwritten; `RECORDS/` beside it holds the stage, provenance, license, dependencies, evidence, storage notes, and SHA-256 per file; `WEAVERSKILLS-INDEX.md` at the top lists what is stored, and earlier index versions are kept in the top-level `RECORDS/` folder. List the target before writing. Label each item's stage (candidate, draft, structurally checked, evaluated).
- **Stored (30 versions of 29 catalog packages; stage of all: structurally checked; behavioral effectiveness not established; destination-host installation not verified):**

  | Batch | Versions | Source revision |
  |---|---|---|
  | 2026-10-31 | idea-assessment 0.3.0; verification-before-completion 0.1.0; systematic-debugging 0.1.0; plus the first pilot record in `consulting/idea-assessment/RECORDS/` | `f3863de2f10fd94dc889ffb10b8f28c1cca8a1ae` (idea-assessment 0.3.0; on `main` since the PR #4 merge); `885b53747992622e32a119d3c7fe58d9487e7ed8` (the other two) |
  | 2026-11-01 (B-045) | the other 26 catalog packages at their catalog versions, and idea-assessment 0.3.1 beside 0.3.0 (27 versions, 226 package files, 54 record files) | `3417af01a9bce953227100e8b5969df8cd229052` (`main`) |

  Per-version paths, origins, licenses, and records: `WEAVERSKILLS-INDEX.md` in the folder.

- **Verification (2026-11-01 batch):** 276 of the 280 files written match their source exactly (Dropbox `content_hash` and size against hashes computed from the bundle built at `3417af0`), checked by the uploading agents, again by a separate verification agent over all 280 files, and by this session on 25 of them. The new index (11,908 bytes) and the security-audit note were also checked. The 36 files from 2026-10-31 were verified when written (decision 0005).
- **Incomplete: `security-audit@0.2.0`.** Four of its 26 package files are not stored correctly: `validate-findings.cjs` is stored with decoded escape sequences (28,782 bytes instead of 28,806), and `validate-coverage-ledger.cjs`, `validate-coverage-ledger.test.cjs`, and `validate-findings.test.cjs` are not stored. A note in its `RECORDS/` and the index say so; the repository copy is authoritative. Cause: the connector's text-file tool turns literal `\uXXXX` text into characters ([lesson](../lessons/2026-11-01-dropbox-text-upload-decodes-unicode-escapes.md)). Completing it needs a byte-preserving route and the owner's approval to replace the mismatched file (BACKLOG B-138).
- **Storage notes in six records:** core-web-vitals and performance link to each other as siblings (install together; the links do not resolve inside the storage layout); accessibility's firm records quote a removed upstream link; engagement-handoff, institutional-learning, and skill-creation-improvement mention repository documents in plain text (B-040).
- **Not stored:** the candidate register and research inputs (B-045, remaining scope). No catalog package was skipped.
- **Other items in the folder:** `research/evidence-ingest/` and `research/evidence-ingest-legal/` were stored by the separate `skill/evidence-ingest` work stream (not merged into `main` on 2026-11-01). This batch did not read into or change them.
- **Tooling:** written through the Dropbox connector's text-file tool, which keeps no file permissions (none of the stored scripts is executable in git) and decodes literal `\uXXXX` sequences (see above). A repository script that builds storage bundles is BACKLOG B-009; indexing is B-046.
