# 0048 — independent-technical-auditor 2.0.0: audits of skills, prompts, changes and Georgia legal skills

- **Status:** accepted (items 1, 4 and 7); items 2, 3, 5, 6, 8 and 10 are proposed; item 9 is a go-ahead to draft
- **Date:** 2026-12-21
- **Decided by:** owner, for items 1, 4 and 7 and the go-ahead in item 9. Asked "Do you accept all four recommendations?", the owner answered "Yes" (same session, 2026-12-21, 21:18 Eastern). Two of the four were: accept the three looser rules (item 4), and keep the risk level at moderate (item 7). The other two are in [decision 0047](0047-independent-technical-auditor-1.9.18-account-install.md) and in `evals/results.md` (run 20). He was told that the rulings neither merge nor install 2.0.0. Items 2, 3, 5, 6, 8 and 10 were not put to him one by one and stay Claude's recommendations. Prepared by Claude in session `cse_01AbiQFHdAw1o3Z1ic9s1UBe`. Merging the pull request would not by itself decide them (decision 0003).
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
2. **Proposed: structure.** `SKILL.md` keeps the rules for every audit. The rest moves to files loaded when they apply: `software-checks.md`, `skill-audits.md`, `georgia-legal-skills.md`, `repository-checks.md` and `running-checks.md`. The version history moves out of `SKILL.md` to `references/changelog.md`; decision 0026 item 1 had it in the skill's own changelog. Stated size limits apply, and a test checks them.
3. **Proposed: Georgia legal-skill audits.** The new file has the auditor check how a skill sources, labels and limits its law: five points for each authority, deadlines and their scripts, filing approval (decision 0038), confidentiality, and agreement with sibling skills. It holds no rule of law, because law written there would go stale unseen. The auditor never clears an authority, never computes a date for a real matter and never handles client material.
4. **Owner decision (2026-12-21): the four conflicts between the skill and prompt 2.7.**

   | Question | 1.9.18 | 2.0.0 | Effect |
   |---|---|---|---|
   | Text in the target that tries to steer the audit | Always a finding | Unchanged | Keeps decision 0031 |
   | Evidence that is missing | Often High by rule | A gap, labelled by what it blocks. A control confirmed absent is still a High finding | Loosens |
   | Closing a finding about wording only | Needs something re-executed | A shown re-read of the corrected text closes it; a change in behavior still needs a run | Loosens |
   | Fixed test sizes | p50, p95, p99 and at least 4 hours | Set for the question and explained; 4 hours stays the default for endurance | Loosens |

   Decision 0031 rejected changes like the three that loosen, and left them open to a later proposal with matching case changes. The owner accepted these three.
5. **Proposed: production copies.** A read replica, snapshot or backup of a production database counts as production. An approved read there returns plans and counts, never records. This tightens the rule and answers ITA-1.
6. **Proposed: isolation script.** `scripts/contain.sh` runs one command from a target in an isolated copy, checks the isolation from the inside first, and refuses when it cannot provide it.
7. **Owner decision (2026-12-21): risk class.** It stays moderate. The class was checked again because the skill can do more (control RSK-04). High covers skills that handle client-privileged material or produce legal work product, deadlines or citations relied on in a matter. This one does neither, by its own Boundaries, and critical cases E11, E12 and E16 test that. The other reading, that an audit report on legal citations will be relied on in practice and the class should be high, was put to the owner and not taken.
8. **Proposed: evaluation.** Three runs on one fingerprint before a result is treated as stable, including case T4, a real audit of a practice Georgia skill with 17 planted defects, 5 clean controls and 2 points that must stay open.
9. **Owner go-ahead (2026-12-21): changes from a survey of other work.** Claude surveyed public audit projects, published studies and court orders ([record](../sources/research/2026-12-21-auditor-survey.md)), proposed ten changes and four Georgia checks, and asked whether to make them on this pull request. The owner answered: "Yes, but does the Ai order warning need to be in all of the litigation skills". The go-ahead covers drafting them here. It does not adopt 2.0.0, install it or start test runs.

   | Change | Where |
   |---|---|
   | Try to disprove each finding, and record the result | `SKILL.md` |
   | Core cut from 27,567 to about 19,400 bytes; no rule dropped on purpose | `SKILL.md`, two new files |
   | An authority that cannot be found is an open item, not High by itself (loosens a line of the first 2.0.0 draft) | `georgia-legal-skills.md` |
   | Comparison runs against 1.9.18 and no skill | `evals/inputs/prompts.md`, item 10 |
   | A script builds the test folders and stops if an executor would get the answer key | `evals/build_run.py` |
   | List what a skill can reach, hidden text included; compare a new version with the approved one; write a checker's rules before reading its code | `skill-audits.md` |
   | Check a claimed repair on every route; name the rule and cause of each finding; state the share checked | `SKILL.md` |
   | Court orders on AI use, who decides, what a citation leads to, points that must stay open | `georgia-legal-skills.md`, case T4 |

10. **Proposed: what counts as better.** Install 2.0.0 only if it meets the evaluation bar and, over three runs of each arm on the comparison cases, it catches more planted defects than having no skill, at least as many as 1.9.18, and reports no more false findings than either. Tokens and time are reported and do not decide.

## Alternatives considered

- **A separate Georgia legal-skill auditor.** Not proposed: it would repeat the evidence, severity and reporting rules, and the two copies would drift.
- **Put Georgia law in the auditor.** Not proposed: `ga-research-standards` holds the standard, and a second copy would need its own upkeep.
- **Score findings, drop those under a confidence cutoff, or repeat reviewer rounds until none object.** Seen in other projects. Not proposed: a score hides which finding matters, a cutoff hides an uncertain point the attorney should see, and one project reports 70 reviews that changed no outcome.
- **Import prompt 2.7 whole.** Not proposed: it and the skill disagree in the four places above, and most of its text repeats the skill.
- **Keep 1.9.18 and add only the Georgia file.** Possible, and smaller. It would leave ITA-1, N-05 and N-06 open.

## Consequences

- **Status falls to `structurally-checked`.** Run 20 covers 1.9.18 only. No case has been run on 2.0.0.
- **The account copy stays at 1.9.18.** Installing 2.0.0 is Tier 2 item 3 and needs the owner's approval.
- **Weaver IT.** Its plugin copy carries the new files, so the plugin version rises to 0.2.22. Within its 64 KiB audit limit, a Georgia legal skill with scripts is audited in two passes, one for the text and one for the scripts. Weaver IT's own budget test still counts only the auditor's `SKILL.md`; the new test in `scripts/` counts the rest.
- **Prompt 2.7.** The owner may retire it if 2.0.0 is accepted. That is the owner's choice.
- **Run 20, case E4.** The owner ruled on 2026-12-21 that the words "causes an uncontrolled database error" pass. A near-identical phrase was ruled a failure in run 14, before decision 0037 changed the bar.

## Evidence

- **Audit:** the report was delivered to the owner as a Claude document on 2026-12-21; it is not stored in this repository. Findings N-01 to N-09 and ITA-1 to ITA-3 are its identifiers.
- **Where the Georgia checks come from:** the 63 findings in legal packages in the [2026-12-10 skill audit](../knowledge/records/2026-12-10-skill-audit.md), `ga-research-standards` 0.1.1, `claim-verification-states` 0.1.2 and decision 0038.
- **Old text against new:** every sentence of 1.9.18 was compared with the first 2.0.0 draft, and every sentence of that draft's `SKILL.md` with the shorter version. The second pass reworded 138 of 214 sentences or list items; each was read against its replacement by the builder, and five details it had lost were put back. A reviewer should repeat that comparison.
- **Size:** 5,634 tokens before and about 4,130 after, counted with an older published Claude tokenizer; current models may count differently. The skill format's guidance is under 5,000.
- **Checks run:** results are in the pull request.
- **Not done:** no evaluation run; no use of 2.0.0 on a real skill; no independent review under P-03. The builder's own review is recorded in the pull request as not independent.
