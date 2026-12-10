# Adaptation record — accessibility

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that. (This package is MIT; no in-file notice is required.)

- **Upstream revision adapted from (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00
- **Upstream license:** MIT (Copyright (c) 2026 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | In References, replaced the link `[Web Quality Audit](../web-quality-audit/SKILL.md)` with plain text naming the upstream `web-quality-audit` skill in addyosmani/web-quality-skills and stating it is not included in this repository. | Broken relative path: the sibling skill was not imported. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 2 | `SKILL.md` | Added one paragraph after the "If the live tools are unavailable..." paragraph: when neither live tools nor Lighthouse CLI/axe can run, review source against the guidance and testing checklist and label each finding as not confirmed by an automated or rendered-page check. | Upstream required Lighthouse CLI or axe as the fallback, with no fallback if those are unavailable (no browser, Node.js or network). The firm requires a stated fallback and honest labelling of unverified findings. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 3 | `SKILL.md` (contrast table) | Large-text thresholds corrected from pixels to points: 18pt / 14pt bold, with CSS-pixel equivalents of about 24px / 18.5px. | WCAG 2.2 defines large scale text as "at least 18 point or 14 point bold" (https://www.w3.org/TR/WCAG22/, accessed 2026-10-31); W3C Understanding SC 1.4.3: "1pt = 1.333px, therefore 14pt and 18pt are equivalent to approximately 18.5px and 24px" (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html, accessed 2026-10-31). | 2026-10-31 | Claude (lead), targeted repairs |
| 4 | `SKILL.md` (contrast example) | Corrected the example ratios: `#999` on `#fff` is about 2.85:1 (was "2.5:1"); `#333` on `#fff` is about 12.6:1 (was "7:1"). | Computed with the WCAG 2.2 relative-luminance formula (daily review 2026-11-25). The labels were wrong, though the pass/fail verdicts were right. Closes this item of B-036. | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 5 | `SKILL.md` (testing checklist) | Replaced `npm install @axe-core/cli -g` then `axe <url>` with `npx @axe-core/cli <url>`. | A global install changes the host beyond the project (INSPECTION.md conflict row); `npx` runs the same CLI without it. | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 6 | `references/WCAG.md` (Level AAA) | Added the eight missing AAA criteria: 1.2.6, 1.2.7, 1.2.8, 1.2.9, 1.3.6, 1.4.7, 2.5.5, 2.5.6, in criterion order. The list now has all 31. | Checked against the W3C WCAG 2.2 Recommendation of 12 December 2024 (https://www.w3.org/TR/WCAG22/, read 2026-11-25), which lists 31 AAA criteria. One-line descriptions are paraphrases. | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 7 | `SKILL.md` (contrast table, media, focus visible) | Non-text contrast row marked AA only; `audio/mp3` became `audio/mpeg`; the focus-outline comment no longer claims text-colour contrast covers the outline. | Audit findings A11Y-7 (SC 1.4.11 is Level AA; there is no AAA non-text criterion), A11Y-8 (the registered MP3 type is `audio/mpeg`, RFC 3003), A11Y-1 (SC 1.4.11 measures the indicator against adjacent colours). | 2026-12-10 | Claude (audit fixer) |
| 8 | `references/A11Y-PATTERNS.md` | `<dialog>` sentence limited to `showModal()`; the error pattern defines `errors`, adds the `#error-summary` element, drops `aria-live` from the field wrapper and focuses only the first invalid field; the announcer regions get the ids the helper looks up. | Audit findings A11Y-5, A11Y-2, A11Y-3, A11Y-6: the old snippet referenced an undefined `errors` and a missing `#error-summary`, then moved focus away from the field it had just focused, contradicting SKILL.md; `getElementById('polite-announcer')` found no element. The new error-handling JS passes `node --check`. | 2026-12-10 | Claude (audit fixer) |

Verified with `python3 scripts/upstream.py diff` on 2026-10-31 for changes 1–2; changes 3–6 are recorded in `UPSTREAM.json` under `local` and reviewable with the same command.

## Upstream changes since adaptation

None: upstream `HEAD` was still the pinned revision on 2026-11-25 (`git ls-remote`).

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
