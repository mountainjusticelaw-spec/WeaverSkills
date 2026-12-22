# Adaptation record — ga-statewide-format

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (Platform notes) | Added a Platform notes section: the `scripts/office/*` commands come from a separate docx skill that is not in this package or repository, with what to do when it is absent. | Audit SWF-2. Checked: no `scripts/office/` path exists in this repository (find, 2026-12-10). | 2026-12-10 | Claude (audit fixer) |
| 4 | `scripts/format-check.py` (copied byte-identical to the six packages that carry it) | Line spacing and font size now resolve each body paragraph's effective value (direct formatting, then the paragraph or run style chain, then `styles.xml` document defaults) and take the mode over all text paragraphs, not the first explicit value; the footer check ignores the cached results of pagination fields (PAGE, NUMPAGES, SECTIONPAGES; complex and simple) when looking for a document title, so "Page 1 of 3" with no title fails, while a title shown by another field (DOCPROPERTY Title, STYLEREF) still counts (narrowed after the Codex review on PR #117); navy (000080) and dark blue (00008B) are no longer treated as black. | Audit 2026-12-10 (findings FPK-2, QC-1, SWF-1, QC-4 and the spacing and size findings): a single-spaced document whose first paragraph was double-spaced passed, a title-less "Page 1 of 3" footer passed because the field results read as text, and colored text passed; the packages require black ink. Regression tests in `scripts/test_ga_court_docs.py` fail on the earlier script and pass now. | 2026-12-10 | Claude (audit fixer) |
| 5 | `SKILL.md` (governing rules, paper and legibility, signing, producing documents); version 0.3.0 | Adds USCR 36.1 (one side, blue or black ink, opaque white 8½ × 11, to the extent practical), 36.3 (exact nature in the caption), 36.4 (proposed-order preparer block; signature pages) and 36.16; replaces "format-check.py validates ... against this baseline" with a stand-alone list of what the script does and does not check and the hand checks, consistent with the `ga-quality-check` Pass 1 table. | Daily review 2026-12-12: the skill said no statewide rule governs paper, although USCR 36.1 does for paper, sides and ink, and it overstated the script in the same way `ga-quality-check` 0.2.x did (fixed there 2026-12-11). | 2026-12-12 | Claude (daily review) |
| 6 | `SKILL.md` | New section "Court orders on AI use"; `metadata.version` 0.3.0 → 0.3.1. | The skill drafts, checks or packages papers for filing and said nothing about court orders on AI use (decision 0049, B-208). | 2026-12-21 | Claude (claude-opus-5-6) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-statewide-format`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
