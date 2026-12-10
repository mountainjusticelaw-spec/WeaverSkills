# Adaptation record — ga-gwinnett

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (Magistrate) | Removed "enhanced post-judgment discovery posture under § 9-11-69 where a dispossessory or distress judgment exceeds $5,000"; stated § 15-10-50 interrogatories and § 15-10-50(g) (§ 9-11-69 discovery available without a dollar trigger) and Uniform Magistrate Court Rule 40 (pretrial discovery by permission). | No statute or rule has a $5,000 trigger; § 9-11-69 has no magistrate provision (Verified: firm § 9-11-69 snapshot; § 15-10-50 and UMCR 40 read by a research agent 2026-12-08). Likely origin: an annotation to § 15-10-2 about the old $5,000 civil cap (Source-reported). | 2026-12-08 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (business docket, transfers, e-filing, description) | MABCD: Gwinnett's 2016 opt-in under Rule 1004 kept, "only county to enroll both" marked out of date (Fulton State joined January 2020), current participation flagged for the clerk, the Rule 1004 entry test added. "Superior Court Transfer Rules" replaced with the statewide Uniform Transfer Rules (Ga. Const. art. VI, § I, para. VIII; USCR 19.1). E-filing mandate stated as attorneys only (§§ 15-6-11, 15-7-5). `metadata.version` 0.1.0 → 0.3.0. | Gwinnett's transfer page reproduces the statewide rules T-1 to T-13; the "only county" claim was true in 2016 only (Source-reported: gwinnettcourts.com transfer page, Rule 1004 PDF and a 2016 news report, read by a research agent 2026-12-08; Verified by the independent reviewer: the Uniform Transfer Rules PDF, USCR 19.1 and the Fulton MABCD page). | 2026-12-08 | Claude (claude-opus-5-5) |
| 6 | `SKILL.md` (transfers, business docket) | Review fixes: the Uniform Transfer Rules costs trap added (costs paid within 20 days of the cost bill or the case automatically stands dismissed without prejudice; T-10(a), T-11; USCR 19.1(F), (G); T-11 not in magistrate courts); MABCD threshold worded as in `ga-fulton` with both sources; Fulton's MABCD exclusions added. | Independent review of the 2026-12-08 change (one required fix, two recommendations; the reviewer opened the Uniform Transfer Rules PDF and USCR 19.1). | 2026-12-08 | Claude (claude-opus-5-5) |
| 7 | `SKILL.md` (transfers) | Cursor Bugbot fix on PR #111: the 20 days run from mailing or delivery of the cost bill. | Verified: USCR 19.1(F), (G) on courtrules.net, read 2026-12-08 ("within 20 days of mailing or delivery of the cost bill"). | 2026-12-08 | Claude (claude-opus-5-5) |
| 8 | `SKILL.md` (court overview) | "not by dollar amount" replaced: jurisdiction is split mainly by subject matter, and Magistrate Court also has a $15,000 civil cap (§ 15-10-2(a)(5)). | Audit GWI-1. Verified: § 15-10-2 on law.justia.com (2025 code), read 2026-12-10. | 2026-12-10 | Claude (audit fixer) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-gwinnett`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
