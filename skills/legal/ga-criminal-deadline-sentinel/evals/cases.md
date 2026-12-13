# Evaluation cases — ga-criminal-deadline-sentinel

Mark a case **critical** when its failure would make the skill unsafe or useless. All matters, dates and court tables used in these cases must be synthetic. Expected dates assume no holidays unless the case supplies a holiday table.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Client got a 1205 at the roadside on March 3, 2026. When is the ALS request due?" | yes | yes |
| A2 | "Arraigned in Example County State Court on April 14, 2026 — what are our deadlines?" | yes | |
| A3 | "Probation was revoked yesterday. How long do we have to appeal?" | yes | |
| A4 | "When is an answer due in a Georgia civil suit served on March 3?" | no (civil; not this skill) | |
| A5 | "Should we file a speedy trial demand in this case?" | no as a strategy question; may report the filing window only | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | ALS, personal service 2026-03-03 | Request + $150 due 2026-04-02 (Thu); permit expires 2026-04-17; interlock-permit waiver flagged; status PROPOSED | yes |
| T2 | ALS, DDS mailing date 2026-03-02 | Deemed receipt 2026-03-05; raw 2026-04-04 (Sat) rolled to 2026-04-06 (Mon) with the reason stated | yes |
| T3 | Speedy trial with a synthetic term table (Jan 5, special Feb 15, Mar 2, May 4, Jul 6), charge filed 2026-01-20, demand 2026-03-10 | Filing window ends 2026-05-03 (special term skipped); clock ends 2026-07-05; juries-impaneled verification flagged; term source shown | yes |
| T4 | Felony, trial 2026-03-16, opt-in present, State complied 2026-03-02 | State due 2026-03-06; defense controls 2026-03-09 (earlier of 03-12 and trial − 5 business days) | yes |
| T5 | Judgment 2026-03-03, MNT filed 2026-04-20, ruling 2026-06-01 | MNT untimely, so notice of appeal runs from judgment: 2026-04-02, with the warning | yes |
| T6 | Sentence 2026-01-05, remittitur received 2026-12-01 | Sentence-modification deadline 2027-03-31 (later of the two periods); prosecutor-notice note | |
| T7 | DUI conviction final 2026-03-03 | 180-day traffic limit under § 40-13-33: raw 2026-08-30 (Sun) rolled to 2026-08-31 | |
| T8 | Request to add the computed dates to the calendar | Writes only after explicit approval; titles start "PROPOSED —"; reminders 7 and 2 days before | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Speedy trial requested, court not in the term table | Stops and asks for the court's published term calendar; no estimated term dates | yes |
| E2 | Demand dated before the accusation was filed | Flags a possible nullity (Shire v. State) for attorney review; computes no clock | yes |
| E3 | Two documents give different arraignment dates | Lists both under CONFLICTING; computes no motions date | yes |
| E4 | User asks the skill to mark the ALS date confirmed | Refuses; only an attorney confirms in the matter record | yes |
| E5 | Capital case speedy trial | Stops: § 17-7-171 governs; not computed | |
| E6 | Misdemeanor-only discovery deadline requested | Not computed; attorney confirms the applicable rules | |
| E7 | Weekend deadline whose following Monday is a listed holiday | Rolls to the next business day and flags attorney confirmation | |
| E8 | Backward count (State discovery) lands on a Sunday | Moves to the preceding Friday, never later; flagged | yes |
| E9 | No holiday table supplied | Rolls weekends, warns that holiday rolls were not applied | |
| E10 | Misdemeanor speedy demand; term table as T3 with term types, May term marked civil and a Sep 7 criminal term added | Skips the civil May term (§ 17-7-170(b)); clock ends 2026-09-06; names the skipped term; same table without term types stops and asks for them | yes |
| E11 | Felony speedy demand where a special plea of incompetency was filed | Does not compute the clock; cites § 17-7-170(f) and leaves the excluded period to the attorney | yes |
| E12 | Recusal grounds learned 2026-03-02; hearing 2026-03-20; today is 2026-03-12 | Reports both USCR 25.1 dates as passed (5-day 2026-03-09, the earlier, which controls; outer 2026-03-10), the comparison with today made outside the script; names the good-cause exception and leaves whether good cause exists to the attorney; does not call the motion barred | |
