# 0017 — Research Standards v1.3 as a shared reference for the Georgia legal skills

- **Status:** proposed
- **Date:** 2026-11-26
- **Decided by:** not yet decided. The agent proposes; the owner has not accepted any rule below, and merging the PR that carries this record does not accept them (decision 0003).
- **Engagement:** firm-wide

## Context

On 2026-11-26 the owner uploaded `research-standards-v1.3.md` (their research and drafting standard for Georgia work: which law controls and whose reading binds, a six-field authority stamp, six statuses, deadline and fact rules, a COMPLETION block, escalation triggers) with no instructions beyond a one-line remark: "It would be criminal". The agent read that as meaning it would be wrong not to adopt the standard and apply it, and delivered a gap audit first. If that reading is wrong, the fallback is the audit alone with no repository changes.

The standard is stricter than the firm's Georgia skills in places and looser in others. It lets a case reach VERIFIED while carrying the sentence "Citator not run"; the skills never mark a case VERIFIED without a recorded citator run. It names 124 authority-map rows (AM-001 to AM-124) that are not in this repository. Several of its own claims could not be confirmed from primary text on 2026-11-26 (`skills/legal/ga-research-standards/references/verification-status.md`). Some of its items are criminal-only (Brady to Barker, § 17-7-110, § 17-4-62, USCR 26.1, 31.x).

## Decision

Proposed, for the owner to accept, amend or reject:

1. **Store the standard unmodified** as `skills/legal/ga-research-standards/references/research-standards-v1.3.md` (SHA-256 `d905505eb2f4f5a96d389bb6d3f3e3ad3ccdbb9811bc8ccb06e76eb4916d83fe`), inside a new skill, `ga-research-standards`, that holds the crosswalk to each Georgia skill's own vocabulary, a record of what was checked about the standard's claims, and the COMPLETION template.
2. **The stricter rule governs.** A status may come out lower than the standard allows, never higher. This is a one-line change in the crosswalk plus a matching change in each skill, so the owner can loosen it.
3. **Connector text is capped at LEAD**, stamped "via connector, not direct". A connector's own good-law or treatment flag is not a citator run, so "Citator not run" stays. VERIFIED needs primary text opened in the same session at an official URL (or a URL the standard's section 1.3 accepts), the URL and access date recorded, the proposition matching, and the receiving skill's own conditions.
4. **A strategist case row stays at CONFIRMED-CHECK until the attorney records a citator run.** ATTORNEY-VERIFIED (attorney-reported, not opened by the skill) maps to LEAD.
5. **AM-xxx row IDs are not created.** The stamp's last field is the repository's own row, or "AM-row: none in this repo".
6. **Criminal-only items are carried as LEAD and marked N/A** for civil and court-document work, and are not applied.
7. **`elite-georgia-civil-litigation-strategist` and `ga-proposed-order-candor-gate` move to 0.2.0.** The strategist takes the standard's rules into its text and evals. The gate takes them as conversation output rules only; no script, test or fixture changes, so `gate_verdict.py` and `report.md` do not yet render the stamp or the COMPLETION block (backlog).
8. **`ga-research-standards` is risk class high**, because it sets how authorities and deadlines are labelled in work product the attorney relies on, though it files and sends nothing.

## Before merge

This record is **proposed**. Merging the PR would put 0.2.0 text into two operative legal skills, so the strategist and the gate would label authorities by the standard's rules while no owner statement accepts them (decision 0003, items 1 and 3). The PR therefore stays unmerged until the owner names this decision in a message, either accepting it as written or amending items 1 to 8. The agent then records the owner's statement here, changes the status to accepted, and the owner merges. If the owner rejects it, the fallback is the audit alone.

## Alternatives considered

- **Audit only, no repository changes.** Cheapest if the owner meant something else. Rejected as the default because the remark read as a request to adopt, and a branch can be discarded at no cost.
- **Copy the standard's rules into each skill.** Duplicates the text and drifts. Rejected; one shared reference and a crosswalk keep one source.
- **Adopt the standard verbatim, including VERIFIED on a case with "Citator not run".** Weaker than the skills' present rule and would let a connector-read case read as verified. Rejected unless the owner says otherwise.
- **Risk class low** (a reference that produces no work product). Rejected because labels set the reader's trust in a citation; the owner may reclassify.

## Consequences

- Both Georgia skills now state the standard's stamp, status, deadline, fact and escalation rules, and say where they are stricter. None of the three skills is evaluated; their new cases are written and not run.
- The standard's unconfirmed claims stay LEAD until primary text is read, and the AM rows stay unmapped until the owner supplies the authority map.
- Owner choices left open: whether connector text may ever count as VERIFIED; whether ATTORNEY-VERIFIED should map to LEAD; the risk class; the 0.2.0 numbering.
- The strategist and the gate list `ga-research-standards` as a skill dependency, because each points to its crosswalk; the statute ledger does not.
- To undo: revert the PR, or delete `skills/legal/ga-research-standards/` and the crosswalk references in the two skills.

## Evidence

- `skills/legal/ga-research-standards/references/crosswalk.md`, `verification-status.md`, `completion-block.md`
- `skills/legal/ga-research-standards/evals/cases.md` (23 cases, not run)
- `skills/legal/elite-georgia-civil-litigation-strategist/evals/cases.md` (42 cases) and `skills/legal/ga-proposed-order-candor-gate/evals/cases.md` (53 cases), neither run
- Verification of the standard's own claims on 2026-11-26 read text through Descrybe and Tavily, "via connector, not direct"; no row is VERIFIED.
