# Third-party notices

## docuchat.app — passage normalizer

`scripts/evidence_ingest.py` function `_norm_map` is adapted from `pipeline/verifier.py` of
https://github.com/janderswag/docuchat.app at revision `f37a93ec344d93c5d456c84ad954942687779be2`
(file SHA-256 `c8e9b8436ded3d2aa10df0595b2b8da55f42120ec00e66d1392bbbc4b20d50c4`).

Kept from the original: keeping the hyphen when a line wraps at a hyphen, collapsing whitespace,
case folding, and the map from each normalized character back to its raw index.

Changed in 0.1.0: `casefold` instead of `lower`, typographic dashes folded to `-`, and an optional pass
that removes a line-wrap hyphen entirely.

Removed in 0.2.0 because they equate characters that carry meaning: Unicode NFKC (replaced by an
explicit ligature table), deleting quote characters (curly quotes now fold to straight ones; quote
marks are stripped only at the ends of the quote), HTML-entity decoding, and dropping backslashes.
The result is labelled `normalized` or `normalized_dehyphenated`, never `exact`, and is never called
"verified".

Not used: the original module's chunk lookup, answer parsing, and its labelling of a substring match
as a verified citation.

License of the adapted code:

```
MIT License

Copyright (c) 2026 Jacob Anderson

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Design ideas without copied code

These informed the design; no code from them is in this package.

| Source | Revision | License | Idea used |
|---|---|---|---|
| shcherbak-ai/contextgem | `c4810412cdb6648c38d114d152711a18a989c7ea` | Apache-2.0 | References point at addressable source units (paragraph and sentence IDs); the cited text is taken from the source, not from the extractor |
| Exculpata/exculpata | `bd9fb6156fce7dfd571699cc1d848501a35476df` | Apache-2.0 | Per-page records with image evidence and a `needs_ocr` state; source-version identifiers and excerpt digests on references; human review status kept separate from support; matches never cross extracted units |
| vanGodLEE/CiteOrDie | `09be59a56666ea52bb7a6570617df36f3cbaf45c` | MIT | Counter-example: its similarity (0.85) and keyword-overlap (0.70) fallbacks count as "evidence bound". This package has no fuzzy fallback |

## Runtime dependencies (not bundled)

| Component | License | Use |
|---|---|---|
| pypdf 6.x | BSD-3-Clause | Native text and page images (required) |
| Tesseract OCR 5.x | Apache-2.0 | OCR (optional system tool) |
| poppler-utils `pdftoppm` | GPL-2 or GPL-3 (Debian copyright record for the installed poppler-utils) | Page rasterization for OCR (optional system tool, invoked as a separate program) |
