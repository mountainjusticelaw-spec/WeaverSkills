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
| 2 | `SKILL.md` (Documentation Drift verdicts) | `stale` became `review: code changed after the doc`; both `current` verdicts became `no drift signal`; a paragraph says the check orders commits and does not read the text, names the diff to read, and adds paths with no commits, renames without `--follow`, and uncommitted edits to the "can't tell" cases. | Judgment: commit order shows where to look, not whether a document is accurate. Upstream's own rule ("never report it as current") is kept and applied to the cases the script cannot see. Verified in the scratch repository: an uncommitted doc edit is invisible to `git log -1 -- <path>` (the original claim that a later rename is also invisible was wrong; see row 3). | 2026-11-29 | Claude (claude-opus-5-5), daily review |
| 3 | `SKILL.md` (Documentation Drift script and paragraph) | The first guard also reports "can't tell" when either path does not exist in the working tree; a new branch reports "can't tell" when the doc's last commit only renamed it (`R100` in `git show -M --name-status`); the paragraph no longer says renamed files have no commits, and says a doc commit may be a reformat or rename with small edits. | Cursor Bugbot finding on PR #83, verified in a scratch repository: `git log -1 -- <path>` returns the rename commit for both the old and the new name, so after row 1 a pure rename made after the code's last change still printed "no drift signal: doc changed after the code", the false verdict E3 forbids. After the fix: new name prints "can't tell: the doc's last commit only renamed it", old name prints "can't tell: a path is missing…"; together, code later, doc later, divergent merge and misspelled paths unchanged. | 2026-11-29 | Claude (claude-opus-5-5), daily review |
| 4 | `SKILL.md` (Documentation Drift script) | The script first changes to the repository root, and a comment says the paths are from there. | Cursor Bugbot finding on PR #83 (low), reproduced: run from a subdirectory with relative paths, `git log` and `[ -e ]` read the paths from the current directory but `git show --name-status` prints them from the root, so the rename check never matched. | 2026-11-29 | Claude (claude-opus-5-5), daily review |

No other file differs from upstream revision `e997ac5`.
