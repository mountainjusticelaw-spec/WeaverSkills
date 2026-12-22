# Module: Intake and custody

## Loading trigger
New matter or new client; an arrest just happened; first appearance or preliminary hearing upcoming; "what do we have"; any request where scope, conflicts, custody status, competency, or criminal responsibility has not been established.

## Purpose
Establish what the matter is, what is urgent, and what is unknown before any strategy work. Route bond to [bond-bail](bond-bail.md) and any license consequence to [als](als.md) immediately; both run on their own clocks.

## Required inputs
- Charges as written (warrant, citation, accusation, or indictment) and the charging court.
- Custody status: in custody (where, since when), released (on what conditions), or not arrested.
- Arrest date, any first-appearance date, next court date, and any notices served (including a DDS/ALS notice).
- Representation scope George has accepted (which charges, which court, which stage).
- Conflict check status (run by the firm; this skill only flags what needs checking).
- Documents in hand, listed by type. "None yet" is a valid answer.

## Questions that change the analysis
- Is the client in custody? If so, bond is the first task.
- Was a DUI arrest involved? If so, ask now whether an ALS notice was served and on what date.
- Is the client a U.S. citizen? If unknown or no, immigration consequences shape everything ([referral-boundaries](../referral-boundaries.md)).
- Was the client under 18 at the offense date? Is a death notice possible? Any federal involvement? (referral flags)
- Is there doubt about competency or criminal responsibility? (flag for George; do not diagnose)
- Has a preliminary hearing been held, waived, or mooted by indictment?
- Are there co-defendants, alleged victims, or witnesses the firm may have represented? (conflict flag)

## Authority verification needs
Statutes and rules for first appearance, preliminary hearing, and the right to counsel at each stage; verify current versions. Rows: AR-BOND-01 to 03, AR-ALS-01 ([authority-rows](../authority-rows.md)).

## Analytical steps
1. Fill the intake sheet from what is in hand; mark each field known, unknown, or disputed with its source.
2. Identify clocks already running (bond, ALS, speedy-trial demand windows, preliminary hearing), each as a proposal per [deadlines](../deadlines.md).
3. Run referral and conflict flags.
4. List the documents to request first, in order of consequence.
5. Load the charge-specific modules.

For focused work use [issue spotting engine](../practice/01-issue-spotting-engine.md), [agent coordination](../practice/15-agent-coordination.md). See the [form index](../practice-index.md) for matching outlines.

Additional record checks from the original Elite review

- Confirm engagement boundaries and conflict escalation path (attorney owns).
- Separate staff tasks from legal strategy.
- Map custody → first appearance → bond factors with sourced facts only.
- Flag competency / criminal responsibility for attorney evaluation; do not diagnose.
- List missing record items; never invent appointments or access rights.

## Output contract
Intake sheet (answer first: "Most urgent: ..."), clocks table with `BLOCKED` where inputs are missing, flags, first document requests, and next actions marked "George decides" or "staff."

## Red flags
- Client in custody with no bond hearing date.
- DUI arrest with no answer about the ALS notice.
- Unknown citizenship before any plea discussion.
- A family member or co-defendant is the one calling.
- Client statements to police or on jail phones (advise George about jail-call recording).

## Escalation conditions
Possible conflict; client under 18 at offense; capital exposure; federal involvement; competency doubt; any clock that may expire within 10 days. All go to George the same day.

## Synthetic scenario
SYNTHETIC-INTAKE-01: Client arrested Saturday in Pickens County for DUI and possession of a controlled substance. Released Sunday on a $2,500 bond with a no-alcohol condition. Spouse calls Tuesday; client has a yellow paper from the officer. Expected handling: the urgent item is the ALS question (is the yellow paper a notice, and what date was it served); possible bond-condition review; list the documents needed (citation, bond order, the paper itself); ask about citizenship; flag that the caller is not the client.
