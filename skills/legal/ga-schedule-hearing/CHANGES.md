# Adaptation record — ga-schedule-hearing

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (e-filing section) | Added a WeaverSkills note with e-filing platforms for Fulton, Cobb, and Gwinnett verified 2026-11-17 against court and clerk websites. | Upstream skills contradict each other and two statements are out of date (see INSPECTION.md). | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (before first section) | Added a WeaverSkills note that USCR 6.4 governs motions to compel, not hearing settings, with the USCR 6.3 request timing. | The package's own bundled USCR text contradicts the citation. | 2026-11-17 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (description, opening, step table, e-filing, family calendaring) | Removed "under USCR 6.4" (three places); the Rule Nisi is described as a practice device. E-filing paragraph replaced: attorneys must e-file civil filings in superior court (§ 15-6-11(b)(1)), a non-attorney may file on paper at the courthouse (§ 15-6-11(b)(3)(B)); the Fulton/Cobb/Gwinnett platform bullets removed in favor of the 2026-11-17 note. Family calendaring: the financial affidavit and worksheet are served at least 5 days before the hearing under USCR 24.2, not "on file". | Audit SCH-1 to SCH-4. Verified: § 15-6-11 on law.justia.com (2025 code), read 2026-12-10; USCR 24.2 as captured in `../ga-law-references/references/court-rules/uniform-superior-court-rules.md` (courtrules.net). | 2026-12-10 | Claude (audit fixer) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-schedule-hearing`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
