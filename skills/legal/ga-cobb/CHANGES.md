# Adaptation record — ga-cobb

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (e-filing section) | Added a WeaverSkills note with e-filing platforms for Fulton, Cobb, and Gwinnett verified 2026-11-17 against court and clerk websites. | Upstream skills contradict each other and two statements are out of date (see INSPECTION.md). | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` frontmatter | `metadata.version` set to `0.3.0`, the catalog version (it still read upstream's `0.1.0` while the catalog said `0.2.0`). | One version number per package. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 5 | `SKILL.md` (description, opening, e-filing heading and body, trap 5) | Removed the absolute "PeachCourt, NOT Odyssey eFileGA" statements; the text now says PeachCourt historically, a second option reported in 2026, confirm before filing. Added a dated note quoting the clerk's civil e-filing page as read on 2026-12-03 (PeachCourt only; State Bar members as registrants). Pro se e-filing marked as upstream-asserted. | The description and trap list contradicted the package's own 2026-11-17 note, and the clerk's page did not confirm the second option or pro se registration. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 6 | `SKILL.md` (domestic standing orders, trap 3) | Added a note that the 15-day/10-day affidavit deadlines, the 30-days-after-judgment seminar deadline and the $50 fee are upstream statements of Cobb order terms, not USCR 24.2 or 24.8 text; stated what USCR 24.2 and 24.8 actually provide; reworded the DRFA bullet, the seminar heading and trap 3 accordingly. | The upstream text attributed Cobb-specific deadlines to USCR 24.2, whose text (in `ga-law-references`) sets 5-day service. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 7 | `SKILL.md` (seminar bullets) | Marked the 30-day seminar deadline and $50 fee as upstream and unverified, with what USCR 24.8(D) says. | Codex review of PR #106: the bullets still stated the terms the note says not to state. | 2026-12-03 | Claude (claude-opus-5-5), daily review 2026-12-03 |
| 8 | `SKILL.md` (page setup; business court) | Page setup now follows `ga-statewide-format` as house defaults and says § 9-11-10(a) governs only the caption; the business-court paragraph adds that a qualifying commercial case may belong in the Georgia State-wide Business Court (ch. 15-5A, §§ 15-5A-3 and 15-5A-4 as in effect from July 1, 2026), with an instruction to read the current text. | Audit 2026-12-10 (CB-1, CB-2): O.C.G.A. § 9-11-10 covers the caption, paragraphs and exhibits and says nothing on margins, fonts or spacing (Justia, 2025 code); the Justia ch. 15-5A listing shows the State-wide Business Court sections. | 2026-12-10 | Claude (audit fixer) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-cobb`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
