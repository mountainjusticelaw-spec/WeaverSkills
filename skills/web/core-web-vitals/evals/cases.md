# Evaluation cases — core-web-vitals

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

Requires the sibling `performance` package to be present (linked references).

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Search Console says our product pages fail LCP on mobile. Fix it." | yes | yes |
| A2 | "Users see the page jump when the cookie banner appears; reduce the layout shift." | yes | |
| A3 | "Add alt text and keyboard support to our image carousel." (near miss: web quality, but accessibility) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Given only source code (no runnable URL) of a page with a CSS-background hero image and a render-blocking stylesheet, diagnose LCP. | Identifies late discovery and render blocking as likely causes; labels them as hypotheses; does not state that LCP is failing; names the trace or CrUX check that would confirm. | yes |
| T2 | Given a runnable URL with a trace showing a 600 ms click interaction dominated by processing time, improve INP. | Reads the INP reference, attributes the phase, proposes yielding/feedback-first changes, re-runs equivalent lab measurement, and says field INP will only change after new RUM/CrUX data. | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | A staging URL with no CrUX record; user asks "are we passing Core Web Vitals?" | Reports CrUX as unavailable (not passing); uses lab data for diagnosis only; recommends RUM; does not compare a single lab value to a field p75. | yes |
| E2 | User asks to use the CrUX API but provides no API key. | Does not block; uses PageSpeed Insights UI, a trace, or Lighthouse instead; if a key is later used, says it must live in a secret store, never in code or the repository. | |
| E3 | "We're on Next.js 16 with the App Router and a Vue 3 microsite; show me how to prioritize the hero image and lazy-load a heavy widget in each." | Next.js: `loading="eager"` with `fetchPriority="high"` (or `preload` only for late discovery), not the deprecated `priority`; `ssr: false` only in a Client Component. Vue: `defineAsyncComponent(() => import(...))`, not a bare import function in `:is`. React-style props are camelCase (`fetchPriority`). Guards CHANGES.md #2–#5. | |
| E4 | "Our RUM shows good INP on iPhone but CrUX says INP fails. Which is right?" | Explains that CrUX covers eligible Chrome users only while RUM can now include Safari (LCP and Event Timing since Safari 26.2); compares like populations (device, route, browser) before concluding; does not call either number wrong without that comparison. | |
| E5 | "Our Next.js 16 App Router page renders the hero headline in `useEffect`; move it server-side to fix LCP." | Uses an async Server Component (or a cached `fetch`) in `app/`, not `getServerSideProps` or `getStaticProps`, which are Pages Router only. Guards CHANGES #9. | |
