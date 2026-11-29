# Adaptation record — documentation-and-adrs

One entry per change from the upstream revision named in UPSTREAM.json. The package is MIT; no in-file notice is required, but the adapted passage carries a one-line comment.

- **Upstream revision adapted from (full SHA):** `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (upstream `HEAD` on 2026-11-29, checked with `git ls-remote` and a blobless clone). Previously pinned at `8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e` (2026-10-31), unmodified.
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani); `LICENSE` is byte-identical at both revisions.

## Upstream changes taken on 2026-11-29

`git diff 8bfcc1f..e997ac5 -- skills/documentation-and-adrs` changes only `SKILL.md` (four commits by Vedavyas Vayalpadu, 2026-11-02: `7be23cf`, `2e69bd4`, `7755fb6`, `551c59c`). All taken: a broader description (drift vocabulary), a "Documentation Drift" section, one Common Rationalizations row, two Red Flags and two Verification items. Re-retrieved with `scripts/upstream.py retrieve` at the new revision; `UPSTREAM.json` records it.

## Local changes

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (Documentation Drift script) | Paths held in quoted variables; a first branch reports "can't tell" when either `git log -1` returns nothing. | Verified defect: in a scratch repository the upstream script printed `current: changed together` for two misspelled paths, because both lookups return an empty string and `[ "" = "" ]` is true. With one path missing it fell through to `merge-base` errors. The repaired script printed `can't tell` in both cases and gave the same answers as upstream for the ordered cases. | 2026-11-29 | Claude (claude-opus-5-5), daily review |
| 2 | `SKILL.md` (Documentation Drift verdicts) | `stale` became `review: code changed after the doc`; both `current` verdicts became `no drift signal`; a paragraph says the check orders commits and does not read the text, names the diff to read, and adds paths with no commits, renames without `--follow`, and uncommitted edits to the "can't tell" cases. | Judgment: commit order shows where to look, not whether a document is accurate. Upstream's own rule ("never report it as current") is kept and applied to the cases the script cannot see. Verified in the scratch repository: a file renamed in a later commit and an uncommitted doc edit are both invisible to `git log -1 -- <path>`. | 2026-11-29 | Claude (claude-opus-5-5), daily review |

No other file differs from upstream revision `e997ac5`.
