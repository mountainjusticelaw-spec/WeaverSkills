---
name: ga-deadlines
description: >
  Use when the user asks about timing or deadlines in a Georgia civil
  case. Triggers include "when is my answer due in Georgia", "how many
  days to respond in Georgia", "30 days to respond", "compute a
  deadline", "Georgia statute of limitations credit card", "what's the
  SOL on a contract in Georgia", "Georgia court holidays", "court-day
  vs calendar-day in Georgia", "discovery response deadline Georgia",
  "motion response deadline", "default deadline Georgia", "notice of
  appeal 30 days Georgia", "dispossessory answer deadline", "is my
  debt too old to sue on in Georgia". Computes calendar-day and
  court-day deadlines under O.C.G.A. § 1-3-1(d)(3) (incorporated into
  the Civil Practice Act by O.C.G.A. § 9-11-6(a)), excludes Georgia
  legal holidays under O.C.G.A. § 1-4-1, applies the Saturday / Sunday
  / holiday roll-forward and the sub-7-day exclusion of intermediate
  weekends and holidays, and maps named civil rules and statutes of
  limitation to days plus authority via the bundled calendar script.
metadata:
  version: "0.3.6"
---

# Georgia Case Deadlines

> **NOT LEGAL ADVICE.** This skill computes deadlines. Always
> independently verify in the cited rule or statute and confirm the
> court's actual holiday closures and the assigned judge's standing
> orders before treating any computed date as final.

Use this skill to compute deadlines under Georgia's time-computation
rule (O.C.G.A. § 1-3-1(d)(3), incorporated into the Civil Practice Act
by O.C.G.A. § 9-11-6(a)), the Georgia legal-holiday list (O.C.G.A.
§ 1-4-1), and the named civil-procedure and statute-of-limitation rules
encoded in `scripts/case-calendar.py`.

## Time computation — O.C.G.A. § 1-3-1(d)(3) / § 9-11-6(a)

Georgia counts time intervals stated in its statutes and rules as
follows:

1. **Exclude** the first day — the day of the triggering event (e.g.,
   the day of service).
2. **Count** every intermediate calendar day for periods of **7 days
   or more**, then adjust only the last day.
3. **Count** the **last** day, **unless** it falls on a **Saturday,
   Sunday, or O.C.G.A. § 1-4-1 legal holiday** — in which case the
   period runs through the **next business day**.
4. For a prescribed period of **fewer than 7 days**, **exclude**
   intermediate Saturdays, Sundays, and legal holidays from the count
   (effectively count only business days).

For a forward period, the roll at the end can only extend a deadline;
it never shortens one. A "minus" period (e.g., a notice that must be
served a minimum number of days *before* an event) counts backward, and
when the day reached is a Saturday, Sunday or holiday the script moves
it **earlier**, to the preceding business day, the safe direction for
an "at least N days before" requirement.

### The +3-days-for-mail/e-mail rule — O.C.G.A. § 9-11-6(e)

When a party must act within a prescribed period **after service of a
paper** and that paper was served **by mail or by e-mail**, **three
days are added to the prescribed period** (the three days extend the
period before the end-of-period weekend/holiday roll-forward). Two
limits to flag:

- It applies only to **post-complaint papers** — **not to service of
  the original summons and complaint** (so the 30-day answer period is
  not extended by mailing the complaint).
- It is irrelevant to **statutes of limitation**.

**Service through an e-filing portal: do not rely on the three days.**
Whether a portal-generated e-mail is service "by e-mail" is unsettled.
In *Speckhals v. Golf & Tennis Pro Shop, Inc.*, 320 Ga. 523 (2024), the
trial court struck a response filed 33 days after portal service, and
the Supreme Court denied certiorari; a
concurrence said the three days should apply, but no binding decision
was found ([CourtListener](https://www.courtlistener.com/opinion/10680201/trent-speckhals-v-golf-tennis-pro-shop-inc/);
index excerpts read 2026-12-15, opinion not opened in full). Calendar the
date **without** `--mail-service`, and note the longer date only as an
argument for a response that is already late.

`scripts/case-calendar.py --mail-service` applies the +3 days to a
forward response period (e.g., a discovery response served by mail:
`--rule rfp-response --mail-service`). With `--rule`, it is applied only
to periods that run from service of a paper (`interrogatory-response`,
`rfp-response`, `rfa-response`, `motion-response`,
`amended-pleading-response`); for any other rule the output says it was
not applied (WeaverSkills 0.3.0). With `--days` it is applied as asked,
so pass it only when the period runs from service of a paper. For a
period under 7 days, adding three days can turn a business-day count
into a shorter calendar-day count; the script then returns the later
of the extended and unextended dates, because mail service never
shortens a period. How § 1-3-1(d)(3) treats such a period is not
settled here; verify before relying on the extra days.

## Georgia legal holidays — O.C.G.A. § 1-4-1

O.C.G.A. § 1-4-1(a) recognizes the federal public holidays as
designated on **January 1, 2022**, plus the days the Governor
proclaims. The Governor must include "at least one of the following
dates: January 19, April 26, or June 3, or a suitable date in lieu
thereof" (§ 1-4-1(a)(2)), and closes state offices "a minimum of 13 days
throughout the year and not more than 13 days" (§ 1-4-1(b)). The yearly
schedule is published at georgia.gov.

> **WeaverSkills note (0.3.4, 2026-12-22).** The three dates are not
> fixed holidays, because the statute allows a substitute date: the 2026
> schedule put the spring "State Holiday" on Good Friday, April 3
> (georgia.gov "Georgia State Holidays 2026", read 2026-12-04). Do not
> assume the spring holiday falls in late April; read the year's
> schedule. Versions 0.3.0 to 0.3.3 said the statute names no such dates
> and closes offices "up to 13" days. That was wrong; the text above was
> read in the General Assembly's 2025 supplement.

### Predictable-rule holidays (auto-computed by the script)

| Holiday | Date |
|---|---|
| New Year's Day | January 1 |
| Martin Luther King, Jr. Day | 3rd Monday in January |
| Memorial Day | Last Monday in May |
| Juneteenth | June 19 (observed in Georgia) |
| Independence Day | July 4 |
| Labor Day | 1st Monday in September |
| Columbus Day | 2nd Monday in October (observed; not renamed) |
| Veterans Day | November 11 |
| Thanksgiving Day | 4th Thursday in November |
| Day after Thanksgiving | Friday after Thanksgiving (a holiday only because it is proclaimed each year, published "State Holiday") |
| Christmas Day | December 25 |

Fixed-date holidays follow federal observance: a Saturday holiday
shifts to the preceding Friday; a Sunday holiday shifts to the
following Monday.

### Floating "State Holiday" days (NOT auto-computed — supply them)

These are proclamation-driven and move from year to year, so the script
does **not** include them:

- **Washington's Birthday** — a February federal holiday whose Georgia
  observance the schedule moves to late December (2026: Thursday,
  December 24; 2027: Thursday, December 23).
- **The spring "State Holiday"** — no fixed date (2026: Good Friday,
  April 3; 2027: Good Friday, March 26).

The 2026 and 2027 dates are from the Governor's published schedules
(team.georgia.gov "State of Georgia Holiday Schedule", read 2026-12-30;
the 2027 memo is dated September 4, 2026). The script keeps them in
`PUBLISHED_FLOATING` but does **not** apply them. When one of them would
change a result, the output prints a `WARNING` naming the day, the
date you get with it, and the earlier of the two as the `SAFE DATE`;
pass `--holiday` for each day to apply it. For a forward count the
correct date is the later one; for a backward count ("at least 30 days
before") it is the earlier one. A deadline in a year with no schedule on
file says so.

**Friday, December 31, 2027.** The script treats it as closed (the
federal observance of New Year's Day 2028), but the Governor's 2027
schedule does not list it. When that changes a result, the output keeps
the later date and prints a `WARNING` with the earlier one as the
`SAFE DATE`. Use the earlier date unless the closure is confirmed; the 2028 schedule
(expected about September 2027) should settle it (BACKLOG B-228).

Pass each of these days for the year, and any local court closure
(weather, standing order), with `--holiday YYYY-MM-DD` (repeatable):

```
$ python3 scripts/case-calendar.py --from 2026-03-04 --rule answer-due --holiday 2026-04-03 --holiday 2026-12-24
```

Every result prints which closed days were applied and reminds you that
any floating day you did not pass was not applied. The script cannot
reopen a built-in day (for example the day after Thanksgiving) if a
year's schedule omits it; check the schedule.

The status line ("N day(s) away", "OVERDUE if not done") counts from the
computer's date unless you pass `--as-of YYYY-MM-DD`. Use `--as-of` when
the question is asked as of another day (a file reviewed later, a
hypothetical, a run on a server with a different clock). The line always
says which date it counted from; `--as-of` never changes the deadline.

> ⚠ **Check every computed date against the year's schedule.** Before
> relying on a date, read that year's state-holiday schedule at
> **georgia.gov** and the court's own closure notices. A floating day
> can fall in any month the Governor chooses, so a date the script
> calls a court day may be a closed day.

## Named civil rules — quick reference

Run `python3 scripts/case-calendar.py --rules` for the canonical list.
Most commonly invoked (the script holds the exact day counts):

| Rule key | What it computes | Authority |
|---|---|---|
| `answer-due` | Answer after service of summons & complaint | O.C.G.A. § 9-11-12(a) |
| `answer-after-motion-ruling` | Answer 15 days after notice that a § 9-11-12 motion was denied or postponed to trial, or after a more definite statement is served | O.C.G.A. § 9-11-12(a)(2) |
| `open-default-as-of-right` | Open the default as of right (pay costs) | O.C.G.A. § 9-11-55(a) |
| `amended-pleading-response` | Plead to an amended pleading when the court orders it | O.C.G.A. § 9-11-15(a) |
| `interrogatory-response` | Interrogatory answers due | O.C.G.A. § 9-11-33(a) |
| `interrogatory-response-with-summons` | Defendant: 45 days from service of summons and complaint | O.C.G.A. § 9-11-33(a) |
| `rfp-response` | Response to Request for Production | O.C.G.A. § 9-11-34(b) |
| `rfp-response-with-summons` | Defendant: 45 days from service of summons and complaint | O.C.G.A. § 9-11-34(b) |
| `rfa-response` | Response to Request for Admission (else **deemed admitted**) | O.C.G.A. § 9-11-36(a) |
| `rfa-response-with-summons` | Defendant: not before 45 days from service of summons and complaint (else **deemed admitted**) | O.C.G.A. § 9-11-36(a) |
| `sj-motion-before-hearing` | SJ motion must be served *before* hearing | O.C.G.A. § 9-11-56(c) |
| `motion-response` | Response to a motion (typical) | USCR 6.2 |
| `dispossessory-answer` | Answer a dispossessory (eviction) summons | O.C.G.A. § 44-7-51(b) |
| `dispossessory-writ` | Writ of possession effective after judgment | O.C.G.A. § 44-7-55(a) |
| `dispossessory-appeal` | Petition for review or notice of appeal from a dispossessory judgment: **7 days**, copy to the trial court's clerk | O.C.G.A. § 44-7-56(b)(1) |
| `motion-new-trial` | Motion for new trial | O.C.G.A. § 5-5-40(a) |
| `motion-jnov` | Motion for JNOV | O.C.G.A. § 9-11-50(b) |
| `notice-of-appeal` | Notice of appeal, direct appeal (**not** dispossessory, discretionary or interlocutory) | O.C.G.A. § 5-6-38(a) |
| `set-aside-judgment` | Motion to set aside (certain grounds) | O.C.G.A. § 9-11-60(f) |
| `judgment-dormancy` | Earliest dormancy if nothing is entered on the execution docket (rerun from the latest entry; not for support judgments) | O.C.G.A. § 9-12-60 |
| `revive-dormant-judgment` | Revive a dormant judgment | O.C.G.A. § 9-12-61 |
| `fbpa-demand` | FBPA written demand *before* filing suit | O.C.G.A. § 10-1-399(b) |

Key qualitative points the day counts encode:

- **Answer**: due 30 days after service (O.C.G.A. § 9-11-12(a)(1)).
  Unless the court sets a different time, serving a motion under
  § 9-11-12 alters that time: if the court denies the motion or postpones
  it until trial, the answer is due "within 15 days after notice of the
  court's action"; if it grants a more definite statement, within 15
  days after that statement is served (§ 9-11-12(a)(2), added by SB 68,
  effective April 21, 2025; 2025 Code on Justia, read 2026-12-30). Run
  `answer-after-motion-ruling` from that date; it does not add the
  § 9-11-6(e) three days, which may apply when the notice or the more
  definite statement is served by mail (not settled here; the date
  without them is the safe one). A pre-answer motion to
  dismiss also stays discovery (§ 9-11-12(j); see `ga-discovery`). Read
  the motion against the statute before relying on the extension: a
  motion that is not under § 9-11-12 does not alter the time (Judgment).
- **Amended pleading**: a response is optional unless the court orders
  one; when ordered, it is due within 15 days after service of the
  amended pleading unless the order says otherwise (O.C.G.A.
  § 9-11-15(a)). Upstream described the federal rule ("within the
  original answer period, whichever is longer"); Georgia's text has no
  such comparison (WeaverSkills 0.3.0).
- **Default**: a case in default may be opened **as of right** (on
  payment of costs) within 15 days after default (O.C.G.A.
  § 9-11-55(a)); after that, only on the statutory showing.
- **Discovery responses**: 30 days after service of the requests, but
  a defendant may take until **45 days after service of the summons and
  complaint** on that defendant, whenever the requests were served
  (O.C.G.A. §§ 9-11-33(a)(2), 9-11-34(b)(2), 9-11-36(a)(2); for
  admissions, unless the court shortens the time). Compute both
  (`--from` the request's service date for the 30-day rule, the
  complaint's service date for the `-with-summons` rule) and use the
  later date: § 9-11-36(a)(2) says so in terms; for §§ 9-11-33 and
  9-11-34 that is the firm's reading of "except that a defendant may
  serve … within 45 days" (Judgment). **Unanswered requests for admission are deemed admitted**
  (O.C.G.A. § 9-11-36(a)).
- **Summary judgment**: the motion must be served **at least 30 days
  before the hearing** (O.C.G.A. § 9-11-56(c)).
- **Dispossessory**: the tenant must answer "within seven days from the
  date of the actual service unless the seventh day is a Saturday, a
  Sunday, or a legal holiday", in which case the next day that is none
  of those (O.C.G.A. § 44-7-51(b)). On a judgment for the landlord, the
  writ is "effective at the expiration of seven days after the date such
  judgment was entered, except as otherwise provided in Code Section
  44-7-56" (§ 44-7-55(a)). Both read in the 2025 Code on Justia,
  2026-12-30; neither section is amended by a 2026 Act (the firm's
  2026-acts check of 2026-12-28 lists only § 44-7-50, SB 406, for this
  article). `dispossessory-writ` rolls a holiday day 7 forward like a
  filing deadline, but § 44-7-55(a) has no roll-forward words: a tenant
  should treat the unrolled seventh day as the earliest effective date
  (Judgment; Open question for counsel, BACKLOG B-243).
- **Post-judgment**: motion for new trial and JNOV are each **30 days**
  (O.C.G.A. §§ 5-5-40, 9-11-50(b)). **There is no single appeal
  period; pick the route first:**
  - *Dispossessory judgment*: **7 days** from entry. A copy of the
    petition for review or notice of appeal "shall be filed with the
    clerk of the trial court within seven days" (§ 44-7-56(b)(1)). Run
    `dispossessory-appeal`; when day 7 is a closed day, use its
    `SEVEN-DAY SAFE DATE`. Rent-registry conditions: § 44-7-56(b)(3)–(5).
  - *Direct appeal*: notice of appeal in 30 days, or 30 days from the
    order disposing of a timely motion for new trial, in arrest of
    judgment, or for JNOV (§ 5-6-38(a)). Reconsideration does not
    extend it.
  - *Discretionary appeal*: application in 30 days (§ 5-6-35(d)).
  - *Interlocutory order*: certificate of immediate review entered
    within 10 days, application within 10 days after that (§ 5-6-34(b)).
  - *Lower court to superior or state court*: petition for review in 30
    days (§ 5-3-7(b)), or 7 in a dispossessory case.
  These are LEADs (§§ 44-7-56 and 5-3-7 read 2026-12-30 via connector,
  not direct). Citator not run — attorney must check subsequent treatment.
- **Dormancy / revival**: a judgment goes **dormant** when 7 years
  pass after it is rendered before execution issues and is entered on
  the general execution docket, or 7 years pass between later
  qualifying entries (an officer's entry on the execution, or an
  entered notice of a public effort to enforce it); each entry starts
  a new 7-year period (O.C.G.A. § 9-12-60(a), (b)). Run
  `judgment-dormancy` from the latest entry. Child- and spousal-support
  judgments do not go dormant this way (§ 9-12-60(d)). A dormant
  judgment may be revived within **3 years** of dormancy (O.C.G.A.
  § 9-12-61). Detail: `ga-post-judgment`.
- **FBPA**: a written **demand for relief** must be delivered **at
  least 30 days before** filing suit (O.C.G.A. § 10-1-399(b)); it is
  a prerequisite and does **not** toll the SOL.

## Statute of limitations — quick map

Year-based periods (limitations, dormancy, revival, set-aside) are counted in calendar
years to the anniversary date, then rolled forward off a weekend or § 1-4-1 holiday; a
February 29 start ends on February 29 when the end year has one; otherwise it is counted to March 1 and flagged for verification. Always check
tolling and revival. The default discovery period (USCR 5) is counted in calendar months the same way: to the same
day six months later, or the last day of a shorter month.

| Claim type | SOL | Authority | Rule key |
|---|---|---|---|
| Simple written contract | 6 years | O.C.G.A. § 9-3-24 | `sol-written-contract` |
| Credit-card debt (written cardmember agreement) | 6 years | O.C.G.A. § 9-3-24 | `sol-credit-card` |
| Open account / oral / implied | 4 years | O.C.G.A. § 9-3-25 | `sol-open-account` |
| Other contract (catch-all) | 4 years | O.C.G.A. § 9-3-26 | `sol-contract-catchall` |
| Personal injury | 2 years | O.C.G.A. § 9-3-33 | `sol-personal-injury` |
| Defamation / injury to reputation | 1 year | O.C.G.A. § 9-3-33 | `sol-defamation` |
| Trespass / damage to realty | 4 years | O.C.G.A. § 9-3-30 | `sol-realty` |
| Injury to / conversion / recovery of personalty | 4 years | O.C.G.A. §§ 9-3-31, 9-3-32 | `sol-personalty` |
| Fair Business Practices Act | 2 years | O.C.G.A. § 10-1-401 | `sol-fbpa` |
| FDCPA | 1 year | 15 U.S.C. § 1692k(d) | `sol-fdcpa` |
| FCRA | 2 years (from discovery; 5-yr repose) | 15 U.S.C. § 1681p | `sol-fcra-discovery` |
| TILA | 1 year | 15 U.S.C. § 1640(e) | `sol-tila` |

### Credit-card characterization — the live fight

A credit-card claim runs **6 years** as a *written contract* when the
plaintiff can produce the cardmember agreement and frame the card's
use as acceptance of those written terms (O.C.G.A. § 9-3-24). Where a
debt buyer **cannot** produce the written agreement and pleads the
claim as an **open account** or **account stated**, the **4-year** bar
of O.C.G.A. § 9-3-25 applies — often paired with a
proof / foundation defect. Identify which theory the complaint actually
pleads before computing the bar.

## Tolling and revival

- **Fraud**: O.C.G.A. § 9-3-96 tolls the period until the fraud is (or
  reasonably should have been) discovered.
- **New promise**: a new promise to pay a debt must be **in writing**
  to revive a barred claim (O.C.G.A. § 9-3-110).
- **Part payment**: a partial payment is treated as a new promise
  only when made on **written evidence** of the debt (O.C.G.A.
  § 9-3-112) — central in debt-buyer cases that rely on a recent
  payment to restart the clock.

## Examples

### "When is my answer due if I was served on Tuesday, April 15, 2025?"

```
$ python3 scripts/case-calendar.py --from 2025-04-15 --rule answer-due
Answer due — 30 days after service of summons and complaint
Deadline: ...
  From: Tuesday, April 15, 2025
  30 calendar days after
  Authority: O.C.G.A. § 9-11-12(a)
```

### "Is a credit-card debt that defaulted on March 15, 2019 time-barred?"

```
$ python3 scripts/case-calendar.py --from 2019-03-15 --rule sol-credit-card
SOL — credit-card debt on a written cardmember agreement ...
  From: Friday, March 15, 2019
  6 years after
  Authority: O.C.G.A. § 9-3-24
```

If the plaintiff cannot produce the written agreement, also compute
the 4-year open-account bar:

```
$ python3 scripts/case-calendar.py --from 2019-03-15 --rule sol-open-account
```

### "List every named rule the calculator knows."

```
$ python3 scripts/case-calendar.py --rules
```

You can also compute an arbitrary interval:

```
$ python3 scripts/case-calendar.py --from 2025-04-15 --days 30 --mode calendar
$ python3 scripts/case-calendar.py --from 2025-04-15 --days 5 --mode court
```

## How `ga-deadlines` composes with the script

The skill body above is the reference. The arithmetic lives in
`scripts/case-calendar.py`, which:

- Encodes the predictable O.C.G.A. § 1-4-1 holidays and computes
  `ga_holidays(year)` for any year
- Implements the § 1-3-1(d)(3) roll-forward and the sub-7-day
  exclusion of intermediate weekends and holidays
- Treats each `--holiday` date as a closed day (`EXTRA_HOLIDAYS`)
- Recomputes each result with the published floating days it was not
  given (`PUBLISHED_FLOATING`) and with December 31, 2027 open
  (`DISPUTED_BUILTIN`), and prints a `WARNING` when either changes the
  date; neither recomputation changes the printed deadline
- Provides `is_court_day(d)`, `add_calendar_days`, `add_court_days`
- Exposes a `RULES` dictionary mapping named keys to
  `(days, mode, description, authority)`

Use `--rules` for the canonical list and
`--from YYYY-MM-DD --rule <key>` for any specific computation.

## Composition

- For first-response timing (answer, default, defenses): `ga-first-30-days`
- For discovery-response and motion timing: `ga-discovery`
- For debt-claim SOL and credit-card characterization: `ga-consumer-debt`
- For dormancy, revival, and garnishment windows: `ga-post-judgment`
- For format of the resulting filing: `ga-statewide-format`
- For citation and date verification: `ga-fact-check`
