# Adaptation record — accessibility

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that. (This package is MIT; no in-file notice is required.)

- **Upstream revision adapted from (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00
- **Upstream license:** MIT (Copyright (c) 2026 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | In References, replaced the link `[Web Quality Audit](../web-quality-audit/SKILL.md)` with plain text naming the upstream `web-quality-audit` skill in addyosmani/web-quality-skills and stating it is not included in this repository. | Broken relative path: the sibling skill was not imported. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 2 | `SKILL.md` | Added one paragraph after the "If the live tools are unavailable..." paragraph: when neither live tools nor Lighthouse CLI/axe can run, review source against the guidance and testing checklist and label each finding as not confirmed by an automated or rendered-page check. | Upstream required Lighthouse CLI or axe as the fallback, with no fallback if those are unavailable (no browser, Node.js or network). The firm requires a stated fallback and honest labelling of unverified findings. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 3 | `SKILL.md` (contrast table) | Large-text thresholds corrected from pixels to points: 18pt / 14pt bold, with CSS-pixel equivalents of about 24px / 18.5px. | WCAG 2.2 defines large scale text as "at least 18 point or 14 point bold" (https://www.w3.org/TR/WCAG22/, accessed 2026-10-31); W3C Understanding SC 1.4.3: "1pt = 1.333px, therefore 14pt and 18pt are equivalent to approximately 18.5px and 24px" (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html, accessed 2026-10-31). | 2026-10-31 | Claude (lead), targeted repairs |

Verified with `python3 scripts/upstream.py diff`: the diff shows only these two changes.

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
