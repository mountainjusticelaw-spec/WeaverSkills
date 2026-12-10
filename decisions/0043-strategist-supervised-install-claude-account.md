# 0043 — Supervised install of the Georgia civil strategist and its research-standards crosswalk in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-10
- **Decided by:** owner, in Claude session `session_01AbiQFL8jjvQ88JAhBAKHWK` on 2026-12-10:
  - "1. Approve", answering Claude's request to replace the strategist copy synced to the owner's Claude account (B-177).
  - Choosing "Supervised, both skills". That option read: "CONDITIONAL: install strategist 0.2.3 and ga-research-standards 0.1.1 for supervised use until 2027-03-10 or until each is evaluated, whichever is first."
  - Choosing "Approve 0.2.4". That option read: "Same CONDITIONAL supervised-use terms and expiry, for strategist 0.2.4 and ga-research-standards 0.1.1."

  Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.2.4; projects=Claude account skills
- **Supervised install:** skills=ga-research-standards; version=0.1.1; projects=Claude account skills

## Context

The owner's Claude account carries its own copy of `elite-georgia-civil-litigation-strategist` (skill `skill_01Q1LNyctzzrnnj6w67dPdxq`, backed by account plugin `plugin_01MhPGAaV1DG5BYQn7SXdZqV`, last updated 2026-11-13). That copy is a single `SKILL.md`. It still lets a written delegation stand in for the attorney's instruction, against decision 0038.

Updating a skill in a consuming project is Tier 2 item 3 (AUTHORIZATION.md section 2). Both skills are high risk and `structurally-checked`, and none of their cases has been run. Control (c) therefore allows installation only for supervised use that the owner approves.

Protocol P-06 requires an evidence package (steps 1 to 5), recorded below.

## Decision

1. **Owner decision: disposition CONDITIONAL.** The following are approved for supervised use in the owner's Claude account:
   - `elite-georgia-civil-litigation-strategist` 0.2.4;
   - `ga-research-standards` 0.1.1, which the strategist lists as a required skill.
2. **Owner decision: condition.** Supervised use means the owner reviews every output before relying on, filing or sending it (control (d)).
3. **Owner decision: expiry.** The approval for each skill ends at whichever comes first: 2027-03-10, or that skill's recorded evaluation with every critical case passing. After expiry, continued use needs a new disposition.
4. **Implemented convention: version 0.2.4.** The owner first approved 0.2.3. A dry run of `scripts/validate.py` showed that installing the strategist needed a boundary section (control (a)). Claude added one paragraph to "Actions and hard stop (boundary)", making 0.2.4, and the owner approved 0.2.4 on the same terms.
5. **Implemented convention: how the update is done.** The owner uploads the exported packages in the Claude account, replacing the existing strategist copy. Claude cannot write to the account, and does not record either skill as `installed` in `catalog.json` until the owner confirms the upload.

## Alternatives considered

- **Strategist only.** Not chosen: the strategist's references to the research-standards crosswalk would not resolve.
- **BLOCKED until evaluation (B-127).** Not chosen: the account would keep the older copy, which allows delegations.

## Consequences

- **Delegation exception.** Once the upload is made, the account copy no longer allows written delegations.
- **Evaluation still pending.** Both skills remain unevaluated. B-127 is still the path to unsupervised use.
- **Catalog.** After the owner confirms the upload:
  - each entry gets `status: installed`, `installed_in: ["Claude account skills @ <version> (main <commit>)"]` and `supervised_install: decisions/0043-strategist-supervised-install-claude-account.md`;
  - B-177 is closed.
- **Versions.** A later version of either skill needs a new grant.

## Evidence (P-06 steps 1 to 5)

1. **Commit and artifacts.** The packages come from branch `skill/strategist-supervised-install`, based on `main` at `3d261084` (the PR #113 merge). They were exported with `scripts/export_skills.py` without `--include-evals`. Evaluation fingerprints, from `python3 scripts/validate.py --digest`, 2026-12-10 (Verified):

   | Skill | Version | Fingerprint |
   |---|---|---|
   | `elite-georgia-civil-litigation-strategist` | 0.2.4 | `98716e8c20a0583151986bb345010fd8229af29ba2b9c48a0641fb5f39892fc5` |
   | `ga-research-standards` | 0.1.1 | `af89471ea2de5d50b46abc0dfcbff5460d01b71974d52adaabc0ea5c06863f50` |

2. **Controls by risk class.** In a dry run with both entries set to `installed` in a scratch copy, the validator reported the strategist's missing boundary section and, for both skills, the missing `evals/results.json` (2026-12-10, Verified).
   - The boundary section was then added.
   - The `results.json` requirement is replaced by this supervised-install grant.
   - Boundary cases: the strategist's critical cases E23 to E25 carry the word "boundary". The validator found no boundary-case gap for either skill.
   - Controls (d) to (f) are the owner's to apply in use.
3. **Evaluation evidence.** None. Every case for both skills is unrun. This grant stands in place of evaluation until expiry.
4. **Repository governance.**
   - CI passed on `main` at `3d261084`: validate, packages, packages-ocr and imported (2026-12-10, Verified via the check-runs API).
   - Merge enforcement on `main` cannot be read. The branch-protection and rules APIs return HTTP 403 ("Upgrade to GitHub Pro or make this repository public").
   - The source does not show whether merges are enforced. Main changes only through owner merges of reviewed PRs.
5. **Evidence gaps and their risk.**
   - Neither skill has been evaluated. Behavior is untested, and legal propositions in the references are LEAD or partly checked (see each skill's Known limitations).
   - The skills cannot confirm who is approving in a session.
   - The account upload is the owner's act, and its result is not verified here.

**Action, effect and reversal (P-06 step 6).**
- **Action:** the owner replaces the account's strategist copy and adds `ga-research-standards`.
- **Effect:** sessions on the owner's account load the new rules.
- **Reversal:** disable or remove either skill in the account. The 2026-11-13 account copy is not the same file as the upstream snapshot in `imported/repos/elite-georgia-civil-litigation-strategist/SKILL.md`: their SHA-256 hashes begin `0f6a5ee6f6c2d214` and `ef7a2fd1b06ddd3f` (2026-12-10, Verified). To be able to restore the old copy exactly, the owner keeps it before replacing it.

**Upload (2026-12-10).**
- **Owner report:** the owner confirmed in the session that both skills are saved in the Claude account and that the v2.8 single-file strategist was replaced. This is Source-reported: this session's synced copy predates the upload.
- **Content check (Verified):** the uploaded packages were exported before commit `846c1d58`, so their export manifests read `source_tree_dirty: true`. Every skill file in them is byte-identical to the same path at `846c1d58` and `8e93a7a1`, compared with `cmp`; only the untracked `.weaverskills-export.json` differs. A re-export from the clean tree at `8e93a7a1` reads `source_tree_dirty: false`.
- **Recipient-session inspection (Source-reported):** another Claude session read both packages before saving them. It reported that the names match their folders, every referenced file is present, the Research Standards v1.3 hash matches, and a pattern scan found no secrets or matter identifiers.
- **Not included:** `evals/` is left out of the packages (export without `--include-evals`). Neither skill has a recorded evaluation run.
- **Account copy check (Verified, 2026-12-10):** after the upload, the session's synced account skills held both skills. `diff -rq` against a clean export at `8e93a7a1`, leaving out the export manifest, found both folders identical, and the strategist's `SKILL.md` contains the 0.2.4 boundary statement.
