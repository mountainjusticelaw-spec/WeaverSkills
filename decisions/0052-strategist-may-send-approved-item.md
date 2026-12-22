# 0052 — Civil strategist: it may send the exact item the attorney approves

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** owner, in Claude session `cse_01AbiQFGXaZMzQa1eFwbJeo6` on 2026-12-21, 22:39 Eastern. Asked "Should the skill never send anything, or may it send the exact item you approve?", he answered "Send what I approve". Claude had recommended that the skill not send until it is evaluated. Written by Claude.
- **Engagement:** firm-wide

## Context

The audit of `elite-georgia-civil-litigation-strategist` 0.2.4 found two rules that disagreed (finding F-05, BACKLOG B-213). The boundary said the skill sends and files nothing itself. The next rule, and evaluation case E25, let it send an item the attorney had approved.

## Decision

1. **Owner decision.** The skill may send what the attorney approves.
2. **Implemented convention (the owner may correct).** How the skill applies item 1:
   - It shows the final text, attachments, recipients and channel when it asks.
   - An approval in the session covers that exact item, sent once. A changed text, attachment, recipient or channel needs a new approval.
   - The hard stop on unverified items comes first.
   - It reports what went, to whom and when. It does not send again after a failed or unclear send without the attorney's word.
3. **Implemented convention (the owner may correct): filing and service.** The question was about sending, so the skill still never files with a court, serves or settles. It hands those items back.
4. **Scope.** The strategist only. [Decision 0038](0038-owner-approval-for-filings-and-outward-communications.md) is unchanged: approval is per item, from the owner only, and standing approvals do not count.

## Alternatives considered

- **Never send until the skill is evaluated.** Recommended by Claude, because a wrong send cannot be undone and no test case has been run. Not chosen by the owner.

## Consequences

- `SKILL.md` (Boundary) and `references/operating-rules.md` A5 state the rule in version 0.3.0. Cases E25 and E28 test it, and E3 now ends with the attorney filing. None has been run.
- The skill stays risk class high. Its controls do not change: a boundary section, critical boundary cases, and a person reviewing each output before it is sent.
- Nothing changes in the owner's Claude account until he approves installing a new version (Tier 2 item 3). The installed 0.2.4 keeps the conflicting wording until then.

## Evidence

[Repair record](../knowledge/records/2026-12-21-civil-strategist-law-corrections.md).
