# Adaptation record — ga-fact-check

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` ("Georgia citation conventions"; "Where to verify") | Quoted Supreme Court Rule 22(2) and Court of Appeals Rule 24(d) (official reporter required; S.E. parallel not required); replaced "paywalled/copyrighted" with the copyright position after *Georgia v. Public.Resource.Org* (2020) and the free public-access copy; told the user to record each code site's edition date. | The skill presented the S.E. parallel as part of the rule and called the official code off limits; Rule 24(d) checked against the Court of Appeals rules effective 2025-10-09, Rule 22(2) against the firm snapshot. | 2026-12-06 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` ("Known-good Georgia anchors" → "Georgia citations already checked for existence") | Retitled and reworded: existence only, holdings not checked, never pick an authority because it is listed; flagged that *Wirth* (2009) predates the 2013 Evidence Code. | The upstream text called the list "verified" and told the agent to prefer anchoring propositions to it; INSPECTION.md recorded only existence checks. | 2026-12-06 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (red flags; new "Verdicts for Pass 1"; output example; Pass 4; frontmatter) | Garnishment: the whole former Chapter 4 (§§ 18-4-1 to 18-4-135) was repealed and replaced by SB 255 (Ga. L. 2016, p. 8, effective May 12, 2016), so reused numbers can point to different text; graded verdicts VERIFIED / MISMATCH / NOT FOUND / OUTSIDE COVERAGE / NOT CHECKED, design credited to the MIT-licensed `uk-citation-verification` skill by Matei Clej (read at lawve-ai/awesome-legal-skills `f9f28cdccbeb98bbdde010042ea9f525ca427c72`, `skills/uk-citation-verification-matei-clej/SKILL.md`, MIT `LICENSE` in that folder; the idea was rewritten for Georgia sources and no text was copied, so no license notice is carried); § 9-11-56(e) personal-knowledge rule; `metadata.version` 0.1.0 → 0.3.0. | The old text said only §§ 18-4-110 to 18-4-118 were repealed "effective 2016", and treated a CourtListener miss as "no such case", which would report a real case as fabricated. | 2026-12-06 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (Pass 1 connectors; output example) | Replaced the statement that CourtListener and Legal Data Hunter MCP servers are bundled with an instruction to use such a connector only if the session has one and to report NOT CHECKED otherwise; the example summary now counts 3 PASS / 2 WARN / 4 FAIL, matching its rows. | Audit 2026-12-10 (FC-1, FC-2): the upstream federal-laws dependency that carried those servers was not imported (catalog.json optional dependencies), and the example's summary disagreed with its four FAIL rows. | 2026-12-10 | Claude (audit fixer) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-fact-check`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
