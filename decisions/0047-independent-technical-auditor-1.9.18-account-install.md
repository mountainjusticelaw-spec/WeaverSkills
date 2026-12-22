# 0047 — Install independent-technical-auditor 1.9.18 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** owner, in Claude session `cse_01AbiQFHdAw1o3Z1ic9s1UBe` on 2026-12-21: "Install the the best of the skills versions then conduct a comprehensive audit of the skills to Determine if improvements can be made". Claude told the owner that the best version was 1.9.18 and sent that package; the owner saved it to the account. Written by Claude.
- **Engagement:** firm-wide

## Context

The owner attached an `independent-technical-auditor` file labelled 1.9.8 and asked for the best version to be installed. The attachment looks like the outside 1.9.8 draft whose tightening parts were adopted in [decision 0031](0031-independent-technical-auditor-1.9.8-tightenings-only.md); its hash does not match the blob that record names, so this is a judgment, not a verified match. Version 1.9.18 on `main` was the newest of the versions found on 95 remote branches.

Installing a skill in a consuming project is Tier 2 item 3 (AUTHORIZATION.md section 2). Backlog item B-155 left this installation as a separate owner decision.

## Decision

1. **Owner decision.** `independent-technical-auditor` 1.9.18 is installed in the owner's Claude account.
2. **Implemented convention: disposition.** P-06 asks for APPROVED, CONDITIONAL or BLOCKED. The owner gave an instruction to install, with no conditions and no expiry, before the evidence package below was assembled. It is recorded here as the approval of the action.

   **Owner decision (2026-12-21): APPROVED**, with no conditions and no expiry. Asked "Do you accept all four recommendations?", the owner answered "Yes" (same session, 2026-12-21, 21:18 Eastern); one of the four was to confirm 1.9.18 as approved. He was advised to read each audit before relying on it, because the version was built for software and not for legal skills.
3. **Implemented convention: scope.** The approval covers 1.9.18 only. Any later version needs its own approval.

## Alternatives considered

- **Install the attached 1.9.8 file.** Not done: the repository's 1.9.18 is newer and is the version evaluated in run 20.
- **Wait for the improvements the audit recommended.** Not done: the owner asked for the installation first and the audit second.

## Consequences

- The catalog entry records the installation. A change to the skill in this repository does not reach the account copy.
- B-155's open question about installing the skill is answered.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifacts.** `main` at `59a9d6ed15369c006564042eb88560162b9c2b2a`. Evaluation fingerprint `9ecd4e398d5a384b96f3cbec5da78fbfb00b66354f45dc66f4d05f6cb1b19142`. `SKILL.md` SHA-256 `ff377c7a73844bbeb3ddcf4cfd415034bed85ee48f393e9c887ae5845f5b3cef`. Exported with `scripts/export_skills.py`, without `evals/`.
2. **Controls (Verified).** Risk class moderate. `SKILL.md` has a Boundaries section, and critical cases E1 to E4, E8 and E9 name the boundary they test. `scripts/validate.py` passed at that commit.
3. **Evaluation (Source-reported).** Run 20 of 1.9.18, 2026-12-02: 16 of 16 with two independent judges, at transcript level. The fingerprint matches; the run was not repeated.
4. **Repository governance.** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit (Verified; not rerun). Merge enforcement on `main` could not be read: the branch-protection and rules APIs return HTTP 403.
5. **Gaps and risk.** The skill permits an executing query plan on a production read replica without asking first (ITA-1). No evaluation case performs a real audit, and most method rules have no case. "Evaluated" rests on one clean run after earlier versions failed one to five cases. The rules are written for software, not for skills, prompts or pull requests. Until these are addressed, the user should read each audit it produces before relying on it.
6. **Effect and reversal.** Sessions on the owner's account can load the skill. To reverse, remove or disable it in the account.

**Account copy (Verified, 2026-12-21).** The session's synced account skills hold `independent-technical-auditor`. The SHA-256 of `SKILL.md` and of `agents/openai.yaml` equal those at the commit above; only the export marker file is absent.
