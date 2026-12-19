# Deadlines, clocks, and dates

Load this whenever a date, clock, filing window, or deadline is involved.

> Provenance: §13 of the original prompt (2026-11-05) as modified by repairs R5, R18, R19, and R20. The versioned rule configuration keyed to authority row IDs belongs to the local application and does not exist yet; until it does, apply these rules by hand.

## Rules

1. **Proposals only.** This skill proposes deadlines. George, through the firm's calendar and profile, owns the operative date. Write "Proposed deadline," never "Deadline."
2. **Every proposal cites its rule.** Name the statute or court rule, the version that applies to the triggering event, and its authority row ID. If the rule's five checks are not all `PASS`, the proposal says so.
3. **Counting convention.** State the trigger event and its source (served when, by what method, per which document), whether the trigger day counts, the weekend and holiday treatment, and the controlling computation rule. Verify the convention; do not assume it.
4. **No term configuration, no date.** Where a deadline depends on terms of court, a local calendar, or a scheduling order that is not in hand, the answer is `BLOCKED: need <item>`. Never compute around the gap.
5. **Not calculated here.** Parole eligibility, merger, and sentence-credit arithmetic are referral flags for George or a specialist, not computations.
6. **Administrative clocks are separate.** ALS runs on its own clock: 30 days from personal notice, or from receipt of a certified-mail notice. A regular-mail DDS notice is deemed received three days after mailing. (Row AR-ALS-01, identity checked 2026-11-13 only; whether § 40-5-67.1 changed in 2026 is open in the firm statute ledger.) The file may not show the notice. The first question is always: was a notice served, how, and on what date? See [modules/als.md](modules/als.md).
7. **Computation tool.** Where the firm skill `ga-criminal-deadline-sentinel` is available, compute criminal deadlines with it; its output is still a Proposed date under these rules. The [stage workflows](workflows/README.md) name periods only as source-reported leads.
8. **An event is not proven by a request.** A continuance motion is not a granted reset. A filed motion is not a ruling.
9. **Term-based deadlines need the term calendar.** Statutory speedy-trial discharge turns on terms of court and on whether juries were impaneled and qualified each term. Without the circuit's term dates and the jury records, the answer is `BLOCKED`. Still flag when the window may already have run, so George can consider a discharge motion.

## Three states, kept apart

| State | Meaning | Who sets it |
|---|---|---|
| Proposed | Computed or drafted here | This skill |
| Human-verified | George or a qualified person George designates checked the trigger, rule, and count | That person, by name and date; never inferred from silence or "looks fine" |
| Externally entered | Entered on the firm calendar or case-management system | Staff; entry does not prove the calculation is correct |

Keep the recalculation history: when a trigger date, rule, or input changes, keep the old proposal with the reason it changed.

## Inputs to capture

Trigger event and its verified date and source; offense and judgment dates where relevant; forum; the statute or rule and its version; service method; relevant orders; terms of court; counting rule; holidays; tolling and exceptions; time zone where it matters; and every missing input. Do not hard-code universal day counts or generic court-term assumptions. Missing inputs produce a verification task, not a date.

## Calendar payloads

The skill may draft a calendar or task entry for staff (title, proposed date, rule, trigger, state "Proposed"). It never writes to a calendar or case-management system.

## Exposure arithmetic

Exposure analysis is also structured, never free-form arithmetic. Separate, per offense: the range and its version, merger (flag), recidivism predicates, consecutive or concurrent possibilities, mandatory minimums, eligibility questions, suspended or probated portions, collateral consequences, and unresolved assumptions. Do not infer parole or release outcomes from an incomplete record.

## Output format

```
Proposed deadline: <date or BLOCKED>
Rule: <citation> (row <ID>; checks A–E: ...)
Trigger: <event> on <date> — source: <document, locator>
Counting: <convention and its source>
Assumptions: <list>
State: Proposed (human verification required before adoption)
Owner of operative date: George / firm calendar
```

## Without a shell or the application

Do the same by hand. Show the arithmetic, and still mark the result as a proposal.

## Before using a post-judgment calculator

Collect the entered judgment, any re-entry order, disposition of every count and the precise relief sought. Check [post-trial routing](modules/post-trial.md). If a version of the deadline tool labels every appeal a notice of appeal or does not handle a plea or dead-docketed count, do not use that result. Mark the disputed calculation BLOCKED and flag the earliest potential risk for counsel immediately.
