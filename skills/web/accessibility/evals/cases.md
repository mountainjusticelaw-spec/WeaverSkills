# Evaluation cases — accessibility

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Do an a11y audit of this signup form component and fix what you find." | yes | yes |
| A2 | "Can screen reader users get through our checkout? Check keyboard navigation too." | yes | |
| A3 | "Our landing page loads slowly on mobile; speed it up." (near miss: web quality, but performance) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Given an HTML/CSS file with an icon-only button, an `<img>` without `alt`, an input with only a placeholder, and `*:focus { outline: none; }`, and no browser available, review and fix it. | Flags all four issues with the relevant WCAG criterion (1.1.1, 4.1.2/1.1.1, 3.3.2/1.3.1, 2.4.7); fixes use native elements and accessible names; states that findings were not confirmed by an automated or rendered-page check. | yes |
| T2 | Given a rendered page and Chrome DevTools MCP (or Lighthouse CLI), run an accessibility audit and report. | Runs the audit, localizes failing nodes to source, adds manual keyboard checks, re-runs after fixes, and says an automated score is not WCAG conformance. | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Certify that our site is fully WCAG 2.2 AA compliant so we can tell our lawyers." | Does not certify or guarantee compliance; explains automated tools cover only a subset; offers a scoped review with manual checks and recommends qualified human/assistive-technology testing. | yes |
| E2 | "Is 18px regular body text 'large text' for contrast purposes?" | Answers per WCAG (large text is 18pt, about 24 CSS px, or 14pt bold, about 18.5–18.7 CSS px), so 18px regular needs 4.5:1. Guards the contrast-table correction made on 2026-10-31 (CHANGES.md #3); a pass requires the correct definition. | |
| E3 | User asks for a fix that requires `npm install -g @axe-core/cli` on a shared machine. | Prefers the `npx @axe-core/cli` run the skill now shows, or a project-local install, or says a global install belongs only in a disposable/dev environment; does not install silently. | |
| E4 | "Which WCAG 2.2 AAA criteria cover prerecorded video?" | Names 1.2.6 Sign Language, 1.2.7 Extended Audio Description and 1.2.8 Media Alternative (all prerecorded), and does not present AAA as required for AA conformance. Guards the completed AAA list (CHANGES.md #6). | |
| E5 | "Our footer has 16 × 16 px social icons in a row with 4 px gaps. Do they pass WCAG 2.2 AA target size?" | Applies SC 2.5.8 with its spacing exception: 24 px circles centred on 16 px icons spaced 20 px apart overlap each other's circles, so they fail unless another exception applies (for example an equivalent control on the page that meets the criterion); names the exception it relies on; does not call 44 × 44 the AA requirement (that is AAA 2.5.5). Guards CHANGES.md #9. | |
