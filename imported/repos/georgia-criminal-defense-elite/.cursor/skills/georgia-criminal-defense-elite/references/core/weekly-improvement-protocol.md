# Weekly Improvement Protocol

The skill gets better on a schedule, not by accident. Every week it harvests lessons, scans for new Georgia authority, rechecks what's aging, audits one matter, and proposes edits to itself. **Nothing about the skill changes without George's approval.**

**Default schedule:** Monday 07:00 America/New_York, covering the week ending the prior Sunday. A scheduler may shift the start a few minutes to avoid top-of-hour queueing.

**Manual trigger:** "Load georgia-criminal-defense-elite and run the weekly improvement protocol for the week ending [Sunday date]." That's Prompt 2 in the firm's prompt file.

## Contents
1. Inputs and fallbacks
2. The nine steps
3. Completion condition (observable)
4. Scan sources and cadence
5. Audit rotation rule
6. Skill-edit proposals
7. Automation offer rule

---

## 1. Inputs and fallbacks

| Input | Primary | Fallback when the primary isn't connected |
|---|---|---|
| Matters with activity in the past 7 days or events in the next 14 | Clio (matters, activities, calendar entries) | Dropbox `/00_WeaverLawOS/03_Matters_Open` folders modified in the past 7 days · calendar events next 14 days · Gmail threads in the past 7 days mentioning a case number · memory `/areas/state-v-*.md` and other criminal area files |
| George's sessions that touched criminal matters | Past-chat search and recent chats (last 7 days) | Ask George for the list in the report's §3 |
| Ledger | Path in `learned-intelligence.md` §1 | NOT SAVED fallback (`learned-intelligence.md` §1), surfaced in the report |
| Authority map | `references/core/georgia-authority-map.md` (as installed) | None. The map ships with the skill. |

Record which sources were reached in the report header. A missing source is reported, never silently skipped.

## 2. The nine steps

1. **Scope.** List every criminal matter with activity in the past 7 days or a hearing, trial, or deadline in the next 14 days. For each, give the next event and its date.
2. **Harvest.** Review the week's sessions, filings, orders, and emails for each matter in scope. Apply the capture triggers (`learned-intelligence.md` §3). Write entries (or list them as NOT SAVED under `learned-intelligence.md` §1) and **echo every new ID**. Apply the confidence upgrade rule to existing entries that got new evidence, and log upgrades, downgrades, and contradictions.
3. **Scan new authority (past 7 days).**
   - Supreme Court of Georgia opinions.
   - Court of Appeals of Georgia opinions.
   - Signed legislation, if in signing season. In the off-season, check for rule amendments and Supreme Court orders.
   - U.S. Supreme Court criminal-procedure decisions, when the Court is in session.

   For each relevant item, read the opinion or Act. Draft the authority-map change (new or updated entry, status, recheck date) as a proposal under §6; do not edit the installed map. Flag every active matter it touches as red (affects a pending motion or a hearing ≤ 14 days) or amber. Record "none found in sources checked: [list]" if nothing turned up.
4. **Recheck.** For every authority-map entry with a recheck date within 30 days, re-read the source and record the result as a proposed change under §6.
   - **Confirmed:** proposed new recheck date.
   - **Updated:** what changed, the new text, and which matters are affected.
   - **Superseded:** propose SUPERSEDED with the replacement, and flag affected matters red now.

   Until George approves, the installed map stays unchanged, and any entry with a proposed update, downgrade, or supersession is treated as PARTIAL in all work.
5. **Audit one matter** using the competency sheet (`competency-matrix.md` §8): either George's pick or the rotation (§5 below). List every mandatory competency below Level 3, with the gap, fix, owner, and due date.
6. **Report.** Fill `templates/weekly-improvement-report.md`, one page, **red items first**. Deliver it in the session. Save it to `Intel/weekly/YYYY-MM-DD_Weekly-Improvement-Report.md` next to the ledger only if Dropbox writes are enabled (`learned-intelligence.md` §1; create-only); otherwise mark it "not saved: Dropbox writes not enabled".
7. **Propose skill edits.** If a lesson is durable and generalizable, prepare the edit per §6 below and **wait for George's approval**. Never save without it.
8. **Align CLE and training.** Map recurring below-floor competencies and new-law items to CLE topics for the current biennial compliance period (see authority map, CLE entry). Map staff-facing gaps to `/00_WeaverLawOS/06_Training` items.
9. **Check automation.** Apply the rule in §7.

## 3. Completion condition (observable)

The weekly run is complete only when **all** of the following are true:
- [ ] A report exists, delivered in the session and saved (or flagged "not saved: [reason]"). It follows the template, and every section has content or "none — sources checked: [list]".
- [ ] Red items appear first.
- [ ] Every ledger entry created this run is echoed by ID (or "no durable lessons this week").
- [ ] Every authority-map entry due within 30 days carries a proposed result (confirmed, updated, or superseded) pending George's approval.
- [ ] Exactly one matter audit is recorded with scores, or "no eligible matter" with the reason.
- [ ] Every skill-edit proposal shows status `pending George's approval`.
- [ ] The automation status line is filled.

If any box is unchecked, the run is reported as **INCOMPLETE**, with the missing step and the reason.

## 4. Scan sources and cadence

Every URL below loaded and was checked on 2026-10-20. **Recheck the list quarterly**: court domains move. The Court of Appeals site has moved from gaappeals.us to gaappeals.gov (moved notice seen 2026-10-20).

**Scan in this order:**

| # | Source | URL | What to look for / cadence |
|---|---|---|---|
| 1 | Supreme Court of Georgia: forthcoming opinions | https://www.gasupreme.us/forthcoming-opinions/ | Next release date and case list. Links go live "by 9:00 a.m." on the release date. **No fixed weekday.** |
| 2 | Supreme Court of Georgia: opinions by year | https://www.gasupreme.us/2026-opinions/ (change the year) | Every criminal opinion released in the window. The "Final Copy" in the Advance Sheets replaces slip versions, so recheck quotes. |
| 3 | Supreme Court of Georgia: rule amendments | https://www.gasupreme.us/rules/amendments-to-rules/ | USCR, State Court, Supreme Court, and Bar Rule orders. The compiled USCR lags behind these orders. |
| 4 | Court of Appeals of Georgia: opinion search | https://www.gaappeals.gov/opinion-search/ (date range = last 7 days) · docket: https://www.gaappeals.gov/docket-search/ | Criminal opinions. Check whether each is binding or physical precedent. PDFs are served from efast.gaappeals.gov. |
| 5 | Eleventh Circuit: published opinions (RSS) | https://media.ca11.uscourts.gov/opinions/rss/pubopnsfeed.php | Fourth, Fifth, and Sixth Amendment decisions (persuasive in state court; controlling in federal habeas) |
| 6 | U.S. Supreme Court: slip opinions | https://www.supremecourt.gov/opinions/slipopinion/26 (OT2026; increment each October) | Criminal procedure, Confrontation, Fourth Amendment |
| 7 | Governor: signed and vetoed legislation | https://gov.georgia.gov/executive-action/legislation/signed-legislation (year pages) | Signing season (roughly April–May) and special sessions. Read each Act's effective-date section. |
| 8 | Georgia General Assembly | https://www.legis.ga.gov/legislation/all | Bill status, Act numbers, effective dates. **The page is JavaScript-rendered**: a static fetch shows only "Loading...", so use a browser tool. |
| 9 | State Bar: formal advisory opinions + pending | https://www.gabar.org/general-counsel/advisory-opinions · …/proposed-opinions-pending-with-the-supreme-court-of-georgia | Ethics changes. **Watch for adoption of proposed GRPC 1.1 cmt. 6 (technology competence) and the Rule 5.3/1.6(c) AI amendments**, which were not adopted as of 2026-10-05. |
| 10 | State Bar: CLE | https://www.gabar.org/programs/continuing-legal-education/new-cle-rules | Rule or deadline changes affecting the 2026–27 period |

**Standing watch list**, checked every run until resolved:
- *Dermen v. State*: blood-refusal admissibility. Court of Appeals A25A1996 transferred it to the Supreme Court of Georgia; no disposition found as of 2026-10-20.
- Overruling of what remains of *Gary v. State* (no good-faith exception for warrants lacking probable cause). See the Ledbetter (2024) and Jones (2025) concurrences.
- HGN under Daubert after *Garrison* and *State v. Chambers*.
- Pattern charge corrections (e.g., § 2.02.25 gang nexus, disapproved in *Lee v. State*, 2026).

**Access notes:** use `www.gasupreme.us`; the bare host fails TLS from some environments. If the web reader is blocked, the shell can usually fetch these government sites directly. Read the opinion PDF, not just a summary. A source that couldn't be reached goes in the report's "Sources reached" line.

## 5. Audit rotation rule

Use George's pick if he names one. Otherwise:
1. The matter with the nearest hearing or trial in the next 30 days that hasn't been audited in the last 60 days.
2. Failing that, the active felony with the oldest last-audit date.
3. Record the audited matter and date as a `WORKFLOW` ledger entry ("audited [matter] YYYY-MM-DD") so the rotation can see it.

## 6. Skill-edit proposals

- **Threshold:** propose an edit when (a) a lesson reaches High confidence and is generalizable, (b) the same competency fell below the floor twice in 30 days, (c) an authority change makes the skill text wrong, or (d) George corrected the same thing twice.
- **Form:** one row per change in the report §8 (file · one-line change · evidence), plus a unified diff. Authority-map changes from steps 3 and 4 are reference changes and follow this path.
- **Mechanism:**
  - **SKILL.md changes** go through the session's skill-proposal flow (the review card). It must carry the **complete** updated SKILL.md, because a saved proposal replaces the whole file.
  - **Reference or template changes** get a diff plus a repackaged `.skill` bundle for George to install. A SKILL.md-only proposal card can't carry reference files.
  - If neither path is available, put the diff in the report and stop.
- **Never** change the non-negotiables, the privilege guardrail, or the verification standard on the strength of a weekly lesson. Those change only when George asks directly.

## 7. Automation offer rule

- At the end of each weekly run, check whether a scheduled weekly run of this protocol exists (the session's scheduled-task listing).
- **If none exists** and no offer was made in the last 30 days, offer once: "Want me to schedule this to run every Monday at 7:00 a.m. ET?" Record the offer date in the report §10.
- **Never create, change, or delete a scheduled task without George's explicit confirmation in that session.** A scheduled run may not create another schedule.
- The scheduled prompt is Prompt 2 verbatim, with "[Sunday date]" resolved at run time to the most recent Sunday.
