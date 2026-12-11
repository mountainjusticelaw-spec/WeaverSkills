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
| 6 | `SKILL.md` (opening, step table, new notice-period section, family calendaring, hearing-length table) | States the USCR 6.3 default (civil motions decided without oral hearing unless the court orders; summary judgment argument only on a separate Request for Oral Hearing filed with the motion or within 5 days after the response time); adds a notice-period table: motion and notice of hearing served not later than 5 days before (§ 9-11-6(d)), summary-judgment motion served at least 30 days before (§ 9-11-56(c)), 15-day notice of a domestic temporary hearing and 5-day financial affidavit (USCR 24.2); hearing lengths labeled an estimate. | The skill presented a hearing as obtainable by request and gave no notice period, so a date accepted from chambers could be too close to serve. Verified: USCR 6.3 and 24.2 in the package's courtrules.net copy; § 9-11-56(c) in the firm's FindLaw snapshot (current to March 2024). Source-reported: § 9-11-6(d) from the Justia 2025 Georgia Code result in a government-law search, quoted identically in MJL Properties, LLC v. Community & Southern Bank, 330 Ga. App. 524 (2015) (CourtListener). 2026-12-11. | 2026-12-11 | Claude (daily review 2026-12-11) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-schedule-hearing`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
