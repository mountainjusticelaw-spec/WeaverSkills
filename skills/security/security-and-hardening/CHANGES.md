# Adaptation record — security-and-hardening

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Upstream is MIT, which does not require per-file modification notices; this file records the changes.

- **Upstream revision adapted from (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Three references `../../references/security-checklist.md` changed to `references/security-checklist.md`. | Broken relative path: the upstream repo-root checklist was retrieved into this package's `references/` folder. | 2026-10-31 | Claude Code inspection subagent |
| 2 | `references/hardening-patterns.md` | Three references `../../../references/security-checklist.md` (two with anchors) changed to `security-checklist.md` (anchors kept). | Same broken path; the checklist is now a sibling file in `references/`. | 2026-10-31 | Claude Code inspection subagent |
| 3 | `SKILL.md` | Added after "rotate it first, then purge history.": "Rotating credentials and rewriting published history (force-push) require the owner's explicit approval: prepare the steps and ask before performing them." | Credential changes and history rewriting are Tier 2 in foundation/AUTHORIZATION.md (items 5 and 1); upstream presents them as the standard step. | 2026-10-31 | Claude Code inspection subagent |
| 4 | `references/hardening-patterns.md` | Same sentence added after "Revoke and reissue the key first, then purge it from history." | Same as #3. | 2026-10-31 | Claude Code inspection subagent |
| 5 | `SKILL.md` | "run the postmortem with the `debugging-and-error-recovery` skill" changed to point to `incident-response`, noting the upstream skill is not included in this repository. | Referenced sibling skill is not imported; `incident-response` (present here) covers postmortems. | 2026-10-31 | Claude Code inspection subagent |
| 6 | `SKILL.md` (Ask First) | Added a note that approval already given counts, routine development edits on a working branch need no separate approval, and explicit approval is always required for production, access, spending, and new external data destinations; the list is now labelled as design changes needing an explicit request or approval. | Owner repair brief (2026-10-31): the blanket list did not recognize authorization already supplied. | 2026-10-31 | Claude (lead), targeted repairs |
| 7 | `SKILL.md` (Secrets) and `references/hardening-patterns.md` | Credential rotation and history rewriting need approval from whoever is responsible for the credentials and repository (was "the owner"), unless already given for the incident. | Same brief: portable wording; approval already given counts. | 2026-10-31 | Claude (lead), targeted repairs |

## Upstream changes since adaptation

None recorded.
