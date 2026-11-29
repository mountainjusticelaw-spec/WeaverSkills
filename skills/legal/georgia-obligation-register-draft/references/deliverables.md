# Deliverables

Emit these sections on every material run (shorten only when a single OBL is requested and coverage is still stated).

1. **Verification Queue** — Proposed items sorted by tier, then operative or protective date; each with the exact source location the verifier must open.
2. **Conflict Register** — Every obligation with more than one candidate date, time, or venue, sources side by side.
3. **Coverage Statement** — Sources and versions reviewed, inaccessible items, unreviewed items.
4. **Reconciliation Findings** (only if a calendar of record was readable) — Proposed vs entered differences; never auto-correct.
5. **Preparation Plan** — Proposed preparation tasks and reminders linked to parent OBL-IDs (INTERNAL-TARGET / REMINDER only).
6. **Rule-Change Watch** — Authorities relied on that are pending amendment, recently amended, or unconfirmed, with affected OBLs.
7. **Status line** — `DRAFT DELIVERED` | `READY FOR HUMAN REVIEW` | `BLOCKED` | `HUMAN ACCEPTED` (last only with evidence).

## Acceptance criteria (draft quality)

- Every reviewed trigger accounted for.
- Correct kind/tier/status; no computed date presented as court-stated.
- Every computed date has a trace with pinpoint or UNVERIFIED-LAW from the delegated skill’s actual output (`ga-deadlines` or `ga-criminal-deadline-sentinel`). Civil rows may mark raw/roll fields UNKNOWN when the civil tool does not expose them.
- Conflicts preserved; UNKNOWN fields visible.
- Date verification, approval to enter, and approval to act remain three separate human steps outside this skill.
