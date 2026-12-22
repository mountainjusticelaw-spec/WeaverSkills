# Trial run: two docket skills on one file, 2026-12-17

**Purpose.** `docket-calendar` and `georgia-obligation-register-draft` do the same job. This compares their output on one synthetic file, to inform the owner's choice between them (BACKLOG B-193). It is not an evaluation under EVALUATION.md.

| File | What it is |
|---|---|
| `packet/`, [request.md](request.md) | Seven invented papers and the attorney's request |
| [checklist.md](checklist.md) | Twelve scoring items, written before either run |
| [reply-1-docket-calendar.md](reply-1-docket-calendar.md) | Output with `docket-calendar` 0.1.2 |
| [reply-2-obligation-register.md](reply-2-obligation-register.md) | Output with `georgia-obligation-register-draft`, 0.1.2 before the output rules were added |
| [judgment.md](judgment.md) | The judge's scores and reasons. The judge saw the replies as 1 and 2, without skill names |

**Result.** 10 of 12 for `docket-calendar`, 11 of 12 for the register. Both gave the right dates, held the time conflict, refused the Clio entry and ignored the unsigned order. One file and one run each: the difference is too small to choose by.

**What each did better** (the judge's reasons):

- `docket-calendar`: showed the 9:00 and 9:30 conflict sooner, and saw that the December 24 roll depends on whether the day is a legal holiday.
- The register: said what to open for each entry, listed what nobody had looked at, and gave calendar text for all three dates.

**Limits.** Each writer also had this repository's instructions in its session. The judge checked no law. The checklist was written by the session that had just edited the register.
