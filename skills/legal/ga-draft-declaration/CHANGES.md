# Adaptation record — ga-draft-declaration

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (opening; affidavit-vs-declaration table; unsworn variants) | Replaced the "O.C.G.A. § 9-10-111 / § 24-1-2 framework" with O.C.G.A. § 9-1-1 (Uniform Unsworn Declarations Act, Ga. L. 2023, HB 80): available only to a declarant physically outside the United States and its territories, with the § 9-1-1(d)(2) exclusions, the § 9-1-1(e) medium rule and the § 9-1-1(f) form; § 16-10-70(a) perjury; kept 28 U.S.C. § 1746 for federal court and noted its separate out-of-country form. | § 9-10-111 is verification of an answer to a verified complaint and § 24-1-2 sets when the Evidence Code applies (both Source-reported from Court of Appeals opinions quoting them); neither authorizes an unsworn declaration (§ 24-1-2 Verified on Justia by the independent reviewer). § 9-1-1 text read on Justia (2025 Code), 2026-12-05. A domestic declarant following the old text could file an unsworn declaration a Georgia court would not accept. | 2026-12-05 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (opening; personal-knowledge section) | Stated all of § 9-11-56(e) (competence shown affirmatively; sworn or certified copies of referenced papers attached); warned that an "information and belief" statement does not meet § 9-11-56(e). | Matches the statute snapshot in `ga-law-references`; the old text offered an information-and-belief phrase for summary-judgment affidavits without that warning. | 2026-12-05 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` frontmatter | `metadata.version` 0.1.0 → 0.3.0 (catalog was 0.2.0); description names the narrow unsworn routes and two new trigger phrases. | Version string was stale; description promised an unsworn declaration "where permitted" without saying where. | 2026-12-05 | Claude (claude-opus-5-5) |
| 6 | `SKILL.md` | New section "Court orders on AI use"; `metadata.version` 0.3.0 → 0.3.1. | The skill drafts, checks or packages papers for filing and said nothing about court orders on AI use (decision 0049, B-208). | 2026-12-21 | Claude (claude-opus-5-6) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-draft-declaration`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
