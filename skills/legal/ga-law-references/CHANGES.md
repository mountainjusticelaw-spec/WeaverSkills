# Adaptation record — ga-law-references

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (e-filing section) | Added a WeaverSkills note with e-filing platforms for Fulton, Cobb, and Gwinnett verified 2026-11-17 against court and clerk websites. | Upstream skills contradict each other and two statements are out of date (see INSPECTION.md). | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (authority index) | § 9-11-4.1 described as the certified-process-server statute, waiver of service moved to § 9-11-4(d) (B-171); § 9-11-55 limited to "before final judgment"; § 9-11-60 added; magistrate entries split into § 15-10-2 (cap, no prejudgment attachment), § 15-10-41 (de novo appeal, no appeal from default) and § 15-10-43 (30-day answer); garnishment entries corrected (§ 18-4-4 is the garnishment period, answer § 18-4-10, § 18-4-5 $217.50 and 15% student-loan cap, § 18-4-6 as written, federal benefits by 42 U.S.C. § 407 and 31 C.F.R. Part 212, § 18-4-20, continuing and support articles); § 44-13-1 added and § 44-13-100 marked bankruptcy-only; § 44-7-56 added; the unsourced "only Georgia debt-side licensing regime" removed. Catalog version 0.2.0 → 0.3.0 (upstream `metadata.version` was already 0.3.0). | Self-represented filers following the index would have cited the wrong waiver statute, a nonexistent bank-answer rule and the bankruptcy exemption list outside bankruptcy (Verified: firm snapshots of §§ 9-11-4, 9-11-4.1, 9-11-55, 15-10-2, 15-10-41, 18-4-4 to 18-4-6, 18-4-15, 44-13-1, 44-13-100, 44-7-56; Source-reported, research agent 2026-12-09, for §§ 9-11-60, 15-10-43, 18-4-10, 18-4-20, the Title 18 ch. 4 article ranges and the federal sources). | 2026-12-09 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (§ 9-11-4.1 entry) | Review fix: § 9-11-4.1 described as the certified-process-server statute only; service by publication pointed to § 9-11-4(f)(1). | Independent review of the 2026-12-09 change (Verified: firm snapshot of §§ 9-11-4(f)(1) and 9-11-4.1; "publication" appeared only in FindLaw's heading). | 2026-12-09 | Claude (claude-opus-5-5) |
| 6 | `SKILL.md` (garnishment pointers) | Cursor Bugbot fixes on PR #112: the § 18-4-4 garnishment-period pointer adds continuing garnishment for support; the federal-benefits pointer notes the child-support and alimony exceptions (42 U.S.C. § 659; 31 C.F.R. § 212.4), marked not read. | § 18-4-4(c)(3) Verified, firm snapshot; § 659 and § 212.4 Source-reported. | 2026-12-09 | Claude (claude-opus-5-5) |
| 7 | `SKILL.md` (garnishment pointers) | Cursor Bugbot fix on PR #112: the five-day financial-institution period stated as excluding continuing and support garnishments (§ 18-4-4(c)(2)). | Verified against the firm snapshot. | 2026-12-09 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-law-references`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
