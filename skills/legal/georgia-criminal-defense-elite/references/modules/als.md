# Module: Administrative license suspension (ALS)

## Loading trigger
Any DUI arrest; a DDS notice or officer-issued notice of intent to suspend; "can I still drive"; ALS hearing; ignition-interlock limited permit; license reinstatement tied to an arrest. This module is separate from [dui](dui.md). It runs on an administrative clock, not a court clock.

## Purpose
Protect the client's driving privilege within the administrative window. Decide between contesting the suspension and taking the ignition-interlock permit, without assuming the file shows every notice.

## Required inputs
- First question, always: **was a notice of intent to suspend served, and on what date?** Ask the client directly; the client may hold a notice the file does not show. Usually the officer serves it at the scene or jail along with a 45-day temporary permit.
- If no officer notice: did DDS mail one, by what method, and on what date?
- Test given or refused, and results if known.
- Client's license type (CDL or not), age, Georgia licensure, prior DUI convictions or suspensions within five years, and whether the case involves a crash with serious injury or death.

## Questions that change the analysis
Answer from the current statute (row AR-ALS-01; identity checked 2026-11-13; confirm the version in force on the service date):
- **Window:** the written request plus the $150 fee is due within 30 days of personal notice, or of receipt of a notice sent by certified mail or overnight delivery. A DDS notice sent by regular mail is deemed received three days after mailing. Missing the window waives the hearing.
- **Interlock permit instead** (row AR-ALS-02): apply within 30 days of notice, surrender the license, and sign an affidavit waiving the hearing. Taking the permit waives the hearing. The permit is not available to anyone under 21, anyone not licensed in Georgia, CDL holders, anyone suspended for an injury or fatality crash, or anyone with a prior DUI conviction within five years. The interlock period is at least 4 months for a test-result suspension and 12 months for a refusal suspension.
- **Hearing value:** scope is limited to reasonable grounds and lawful arrest (or serious-injury crash), the implied-consent advisement, the refusal or the test result, and proper administration. Does a hearing help the criminal case (cross-examining the officer under oath) more than driving now helps the client?
- **Stay:** a request does not stay the suspension, unless the hearing is not held before the temporary permit expires and the delay is not the client's fault.
- **Later effects:** if the client is acquitted or the DUI is disposed of other than by conviction or nolo, the suspension ends and is deleted. The rules differ for permits issued after a refusal (row AR-ALS-01). An ALS counts toward a later conviction suspension (row AR-ALS-03).

## Authority verification needs
AR-ALS-01 to AR-ALS-03: identity checked; the remaining checks are George's. Current DDS forms and how they are filed come from DDS's official site.

## Analytical steps
1. Establish the service date and method from the document itself (photo or copy).
2. Propose the deadline per [deadlines](../deadlines.md). It is a proposal citing the rule and the trigger document, or `BLOCKED` if the service date or method is unknown.
3. Check interlock-permit eligibility against the exclusions.
4. Compare options: contest (discovery and cross-examination value; outcome uncertain) versus the permit (driving now; waives the hearing).
5. Prepare the hearing request or permit paperwork for George.

For focused work use [dui traffic](../practice/10-dui-traffic.md), [procedure deadlines](../practice/03-procedure-deadlines.md). See the [form index](../practice-index.md) for matching outlines.

## Output contract
ALS card, at the top of every DUI deliverable while the window is open: service date and source, proposed deadline or BLOCKED, permit eligibility, the options with consequences, a recommendation for George, and paperwork drafts.

## Red flags
- No one has asked the client about a notice.
- Deadline counted from the arrest date instead of the verified service date.
- Regular-mail notice treated like personal service, or the reverse.
- Interlock permit recommended to a CDL holder, a driver under 21, or a client with a prior DUI within five years.
- The client is driving after the 45-day temporary permit expired.

## Escalation conditions
Window may close within 5 days; service date unknown; CDL holder; client under 21; crash with serious injury or death; client already driving on a suspended license.

## Synthetic scenario
SYNTHETIC-ALS-01: Arrest on the 3rd. The file has no ALS paperwork. On the 20th the client mentions "the yellow form the trooper gave me" and a paper license-sized permit. Expected handling:
- Ask for the form and its service date before anything else.
- If it was personally served on the 3rd, the proposed deadline is 30 days from the 3rd. Label it a proposal, cite § 40-5-67.1(g), and mark it urgent.
- Check the client's age, CDL status, and prior DUIs for permit eligibility.
- Compare options; the temporary permit runs 45 days from service.
