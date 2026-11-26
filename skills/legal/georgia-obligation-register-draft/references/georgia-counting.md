# Georgia counting — delegate, do not reinvent

**Standing warning:** check the current primary text of every cited rule before reliance. Prior skill runs, secondary websites, and quick-cite tables go stale.

## Where arithmetic lives

This package does **not** ship a day-count script. Use:

| Matter type | Skill | Script |
|---|---|---|
| Georgia civil / CPA | `ga-deadlines` | `skills/legal/ga-deadlines/scripts/case-calendar.py` |
| Georgia criminal / DDS | `ga-criminal-deadline-sentinel` | `skills/legal/ga-criminal-deadline-sentinel/scripts/ga_deadlines.py` |

Carry each delegated skill’s **actual** output into the OBL row. Do not invent fields the tool does not emit.

### Civil calculator limits (`ga-deadlines`)

`case-calendar.py` accepts `--from`, `--days`, `--mode`, `--rule`, `--rules`, and `--mail-service` only. It:

- Uses a **built-in predictable** Georgia holiday set; it has **no holiday-table input**.
- Omits floating / proclamation-driven state holidays and local court closures (see that skill’s own holiday notes).
- Emits Deadline, From, count, authority, and relative status — **not** a separate raw pre-roll date or roll-reason field.

Therefore:

1. If a firm holiday table, floating holiday, or local closure could affect the last day, **do not claim** the table was applied through `ga-deadlines`. Mark holiday assumptions `UNKNOWN`, place a protective date or escalate, and state that civil computation is incomplete for holiday risk.
2. For `computation_trace`, paste the civil tool’s output verbatim. Set raw/rolled/roll-reason subfields to `UNKNOWN — not exposed by ga-deadlines` when those details are needed for audit, and put “confirm weekend/holiday roll” in the verification request. Do **not** reimplement civil arithmetic to fill those gaps.
3. The criminal sentinel’s richer PROPOSED table (raw date, rolled date, roll reason) may be carried in full when that skill applies.

Treat Clio Court Rules or staff worksheets as independent calculations placed beside the delegated trace.

## Primary anchors (inspect current official text)

- O.C.G.A. § 1-3-1(d)(3) — computation of time
- O.C.G.A. § 9-11-6(a) — Civil Practice Act incorporates § 1-3-1(d)(3)
- O.C.G.A. § 9-11-6(e) — three days after service by mail or e-mail of a notice or paper other than process
- O.C.G.A. § 1-4-1 — legal holidays referenced by the last-day rule

Secondary publishers (Justia, FindLaw, etc.) are leads, not substitutes for the official Code text the firm relies on.

## Which rule controls when authorities conflict

This is **not** the same as “which document proves what the court set.”

When a **statute**, **uniform rule**, and **local / standing practice** conflict on how to compute or whether a period may be shortened:

1. **Statute / substantive law controls** unless the statute itself authorizes the order or extension.
2. Uniform Superior Court Rules yield to substantive law and prevail over conflicting local practices (USCR 1; see also USCR 1.2 on deviations affecting substantial or material rights). Confirm the current official USCR text before reliance.
3. A **case-specific signed order** that lawfully sets a hearing date or response date remains the operative court-stated date for that OBL; do not “recompute away” a lawful court-stated date. If the order appears to conflict with a non-extendable statutory window, flag the conflict for attorney determination — do not silently prefer the local practice.

## Evidence order when sources disagree on facts

Signed order or official court notice > calendar listing > correspondence > filename / email subject / client recollection. Newer signed orders control only after verified supersession.

## Attorney determinations the skill must not fake

- Whether service through an e-filing provider is "e-mail" for § 9-11-6(e). Until decided, emit both computations and flag.
- Court-specific closures and floating holidays not handled by `ga-deadlines`’ built-in set.
- Whether a Clio Court Rules engine result controls; treat engine output as an independent calculation.
- Criminal specialty clocks and pending legislation: cite, watch, and mark UNVERIFIED-LAW until primary confirmation.
