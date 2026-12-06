# Adaptation record — ga-family-court

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (description; "What this venue handles" table) | Description: termination of parental rights moved to a juvenile-court flag; two trigger phrases dropped to stay under the 1,024-character limit. Table: termination of parental rights: juvenile court exclusive original jurisdiction (§ 15-11-10(3)(D)) except the superior court's Title 19 Chapters 6–9 jurisdiction; adoption: superior court exclusive (§ 19-8-2(a)); custody/support transfer (§ 15-11-15) and juvenile concurrent legitimation jurisdiction (§ 15-11-11); dependency row (§ 15-11-10(1)(C)). Cursor Bugbot on PR #109: the superior-court exception is limited to terminations those chapters provide for (legitimation example removed); USCR 24.2 emergency-action timing added; constitutional six-month-move venue exception stated in full. | The table said termination of parental rights is heard in the superior court, which sends most termination petitions to the wrong court. | 2026-12-06 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (family-violence section; filing mechanics) | Hearing within ten days and not later than 30, else the petition stands dismissed (§ 19-13-3(c), (e)); ex parte order lasts until dismissal or hearing (§ 19-13-3(b)); orders up to one year, convertible to three years or permanent (§ 19-13-4(c)); no clerk fee (§ 15-6-77); standardized forms promulgated under § 19-13-53 and distributed by the AOC (a court may modify them); nonresident-respondent rule (§ 19-13-2(b)). | The old text said the ex parte order is good "for up to 30 days" with a hearing "within ~30 days", missing the ten-day hearing rule and the automatic dismissal. | 2026-12-06 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (required filings; venue; pro se; frontmatter) | Financial affidavit and worksheet stated per USCR 24.2 (served 5 days before a hearing, statewide form, certificate of service filed, 15-day temporary-hearing notice); seminar per USCR 24.8 (attendance by court order, not on filing); divorce residency (six months, § 19-5-2) separated from venue (Ga. Const. art. VI, § II, ¶ I, with its nonresident and six-month-move exceptions; checked by the reviewer on Justia); `metadata.version` 0.1.0 → 0.3.0. | The skill called the affidavit a circuit-form "filing" and cited § 19-5-2 for venue, which is the residency statute (Verified on Justia, 2025 edition). | 2026-12-06 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-family-court`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
