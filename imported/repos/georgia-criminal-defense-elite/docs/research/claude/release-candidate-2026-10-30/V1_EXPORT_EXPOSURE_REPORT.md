# v1 Export — Confidentiality Exposure Report (separate report, item 4)

**Artifacts:** `georgia-criminal-defense-elite-export.zip` (79 files) and `georgia-criminal-defense.zip` (69 files), both built Oct 29, 2026 23:58 ET in the session workspace (`/mnt/user-data/outputs/`).

**Distribution (known):** delivered to you in this conversation as downloadable files. **Not** pushed to GitHub (no write access existed then; both repository branches were scanned on Oct 30 against the client denylist — 0 findings). Claude did not upload or send them anywhere else. **Unknown:** whether either zip was downloaded, installed as a skill, forwarded, or uploaded by anyone after delivery.

**Findings (scan with the local client denylist; values not reproduced):**
| File (both zips unless noted) | Category | Client-related? |
|---|---|---|
| `scripts/privilege_guard.py` line 7 (docstring "examples") | Two firm-client matter identifiers (one full civil docket number; one short form of a criminal docket number) | **Yes — confidential client identifiers** |
| `docs/governance/privilege-allowlist.txt` line 3 (export zip only) | A public appellate citation whose case name matches a client surname, listed as an exception | Indirect — public law, but the exception implies a connection |
| `references/07-suppression.md` line 64; allowlist line 2 | Lower-court docket number printed in a published Supreme Court opinion | No (public record) |
| `tests/test_vol2_tools.py` line 158 | Synthetic and public docket strings used as fixtures | No |
| `references/16-offense-library.md` line 148 | Public appellate citation sharing a client surname | No (public law; flagged by name match only) |

**Cause:** I wrote the identifiers into the guard as pattern examples, and that version of the guard exempted its own file from scanning. The independent red-team (D14 M-5) caught it.

**Remediation done:** removed from v2 and the RC; the guard no longer exempts itself and fails closed without a denylist; the client-derived exception now lives only in a local allowlist outside the repository; the RC and both GitHub branches scan clean.

**[SUPERSEDED 2026-10-30 by attorney directive — see "Disposition update" below; original text preserved]** **Your decisions (08 §D):** (1) delete the two v1 zips from the outputs folder and any downloaded or installed copies (I did not delete them because you directed that working versions be preserved — say the word and I will remove them); (2) assess whether any downstream recipient received them.

## Disposition update — 2026-10-30 (attorney directive; supersedes the deletion option above)

Source: `docs/acceptance/2026-10-30/ATTORNEY_AUTHORIZATION_AND_RESTRICTED_INCIDENT.md` (commit `6d314e8`).

- **Status of both v1 ZIPs** (`georgia-criminal-defense-elite-export.zip`, `georgia-criminal-defense.zip`, built Oct 29, 2026): **RETIRED — DO NOT USE — DO NOT REDISTRIBUTE — DO NOT INSTALL.**
- **Preserve, do not delete.** The originals and any access/distribution evidence are preserved as restricted evidence in an attorney-controlled location **outside GitHub**. The deletion offer above is withdrawn; nothing has been deleted, and no claim is made that any downstream or remote copy was removed.
- **Not in this repository.** Neither ZIP, no copy or excerpt of the affected file, and no client identifier is or may be placed in GitHub. This report intentionally reproduces no identifiers.
- **Open (attorney):** inventory recipients, downloads, installations, and retention privately; determine notification or other action after that factual assessment.
- **Superseded release artifact:** the release-candidate `skill.zip` (sha256 `a108328a8f97872196179ffe41a0911bcd54d20b3751d5ce252d5d784997050d`, built before commit `c8965a7`) does not contain the acceptance-phase restrictions (Module 13 disablement, HB 535 quarantine, deadline certification controls). Treat it as superseded; do not install or distribute it. No replacement package has been built.
