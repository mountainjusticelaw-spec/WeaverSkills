# Georgia counting — delegate, do not reinvent

**Standing warning:** check the current primary text of every cited rule before reliance. Prior skill runs, secondary websites, and quick-cite tables go stale.

## Where arithmetic lives

This package does **not** ship a day-count script. Use:

| Matter type | Skill | Script |
|---|---|---|
| Georgia civil / CPA | `ga-deadlines` | `skills/legal/ga-deadlines/scripts/case-calendar.py` |
| Georgia criminal / DDS | `ga-criminal-deadline-sentinel` | `skills/legal/ga-criminal-deadline-sentinel/scripts/ga_deadlines.py` |

Carry each delegated skill’s computation trace (rule, trigger, count, raw date, rolled date, roll reason) into the OBL row. Treat Clio Court Rules or staff worksheets as independent calculations placed beside that trace.

## Primary anchors (inspect current official text)

- O.C.G.A. § 1-3-1(d)(3) — computation of time
- O.C.G.A. § 9-11-6(a) — Civil Practice Act incorporates § 1-3-1(d)(3)
- O.C.G.A. § 9-11-6(e) — three days after service by mail or e-mail of a notice or paper other than process
- O.C.G.A. § 1-4-1 — legal holidays referenced by the last-day rule
- Order in the case, then local / standing order, then uniform rules, then statute

Secondary publishers (Justia, FindLaw, etc.) are leads, not substitutes for the official Code text the firm relies on.

## Attorney determinations the skill must not fake

- Whether service through an e-filing provider is "e-mail" for § 9-11-6(e). Until decided, emit both computations and flag.
- Court-specific closures not on the supplied holiday list.
- Whether a Clio Court Rules engine result controls; treat engine output as an independent calculation.
- Criminal specialty clocks and pending legislation: cite, watch, and mark UNVERIFIED-LAW until primary confirmation.

## Authority order when sources disagree

Signed order or official court notice > calendar listing > correspondence > filename / email subject / client recollection. Newer signed orders control only after verified supersession.
