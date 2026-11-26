# Adaptation record — performance

One entry per change from the upstream revision named in INSPECTION.md. The package is MIT; no in-file notice is required.

- **Upstream revision adapted from (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00 (still upstream `HEAD` on 2026-11-26, checked with `git ls-remote`)
- **Upstream license:** MIT (Copyright (c) 2026 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (Responsive images) | The hero `<picture>` example's fallback `<img>` changed from `loading="lazy" decoding="async"` to `loading="eager" fetchpriority="high"`, with a sentence that lazy loading is for below-the-fold images only. | The example is named "hero" and the skill's own next section says the above-fold LCP image loads eagerly with high priority; a copied example would have lazy-loaded the likely LCP image. web.dev, "The performance effects of too much lazy loading" (read 2026-11-26): lazy-loading only images below the fold "results in a complete reversal of the LCP regression". | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 2 | `SKILL.md` (Variable fonts) | `format('woff2-variations')` became `format('woff2')`, with a comment naming the legacy string. | MDN `@font-face` `src` (read 2026-11-26) lists `format("woff2-variations")` among "older non-normalized format() values ... for backward-compatibility reasons"; plain `woff2` is the normalized keyword. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 3 | `SKILL.md` (View Transitions) | Same-document label "Baseline 2026" became "Baseline Newly available since October 2025 (Firefox 144)". Cross-document label "Chromium-stable" became Chrome and Edge 126+, Safari 18.2+, Firefox partial or absent, progressive enhancement. | web.dev, "Same-document view transitions have become Baseline Newly available" (published 16 October 2025): Firefox 144 made them Baseline Newly available on 14 October 2025. Cross-document support from caniuse "View Transitions (cross-document)" read 2026-11-26 through a page summary (Source-reported: Safari 18.2+ supported, Firefox partial). | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 4 | `SKILL.md` (Third-party scripts) | The code block is marked `html` and uses HTML comments; "Delay until interaction" became "Delay until the widget scrolls into view"; "Blocks main thread" became "Parser-blocking". | The snippet is HTML with `//` comments that would render as text; the loader uses `IntersectionObserver` (visibility), not an interaction event; a classic script blocks the parser, which is the precise cost. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 5 | `SKILL.md` (Virtualize long lists) | CSS moved out of a `javascript` block into a `css` block, the text now says `content-visibility` skips rendering but is not virtualization, and `contain-intrinsic-size: 0 50px` became `auto 50px`. | CSS inside a JavaScript block is a syntax error if copied. MDN `contain-intrinsic-size` (read 2026-11-26): `auto <length>` stores the rendered size and uses it when the element skips its contents, so estimates need not be precise. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 6 | `SKILL.md` (Service worker caching) | The cache-first example caches only `response.ok` responses, and a sentence explains when cache-first is safe (content-hashed assets, or a renamed cache with old caches deleted on `activate`). | Without the check an error response is cached and served until the cache name changes; cache-first on unhashed files serves stale code indefinitely. (Judgment from the code; not run.) | 2026-11-26 | Claude (claude-opus-5-5), daily review |

## Upstream changes since adaptation

None: upstream `HEAD` is still the pinned revision on 2026-11-26.
