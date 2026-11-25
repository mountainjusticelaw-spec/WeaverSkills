# Adaptation record — ga-quality-check

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (before first section) | Added a WeaverSkills note that USCR 6.4 governs motions to compel, not hearing settings, with the USCR 6.3 request timing. | The package's own bundled USCR text contradicts the citation. | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (Pass 1) | Changed `python3 plugins/ga-court-docs/scripts/format-check.py` to `python3 scripts/format-check.py`. | The upstream plugin path does not exist inside a packaged skill. | 2026-11-17 | Claude (claude-opus-5-5) |
| 5 | `scripts/format-check.py` | Checks paper size, margins, and footer in every section (not only the first); counts a footer only when a section references it through `document.xml.rels`; resolves spacing and size inherited from `styles.xml` (styles, `basedOn`, `docDefaults`, then Word's single spacing and 10 pt) instead of warning and exiting 0; treats navy `000080`/`00008B` as a color marking; reports a malformed .docx as `Structure` FAIL instead of a traceback. Identical in all six packages. | Codex review of PR #21: each let a non-compliant filing pass (A4 later section, orphaned footer, inherited single-spaced 10 pt text, navy body text) or crashed the pre-filing check; covered by scripts/test_ga_court_docs.py. | 2026-11-25 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-quality-check`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
