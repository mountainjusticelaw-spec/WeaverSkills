# Adaptation record — ga-draft-order

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (description; opening; "Entry, signature, and effect"; checklist) | Entry of judgment now stated as filing the signed judgment with the fully completed civil case disposition form, which the prevailing party files (O.C.G.A. § 9-11-58(b)). | The skill said entry is signing and filing only; § 9-11-58(b) makes the disposition form a condition of entry and bars the clerk from entering the judgment without it (Verified: FindLaw text current as of 2024-03-28, read by a research agent; Justia 2025 edition read by the reviewer). "Unless the court otherwise directs" attached to effectiveness, as in the statute (Cursor Bugbot, PR #109). | 2026-12-06 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (new "Summary-judgment order" section; findings note) | Added the § 9-11-56(c) "no genuine issue as to any material fact" form, § 9-11-56(d) for partial grants, § 9-11-54(b) express determination and direction, § 9-11-56(h) and the § 5-6-34(b) ten-day certificate; noted that § 9-11-52 does not apply to motions except under § 9-11-41(b). | The description triggered on summary-judgment orders, but the body gave only the "FINDS" template, which invites the court to find disputed facts on a summary-judgment motion. | 2026-12-06 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` ("Default judgment order"; motion-to-compel template; frontmatter) | Default judgment: the 15-day opening period, evidence of damages for an unliquidated or ex delicto claim, either party's jury demand where the defendant put damages in issue, the 50 U.S.C. § 3931(b)(1) military-service affidavit with the "unable to determine" alternative, (b)(4) declaration and (b)(2) appointed attorney, and opening (§ 9-11-55(b)) versus setting aside (§ 9-11-60); motion to compel: optional expenses paragraph under § 9-11-37(a)(4)(A); `metadata.version` 0.1.0 → 0.3.0. | The old template let a proposed order award any sum on the pleadings and omitted the federal affidavit the court must require before a default judgment. | 2026-12-06 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-draft-order`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
