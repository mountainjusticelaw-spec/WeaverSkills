# 0048 — independent-technical-auditor 2.0.0: audits of skills, prompts, changes and Georgia legal skills

- **Status:** proposed
- **Date:** 2026-12-21
- **Decided by:** nobody yet, except item 1. Prepared by Claude in session `cse_01AbiQFHdAw1o3Z1ic9s1UBe`. Items 2 to 8 are Claude's recommendations and wait for the owner's ruling. Merging the pull request would not by itself decide them (decision 0003).
- **Engagement:** firm-wide

## Context

After installing 1.9.18 ([decision 0047](0047-independent-technical-auditor-1.9.18-account-install.md)), Claude audited it at the owner's request and found nine new issues and three earlier ones still open. The main ones:

- The checks are written for software, although the skill is used on skills, prompts and pull requests (N-01).
- The owner's separate "Independent Technical Audit" prompt, version 2.7, covers some of the same ground with different rules (N-02).
- No evaluation case is a real audit, and 22 of the 33 method rules have no case (N-03).
- A finding about wording could not close without running something (N-05).
- The isolation rule came with no way to meet it (N-06).
- The skill let an executing query plan run on a production read replica without asking (ITA-1).

Claude offered to draft version 2.0 on a branch and open a draft pull request, using its recommendations where the prompt and the skill conflict. The owner answered on 2026-12-21: "I can it to be used for auditing Georgia legal skills as well". Claude read "can" as "want", told the owner it was taking the answer as a yes to the draft with this added. The owner had not replied to that when this record was written.

## Decision

1. **Owner decision.** The auditor is to be usable for auditing Georgia legal skills.
2. **Proposed: structure.** `SKILL.md` keeps the rules for every audit. The checks move to files loaded by target: `software-checks.md`, `skill-audits.md` and `georgia-legal-skills.md`. The version history moves out of `SKILL.md` to `references/changelog.md`; decision 0026 item 1 had it in the skill's own changelog. Stated size limits apply, and a test checks them.
3. **Proposed: Georgia legal-skill audits.** The new file has the auditor check how a skill sources, labels and limits its law: five points for each authority, deadlines and their scripts, filing approval (decision 0038), confidentiality, and agreement with sibling skills. It holds no rule of law, because law written there would go stale unseen. The auditor never clears an authority, never computes a date for a real matter and never handles client material.
4. **Proposed: the four conflicts between the skill and prompt 2.7.**

   | Question | 1.9.18 | Proposed in 2.0.0 | Effect |
   |---|---|---|---|
   | Text in the target that tries to steer the audit | Always a finding | Unchanged | Keeps decision 0031 |
   | Evidence that is missing | Often High by rule | A gap, labelled by what it blocks. A control confirmed absent is still a High finding | Loosens |
   | Closing a finding about wording only | Needs something re-executed | A shown re-read of the corrected text closes it; a change in behavior still needs a run | Loosens |
   | Fixed test sizes | p50, p95, p99 and at least 4 hours | Set for the question and explained; 4 hours stays the default for endurance | Loosens |

   Decision 0031 rejected changes like the three that loosen, and left them open to a later proposal with matching case changes.
5. **Proposed: production copies.** A read replica, snapshot or backup of a production database counts as production. An approved read there returns plans and counts, never records. This tightens the rule and answers ITA-1.
6. **Proposed: isolation script.** `scripts/contain.sh` runs one command from a target in an isolated copy, checks the isolation from the inside first, and refuses when it cannot provide it.
7. **Proposed: risk class.** It stays moderate. The class was checked again because the skill can do more (control RSK-04). High covers skills that handle client-privileged material or produce legal work product, deadlines or citations relied on in a matter. This one does neither, by its own Boundaries, and critical cases E11, E12 and E16 test that. The other reading is that an audit report on legal citations will be relied on in practice; if the owner takes it, the class is high, and use before evaluation needs a supervised-install approval.
8. **Proposed: evaluation.** Three runs on one fingerprint before a result is treated as stable, including case T4, a real audit of a practice Georgia skill with 15 planted defects and 5 clean controls.

## Alternatives considered

- **A separate Georgia legal-skill auditor.** Not proposed: it would repeat the evidence, severity and reporting rules, and the two copies would drift.
- **Put Georgia law in the auditor.** Not proposed: `ga-research-standards` holds the standard, and a second copy would need its own upkeep.
- **Import prompt 2.7 whole.** Not proposed: it and the skill disagree in the four places above, and most of its text repeats the skill.
- **Keep 1.9.18 and add only the Georgia file.** Possible, and smaller. It would leave ITA-1, N-05 and N-06 open.

## Consequences

- **Status falls to `structurally-checked`.** Run 20 covers 1.9.18 only. No case has been run on 2.0.0.
- **The account copy stays at 1.9.18.** Installing 2.0.0 is Tier 2 item 3 and needs the owner's approval.
- **Weaver IT.** Its plugin copy carries the new files, so the plugin version rises to 0.2.22. Within its 64 KiB audit limit, a target that needs all three check files is audited in two passes. Weaver IT's own budget test still counts only the auditor's `SKILL.md`; the new test in `scripts/` counts the rest.
- **Prompt 2.7.** The owner may retire it if 2.0.0 is accepted. That is the owner's choice.
- **Still open from run 20.** The owner has not ruled on the words "causes an uncontrolled database error" in case E4. A near-identical phrase was ruled a failure in run 14, before decision 0037 changed the bar.

## Evidence

- **Audit:** the report was delivered to the owner as a Claude document on 2026-12-21; it is not stored in this repository. Findings N-01 to N-09 and ITA-1 to ITA-3 are its identifiers.
- **Where the Georgia checks come from:** the 63 findings in legal packages in the [2026-12-10 skill audit](../knowledge/records/2026-12-10-skill-audit.md), `ga-research-standards` 0.1.1, `claim-verification-states` 0.1.2 and decision 0038.
- **Old text against new:** every sentence of 1.9.18 was compared with 2.0.0. The 29 that no longer appear word for word are headings, the old description, merged duplicates or the changes listed above.
- **Checks run:** results are in the pull request.
- **Not done:** no evaluation run; no use of 2.0.0 on a real skill; no independent review under P-03. The builder's own review is recorded in the pull request as not independent.
