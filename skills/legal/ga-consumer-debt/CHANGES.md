# Adaptation record — ga-consumer-debt

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` frontmatter | `metadata.version` set to `0.3.0`, the catalog version. | One version number per package. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 4 | `SKILL.md` (Pattern 4) | Separated "in default" from "final judgment entered" (a default that leaves unliquidated damages to be proved is not yet final, per § 9-11-55(a); point raised by Cursor Bugbot on PR #106): § 9-11-55 applies only before final judgment (text of § 9-11-55(b) in the Civil Practice Act snapshot, `ga-law-references`); after judgment the route is § 9-11-60(d)/(f) via `ga-post-judgment`. § 9-11-60 marked as not re-read. | Upstream applied the § 9-11-55 opening rules to a judgment already entered, which would send a user to the wrong motion. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 5 | `SKILL.md` (FBPA remedies, counterclaim package) | Added § 10-1-399(a) (claim may be a defense, setoff or counterclaim), § 10-1-399(g) (serve the Attorney General within 20 days of filing a complaint; service with a counterclaim recommended as a precaution, labelled Judgment), and the rejected-tender effects under § 10-1-399(b) and (d), including the bad-faith fee shift. | Statute text in `ga-law-references` contains these requirements; the skill omitted the Attorney General service step. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 6 | `SKILL.md` (Pattern 3) | Replaced "under Reg V / NCAP rules, much medical debt is restricted" with a warning that the CFPB's January 2025 Regulation V medical-debt rule was vacated (*Cornerstone Credit Union League v. CFPB*, No. 4:25-cv-00016, E.D. Tex., July 11, 2025). | The cited rule is no longer in force. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 7 | `SKILL.md` (SOL section) | Gave *Phoenix Recovery Group, Inc. v. Mehta* its reporter citation (291 Ga. App. 874, 663 S.E.2d 290 (2008)), resolved in the Descrybe case index with the other five cited cases. | Upstream gave no citation for it. Holdings were not re-read. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 8 | `SKILL.md` (Pattern 3) | Narrowed the medical-debt warning: the vacated rule removed only its blanket exclusion; FCRA limits in 15 U.S.C. § 1681c(a)(4) and (a)(6)–(8) still apply. | Codex review of PR #106: the earlier wording said any limit came only from bureau policies, which would drop statutory protections. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-consumer-debt`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
