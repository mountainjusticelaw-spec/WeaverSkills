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

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-draft-note`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
