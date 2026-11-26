# Docket calendar draft — 2026-11-26

Public-source notes for `skills/operations/docket-calendar` 0.1.0. No client names, staff names, or matter files. The November 1, 2026, docket proposal and the unsigned November 5, 2026, approval checklist were read as design context and were not copied into the repository. Nothing in those packets was marked accepted.

## What was retrieved

| Source | Read on 2026-11-26 | Used for |
|---|---|---|
| O.C.G.A. § 1-3-1(d)(3), Justia 2025 publication | First day excluded, last day counted; Saturday or Sunday runs through the following Monday; a § 1-4-1 holiday runs through the next business day; periods under seven days skip intermediate weekends and holidays | `scripts/propose.py` |
| O.C.G.A. § 9-11-6(a) and (e), Justia and Georgia Commons through the 2025 regular session | Civil Practice Act periods use § 1-3-1(d)(3); mail or e-mail service of a paper, other than process, adds three days | Service clocks |
| O.C.G.A. § 1-4-1, General Assembly 2025 supplement PDF | Federal holidays designated as of January 1, 2022, plus Governor proclamations. The section does not name December 24 | No built-in holiday list |
| Uniform Superior Court Rule 6.2, Council of Superior Court Judges PDF dated in the URL 2025-01-01 | 30 days after service unless the judge or the law provides otherwise. Amendment line: May 5, 2011, and May 23, 2013 | A default the draft may count, still unverified for a matter |
| O.C.G.A. § 17-7-110, Georgia Commons through the 2025 regular session | Ten days after arraignment unless the court extends the time | Criminal motions default |
| General Assembly page for HB 1255 | Last recorded action: House Committee Favorably Reported By Substitute on March 6, 2026. No enrolled act found | Not applied |
| `Tucker v. Brockington`, A26A1584 (Ga. Ct. App. Oct. 16, 2026) | § 9-11-6(e) did not extend a renewal period that runs from entry of a dismissal | Three days are not added to an entry-triggered period |

Justia's editor's note under § 1-4-1 still describes the federal holiday list as of January 1, 1984, and it omits Juneteenth. The skill does not use that note. Whether Georgia courts use the federal observance shift in 5 U.S.C. § 6103(b) was not decided. The counter rolls a holiday only when the caller supplies the date.

## What the package does

The script checks a draft and counts days. It cannot mark a row verified, entered, or sent. It adds three days only when the caller identifies O.C.G.A. § 9-11-6 and the period runs from service of a paper. A computed date has to match the counter's raw and rolled dates. Package unit tests use synthetic dates, including the August 14, 2009, five-day interval discussed in `Cleveland v. Katz`, 311 Ga. App. 880 (2011). Those tests are builder checks. They are not an evaluation under `foundation/EVALUATION.md`.

## Left open

The seven decisions in `skills/operations/docket-calendar/references/open-decisions.md`, including which calendar is the system of record and whether e-filing-provider service is e-mail under § 9-11-6(e).
