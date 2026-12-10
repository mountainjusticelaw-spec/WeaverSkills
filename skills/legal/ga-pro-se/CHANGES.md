# Adaptation record — ga-pro-se

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (description, Magistrate row, answer clock, pitfalls) | Added the 7-day dispossessory answer (O.C.G.A. § 44-7-51(b)) to the description, the Magistrate Court row, a warning after the 30-day clock, and pitfall 2; the Magistrate row now cites § 15-10-2(a)(5) and (a)(6) and *Atlanta J's, Inc. v. Houston Foods, Inc.*, 237 Ga. App. 415 (1999), for the dispossessory rent judgment not being limited by the $15,000 cap. | Audit PRO-1 (critical) and PRO-3: the skill gave only the 30-day clock. Verified: § 44-7-51(b) and § 15-10-2 on law.justia.com (2025 code), read 2026-12-10; Atlanta J's on CourtListener, read 2026-12-10. | 2026-12-10 | Claude (audit fixer) |
| 4 | `SKILL.md` (service, pauper filing) | Service bullet: § 9-11-4(d) is waiver of service; certified process servers are § 9-11-4.1 and may serve only where the sheriff of the county allows them. Added § 9-15-2(d) judge review of a pro se pauper filing before it is filed. | Audit PRO-2 and PRO-5. Verified: §§ 9-11-4, 9-11-4.1, 9-15-2 on law.justia.com (2025 code), read 2026-12-10. | 2026-12-10 | Claude (audit fixer) |
| 5 | `SKILL.md` (entity representation, pitfall 1) | Entity representation restated from Uniform Magistrate Court Rule 31 (officer or full-time employee designated as agent, shown by sworn affidavit or supporting documents). Pitfall 1 no longer treats Superior Court as the wrong forum for debt and tort suits; State Court jurisdiction is concurrent with Superior Court (§ 15-7-4(a)(2)). | Audit PRO-6 and PRO-4. Verified: UMCR 31 in the Council of Magistrate Court Judges PDF dated 2022-05-06 on georgiacourts.gov; § 15-7-4 on law.justia.com (2025 code); both read 2026-12-10. | 2026-12-10 | Claude (audit fixer) |
| 6 | `SKILL.md` | Independent review of the audit fixes: the eviction warning no longer says the 15-day open-default window does not apply (it now says to check §§ 44-7-51 and 9-11-55 first); the *Atlanta J's* citation notes it was decided under the earlier $5,000 cap and says to check later treatment | The reviewer found no authority for the default-window statement and asked for the caution the `ga-magistrate` cite already carries | 2026-12-10 | Claude (skill audit, review revision) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-pro-se`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
