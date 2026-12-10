# Adaptation record — ga-draft-note

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (before first section) | Added a WeaverSkills note that USCR 6.4 governs motions to compel, not hearing settings, with the USCR 6.3 request timing. | The package's own bundled USCR text contradicts the citation. | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (opening, table, frontmatter) | Rewrote the opening to state USCR 6.3 as written (decided without hearing; summary-judgment "Request for Oral Hearing" with the motion or within 5 days after the response time) and removed the "USCR 6.3 / 6.4" authority from the table and description; the Rule Nisi and Notice of Hearing are described as court or local practice. Folded the 2026-11-17 correction note into the body. | Row 3 added a correcting note but left the wrong statements in the description, the opening paragraph and the table, so the skill contradicted itself. | 2026-12-05 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (new scaffold; checklist) | Added a Request for Oral Hearing scaffold and a USCR 6.7 emergency pointer; checklist asks for the assigned judge's hearing procedure. | USCR 6.3 makes the separate request the document that preserves summary-judgment argument; the skill had no template for it. `metadata.version` 0.1.0 → 0.3.0. | 2026-12-05 | Claude (claude-opus-5-5) |
| 6 | `scripts/format-check.py` (copied byte-identical to the six packages that carry it) | Line spacing and font size now resolve each body paragraph's effective value (direct formatting, then the paragraph or run style chain, then `styles.xml` document defaults) and take the mode over all text paragraphs, not the first explicit value; the footer check ignores cached field results (complex and simple fields) when looking for a document title, so "Page 1 of 3" with no title fails; navy (000080) and dark blue (00008B) are no longer treated as black. | Audit 2026-12-10 (findings FPK-2, QC-1, SWF-1, QC-4 and the spacing and size findings): a single-spaced document whose first paragraph was double-spaced passed, a title-less "Page 1 of 3" footer passed because the field results read as text, and colored text passed; the packages require black ink. Regression tests in `scripts/test_ga_court_docs.py` fail on the earlier script and pass now. | 2026-12-10 | Claude (audit fixer) |
| 7 | `SKILL.md` (Notice of Hearing row; checklist) | The Notice of Hearing row and a new checklist item state that the motion and notice are served at least 5 days before the hearing unless the Civil Practice Act or an order fixes another period (§ 9-11-6(d)), and a summary-judgment motion at least 30 days before (§ 9-11-56(c)). | Audit 2026-12-10 (DN-1): the skill gave no service period for a notice of hearing. Text read in O.C.G.A. §§ 9-11-6(d) and 9-11-56(c) (Justia, 2025 code). | 2026-12-10 | Claude (audit fixer) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-draft-note`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
