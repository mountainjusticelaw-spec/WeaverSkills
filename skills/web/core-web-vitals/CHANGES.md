# Adaptation record — core-web-vitals

One entry per change from the upstream revision named in INSPECTION.md. The package is MIT; no in-file notice is required.

- **Upstream revision adapted from (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00 (still upstream `HEAD` on 2026-11-25, checked with `git ls-remote`)
- **Upstream license:** MIT (Copyright (c) 2026 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (Speculation Rules caveats) | "Chromium-only. Safari and Firefox ignore the script" became: mostly Chromium; Chrome's documentation lists prerender as supported in Firefox Technology Preview and behind a flag in Safari; unsupported browsers ignore the script. | Chrome's prerender documentation (https://developer.chrome.com/docs/web-platform/prerender-pages, read 2026-11-25) shows those support states; "ignore" stays true for stable releases. | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 2 | `SKILL.md`, `references/LCP.md` (Next.js) | `<Image priority>` became `loading="eager" fetchPriority="high"`, with a note that Next.js 16 deprecates `priority` and 15 and earlier still use it. | Next.js 16 image docs (unpkg `next@16.2.7` `dist/docs/.../image.md`, read 2026-11-25): "Starting with Next.js 16, the `priority` property has been deprecated in favor of the `preload` property", and "In most cases, you should use `loading="eager"` or `fetchPriority="high"` instead of `preload`." | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 3 | `SKILL.md` (Next.js dynamic import) | Added a comment that `ssr: false` belongs in a Client Component file under the App Router. | Next.js lazy-loading guide shows `ssr: false` only inside `'use client'` files (Context7, `/vercel/next.js`, 2026-11-25). Source-reported for the exact error text. | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 4 | `SKILL.md` (React) | `<link rel="preload" ... fetchpriority="high" />` in JSX became `<img ... fetchPriority="high" />`, with React 19's `preload()` shown for late discovery only. | React DOM props are camelCase (`fetchPriority`); the lowercase attribute is not the documented prop (react.dev `<img>` and `<link>` reference via Context7, 2026-11-25). | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 5 | `SKILL.md` (Vue/Nuxt) | `<component :is="() => import('./Heavy.vue')" />` became `defineAsyncComponent(() => import('./Heavy.vue'))`. | Vue 3 treats a plain function as a functional component; lazy loading uses `defineAsyncComponent` (Vue docs, "Async Components", via Context7 2026-11-25). The upstream example would not render the component. The example is laid out as a whole single-file component (`<script setup>` plus `<template>`) so it can be pasted as written (Codex review on PR #41), and it declares `showHeavy` with a button that sets it, so the async import actually runs (Bugbot review on PR #41). | 2026-11-25 | Claude (claude-opus-5-5), daily review |
| 6 | `SKILL.md` (Measurement sources) | Added that LCP and Event Timing are available in all major current browsers since December 2025 (Safari 26.2), so RUM covers Safari and Firefox while CrUX stays Chrome-only. | web.dev, "LCP and INP are now Baseline Newly available" (published 17 December 2025): "The Chrome User Experience Report (CrUX) is only based on eligible Chrome users and this won't change." | 2026-11-25 | Claude (claude-opus-5-5), daily review |

## Upstream changes since adaptation

None: upstream `HEAD` is still the pinned revision on 2026-11-25.
