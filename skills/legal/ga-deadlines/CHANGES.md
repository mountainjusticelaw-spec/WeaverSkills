# Adaptation record — ga-deadlines

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `scripts/case-calendar.py` | Added `YEAR_RULES`, `add_years()`, and `compute_rule()`; year-based rules (limitations, dormancy, revival, set-aside) are computed to the anniversary date and rolled forward off non-court days; a February 29 start counts to March 1 with a printed warning; `--rules` lists those rules in years; day-count rules unchanged. | Upstream day counts (e.g., 2,191 for six years) returned dates one day early around leap years; reproduced and covered by scripts/test_ga_court_docs.py. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (SOL map; example) | Replaced the "approximate (~365.25/yr)" statement with the calendar-year method; corrected the example's weekday (March 15, 2019 was a Friday) and span text. | Keeps the instructions consistent with the repaired script. | 2026-11-17 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-deadlines`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
