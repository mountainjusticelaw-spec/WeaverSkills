# Adaptation record — ga-county-courts

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` frontmatter | `metadata.version` set to `0.3.0`, the catalog version. | One version number per package. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 4 | `SKILL.md` (description, step 4, agent-behavior paragraph) | Removed the statement that PeachCourt is "the eFileGA front end on a Tyler Odyssey backbone"; the step now lists Odyssey eFileGA, PeachCourt and GreenFiling/InfoTrack as the separate providers on the statewide chart, with a dated note. | The georgiacourts.gov e-file chart (read 2026-12-03) lists them as separate columns, and the firm's `ga-cobb` note treats them as separate platforms. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 5 | `SKILL.md` (step 4 note) | Removed "separate accounts"; the note now says the chart lists separate filing vendors and that sign-in sharing must be checked with the court and vendor. | Codex review of PR #106: the chart does not show whether accounts are separate. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 6 | `SKILL.md` (Magistrate Court locator and routing table); version 0.3.1 | Citation "§ 15-10-2(5)" corrected to "§ 15-10-2(a)(5)" in two places; routing-table equity row notes that equity is shared with the state-wide business court and the Georgia Tax Court (Ga. Const. art. VI, § IV, ¶ I) and is never State Court. | Finding left open by the 2026-12-11 independent review; the cap is in paragraph (a)(5). | 2026-12-12 | Claude (daily review) |
| 7 | `SKILL.md` (steps 1, 2 and 4); version 0.3.2 | Circuit count from the 2025 Code text of § 15-6-1 (51, after HB 158, SB 259 and SB 424 of 2024); State Court count from the e-file chart (71); the 'SB407 mandate, effective around 1/1/2019' replaced by the attorneys-only mandate in §§ 15-6-11(b)(1) and 15-7-5(b)(1) with the (b)(3) exceptions, and magistrate e-filing pointed to § 15-10-53; the stale B-160 parenthetical removed. | Daily review 2026-12-29: the text told pro se users e-filing was broadly mandatory; B-160 is done (both packages no longer carry the wording). Verified 2026-12-29: §§ 15-6-1, 15-6-11 and 15-7-5 read in the 2025 Code on Justia; e-file chart counted from georgiacourts.gov/efile-court-records. Not checked: whether a 2026 act amended § 15-6-1 (the 2026-12-28 acts check did not list it, Source-reported). | 2026-12-29 | Claude (daily review 2026-12-29) |
| 8 | `SKILL.md` | Row 7 corrected after independent review: the State Court count is of courts active for e-filing, not of every court. | Independent review of this branch by a separate agent (no part in drafting), each finding checked against the primary sources it named, 2026-12-29. | 2026-12-29 | Claude (daily review 2026-12-29) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-county-courts`.

## Upstream changes since adaptation

Checked 2026-12-29: upstream `66ab9d3` (2026-12-19) has no change to this skill's path since the pinned revision (`git log ff9c340..66ab9d3 -- <path>` empty). The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
