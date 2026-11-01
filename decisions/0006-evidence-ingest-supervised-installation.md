# 0006 — Evidence Ingest: supervised installation in ChatGPT Work personal skills

- **Status:** accepted (owner statement cited below)
- **Date:** 2026-11-01
- **Decided by:** owner, George W. Weaver, Jr. Owner message in Claude session `session_01AbiQFFuSvL7H2KziiQqFYB`, 2026-11-01 01:42 ET, instructing that the ChatGPT Work personal-skill installation be treated as an installed consuming environment and recorded as an owner decision. The earlier authorization it confirms is also described in `handoffs/2026-10-31-evidence-ingest.md` ("Owner-approved implementation update — 2026-11-01").
- **Engagement:** firm-wide

## Context

`evidence-ingest` 0.2.0 and `evidence-ingest-legal` 0.2.0 were built and reviewed on PR #5, which the owner merged into `main` at `0f249e539273e2a2b5ae86d1769977bfa7f773bd` on 2026-11-01. Before the merge, Codex installed both packages from commit `7d660fa` in ChatGPT Work personal skills and ran a supervised canary on one private document. After the merge, Codex refreshed both installed copies from merged `main`. Installation in a consuming environment and any action touching client material are Tier 2 (AUTHORIZATION.md items 3 and 9), so they need a recorded owner decision.

## Decision

1. **Authorized by the owner:**
   - testing Evidence Ingest and Evidence Ingest — Legal;
   - installing both in ChatGPT Work personal skills;
   - a supervised private-document canary;
   - updating the WeaverSkills repository;
   - merging PR #5 if final-head validation passed;
   - supervised use during the Dropbox migration.
2. **Installed environment:** "ChatGPT Work personal skills — supervised internal use". This counts as an installed consuming environment for the catalog's `installed_in`.
3. **Installed version** (owner-reported; this session did not observe the ChatGPT Work environment):
   - Both installed copies were refreshed from merged `main` `0f249e539273e2a2b5ae86d1769977bfa7f773bd`, that is, version 0.2.0 including the pre-merge review fixes.
   - Both installed packages passed the personal-skill structural validation after the refresh.
   - The remote personal-skill records were verified after reconciliation.
4. **Status stays `structurally-checked`.** The catalog records the installation in `installed_in` but does not use the `installed` status or claim `evaluated`. Behavioral evaluation (BACKLOG B-050) is not done and stays open.
5. **Limits on use:**
   - The installation is not autonomous deployment.
   - Evidence Ingest does not make legal judgments.
   - Human visual review remains mandatory for handwriting, low-confidence OCR, compound documents, and legally consequential facts.
6. **Dropbox:** no Dropbox file was moved, renamed, deleted, or overwritten during installation testing (owner statement).
7. **Confidentiality:** the client name, matter name, original filename, extracted text, source hash, and other client-identifying information are not recorded in this repository.

## Alternatives considered

- Recording the ChatGPT Work installation as not a consuming project. Rejected by the owner.
- Promoting the status to `installed`. Not done: the status ladder places `installed` above `evaluated`, and the packages are not evaluated.

## Consequences

- `catalog.json` `installed_in` for both packages, `STATUS.md`, and `skills/VERIFICATION.md` record the installation.
- Installer compatibility:
  - **Observed:** the current personal-skill validator rejected the `compatibility` frontmatter field, which both packages had. Both headers were corrected on PR #5 (`aa3374d`, `4070340`).
  - **Reported allowed keys:** `name`, `description`, `license`, `metadata`, and `allowed-tools`.
  - **Recommended convention:** the skill-creator guidance recommends only `name` and `description` for newly authored skills.
  - **Not tested:** the eight imported skills that carry `license` or `metadata` have not been installed end to end. Their license metadata stays unchanged, and any future installer cleanup needs individual validation.
- A change to either package's content calls for refreshing the installed copies and recording the revision.

## Evidence

- PR #5 merge commit `0f249e539273e2a2b5ae86d1769977bfa7f773bd`; CI green on head `86e8be5`.
- Canary and installation records: `skills/research/evidence-ingest/evals/results.md` and `skills/research/evidence-ingest-legal/evals/results.md` ("Codex installation" sections, which concern `7d660fa`).
- Post-merge refresh: owner-reported in the message cited above.
