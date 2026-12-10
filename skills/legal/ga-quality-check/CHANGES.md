# Adaptation record — ga-quality-check

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (before first section) | Added a WeaverSkills note that USCR 6.4 governs motions to compel, not hearing settings, with the USCR 6.3 request timing. | The package's own bundled USCR text contradicts the citation. | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (Pass 1) | Changed `python3 plugins/ga-court-docs/scripts/format-check.py` to `python3 scripts/format-check.py`. | The upstream plugin path does not exist inside a packaged skill. | 2026-11-17 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (Pass 2 checklist, pre-filing failures) | Proposed-order item cites a Rule Nisi with a USCR 6.3 request instead of "USCR 6.3/6.4". Wrong-court failure no longer treats Superior Court as the wrong forum for debt and tort suits (State Court jurisdiction is concurrent, § 15-7-4(a)(2)). | Audit QC-3 and QC-2. Verified: § 15-7-4 on law.justia.com (2025 code), read 2026-12-10. | 2026-12-10 | Claude (audit fixer) |
| 6 | `scripts/format-check.py` (copied byte-identical to the six packages that carry it) | Line spacing and font size now resolve each body paragraph's effective value (direct formatting, then the paragraph or run style chain, then `styles.xml` document defaults) and take the mode over all text paragraphs, not the first explicit value; the footer check ignores the cached results of pagination fields (PAGE, NUMPAGES, SECTIONPAGES; complex and simple) when looking for a document title, so "Page 1 of 3" with no title fails, while a title shown by another field (DOCPROPERTY Title, STYLEREF) still counts (narrowed after the Codex review on PR #117); navy (000080) and dark blue (00008B) are no longer treated as black. | Audit 2026-12-10 (findings FPK-2, QC-1, SWF-1, QC-4 and the spacing and size findings): a single-spaced document whose first paragraph was double-spaced passed, a title-less "Page 1 of 3" footer passed because the field results read as text, and colored text passed; the packages require black ink. Regression tests in `scripts/test_ga_court_docs.py` fail on the earlier script and pass now. | 2026-12-10 | Claude (audit fixer) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-quality-check`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
