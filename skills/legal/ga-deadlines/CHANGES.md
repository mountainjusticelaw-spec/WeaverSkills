# Adaptation record — ga-deadlines

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `scripts/case-calendar.py` | Added `YEAR_RULES`, `add_years()`, and `compute_rule()`; year-based rules (limitations, dormancy, revival, set-aside) are computed to the anniversary date and rolled forward off non-court days; a February 29 start counts to March 1 with a printed warning; `--rules` lists those rules in years; day-count rules unchanged. | Upstream day counts (e.g., 2,191 for six years) returned dates one day early around leap years; reproduced and covered by scripts/test_ga_court_docs.py. | 2026-11-17 | Claude (claude-opus-5-5) |
| 2a | `scripts/case-calendar.py` | `is_court_day()` also treats Friday, December 31 as a holiday when New Year's Day falls on Saturday (e.g., December 31, 2027). | Upstream filed that observed date under the following year, so `is_court_day()` missed it and deadlines landing there were not rolled forward. Found by Cursor Bugbot on PR #21; covered by `test_saturday_new_year_observed_prior_friday`. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (SOL map; example) | Replaced the "approximate (~365.25/yr)" statement with the calendar-year method; corrected the example's weekday (March 15, 2019 was a Friday) and span text. | Keeps the instructions consistent with the repaired script. | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `scripts/case-calendar.py` | Added `MONTH_RULES` and `add_months()`; `discovery-period` is now six calendar months from the start date (last day of a shorter month), rolled forward off non-court days, instead of 180 days. | 180 days fell short of six months (e.g., from March 1 it landed August 28, not September 1), so a timely discovery act could look late; found by Cursor Bugbot on PR #21; covered by scripts/test_ga_court_docs.py. | 2026-11-19 | Claude (claude-opus-5-5) |
| 5 | `scripts/case-calendar.py`, `SKILL.md` | The February 29 note now prints only when the end year has no February 29; SKILL.md says a leap-day start ends on February 29 in a leap end year and on March 1 otherwise. | The code already kept February 29 in a leap end year (correct), but the note and SKILL.md said every leap-day start was moved to March 1; found by Cursor Bugbot on PR #21; covered by scripts/test_ga_court_docs.py. | 2026-11-25 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-deadlines`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
