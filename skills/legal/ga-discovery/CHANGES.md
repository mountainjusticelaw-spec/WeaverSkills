# Adaptation record — ga-discovery

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` frontmatter | `metadata.version` set to `0.3.0`. | It still read `0.1.0` (upstream) while `catalog.json` recorded `0.2.0`. | 2026-12-04 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (description, clock table, interrogatories, RFP, RFA) | The 45-day period is stated as the statute gives it: a defendant may take until 45 days after service of the summons and complaint, whenever the requests were served; the later of that date and 30 days after service of the requests governs. Service-without-leave timing for interrogatories added. | Upstream tied the 45 days to requests "served with the summons" and counted them from service of the requests. §§ 9-11-33(a)(1)-(2), 9-11-34(b)(2), 9-11-36(a)(2) (FindLaw snapshot in `ga-law-references`, current as of 2024-03-28) run them from service of the summons and complaint. A defendant served with requests a week after the complaint would have been told the wrong date. | 2026-12-04 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (new subsection) | Added requests to non-parties under § 9-11-34(c): copy to all parties, objection, good cause on a motion to compel, sharing what is produced, and the medical-records notice in (c)(2). | The usual Georgia route for non-party documents was missing; only subpoenas were described. Text read in the same snapshot. | 2026-12-04 | Claude (claude-opus-5-5) |
| 6 | `SKILL.md` (clock table) | Added the discovery stay while a pre-answer motion to dismiss is pending, O.C.G.A. § 9-11-12(j) (SB 68, 2025), citing the firm's record in `ga-personal-injury/references/deadlines.md` (labelled Verified there). | Upstream predates SB 68; the stay changes when discovery may proceed and how the period runs. Raised by the independent reviewer of this change; the text was not re-read today. | 2026-12-04 | Claude (claude-opus-5-5) |
| 7 | `SKILL.md` (Discovery in Magistrate Court) | States the magistrate civil cap by filing date: $15,000 for actions filed through December 31, 2026, $25,000 for actions filed on or after January 1, 2027. | HB 999 (2026), Act 707, § 3 amends O.C.G.A. § 15-10-2(a)(5) from $15,000.00 to $25,000.00 and § 4(b) applies it "to any actions filed on or after" January 1, 2027. Verified: legis.ga.gov "AS PASSED HOUSE AND SENATE" text, document 249095, sha256 d59207a7…, downloaded 2026-12-10 and again 2026-12-11 (same hash); signature on 2026-05-12 as Act 707 Source-reported (LegiScan). B-184. | 2026-12-11 | Claude (daily review 2026-12-11) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-discovery`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
