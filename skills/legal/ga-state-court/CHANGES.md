# Adaptation record — ga-state-court

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (discovery) | "The discovery period is set by the Uniform State Court Rules" replaced: there is no separate State Court discovery rule; USCR 5 applies in State Court, so read the current USCR 5.1 and check for an extension order. | Audit STC-1. Checked against `../ga-law-references/references/court-rules/uniform-state-court-rules.md`, which records that State Court adopts USCR 5. | 2026-12-10 | Claude (audit fixer) |
| 4 | `SKILL.md` (jurisdiction, rules, answer, summary judgment, discovery, agent behavior); version 0.3.0 | Superior-exclusive matters stated as § 15-7-4(a)(2) has them (felony trials, title to land and divorce exclusive under art. VI, § IV, ¶ I; equity shared by Superior Court with the state-wide business court and the Georgia Tax Court, never State Court; plus statutory reservations); "73 counties" from the Council of State Court Judges; State Court Rule 6.2 (response 30 days after service or on the hearing date, whichever is sooner) added as a State Court quirk and to the pre-drafting checks, with the summary-judgment exception (§ 9-11-56(c) controls opposing affidavits, *Milestone v. David*; late briefs need not be considered); § 9-11-4(d) 60-day waiver answer; § 9-11-56(c) 30 days and the USCR 6.3 Request for Oral Hearing; § 9-11-33 limit of 50 including subparts. | Daily review 2026-12-12: the skill did not state the shorter State Court response deadline, the one rule that makes State Court motion practice differ from Superior Court, and left several fixed periods as "verify the rule's number". Sources in `reviews/daily/2026-12-12.md`. | 2026-12-12 | Claude (daily review) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-state-court`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
