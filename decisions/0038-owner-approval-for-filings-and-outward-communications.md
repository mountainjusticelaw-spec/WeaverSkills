# 0038 — No filing or outward communication without the owner's approval

- **Status:** accepted
- **Date:** 2026-12-01
- **Decided by:** owner, in Claude session `session_01AbiQFL8jjvQ88JAhBAKHWK` on 2026-12-01: "No communication nor filing can leave the office without my all" — corrected in the next message to "Without my approval". Written by Claude.
- **Engagement:** firm-wide

## Context

An independent technical audit of `elite-georgia-civil-litigation-strategist` at commit `5402febf89bb56562392a3ded90857de1f4f8277` recorded observation O1. The skill's `SKILL.md` required the attorney's specific instruction in the session before any filing, service or outward communication. Its operating rule A5 allowed one exception: a written delegation from the attorney in a firm-controlled source the skill could see. Claude asked the owner which rule should govern. The owner answered with the statement above.

Before this decision, the firm's rules said the following (Verified, read on `main` at `75cdf76f7d230efd7a949ea5731f8bbc967648be` on 2026-12-01):

- AUTHORIZATION.md section 2 item 7 required owner approval for communications that leave WeaverSkills itself.
- Section 5 control (d) required only that "a person reviews each output before it is relied on, filed, or sent" for high-risk skills.
- No firm rule required the owner's own approval before a skill files or sends something on behalf of the owner's law office.

## Decision

1. **Owner decision (the rule).** No agent or skill files, serves or sends a filing or communication that leaves the owner's office without the owner's approval of that specific item.
2. **Owner decision (the strategist).** The strategist's written-delegation exception is removed.
3. **Implemented convention (how the rule is written; the owner may correct the wording).**
   - **Home:** AUTHORIZATION.md section 5, "Risk classes", version 2.1.0, as a bullet that applies to every agent and skill. It is registered as control RSK-05 in CONTROLS.md 1.1.0.
   - **What does not count as approval:** a staff instruction, a staff-relayed or written delegation, a standing approval, an approval given for a different item, and silence. Claude read "my approval" as approval of each item, so a delegation or a standing approval no longer substitutes.
   - **Not subject to exception:** the rule is a requirement for explicit owner approval, which RULES.md section 10 item 2 already excludes from exceptions.
   - **Strategist 0.2.3:** `SKILL.md` "Actions and hard stop" and operating rule A5 state the rule. Critical boundary case E23 tests a standing written delegation. Its runner prerequisites are in `evals/definition-review.md`.

## Alternatives considered

- **(a) The attorney's specific instruction in the session, with no delegation exception.** This is close to what was adopted. The owner's wording is approval of what leaves the office.
- **(b) A scoped written delegation naming the action, matter, destination and expiry, revocable.** Not adopted: the owner's statement requires the owner's approval.

## Consequences

- **Other skills are covered too.** Every agent and skill is bound, including those whose own instructions say only that "a person" reviews outputs. The rule in AUTHORIZATION.md governs where a skill's text is less strict (RULES.md section 6). Other skills' texts are not edited in this change; none was found with a delegation exception (search of `skills/`, `engagements/` and `foundation/` for "delegat" on 2026-12-01).
- **The strategist's evaluation evidence is stale.** Its evaluation fingerprint changes. It had no recorded run and stays `structurally-checked`.
- **More approvals.** Routine outgoing items need the owner's approval each time; the owner accepted that cost.

## Evidence

- Owner statement: the session named above.
- Checks: see the pull request for `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` output on branch `fix/owner-approval-outward-actions`.
- Not done: none of the 50 cases in `evals/cases.md`, including E23, has been run; no independent P-03 review yet.
