# 0038 — No filing or outward communication without the owner's approval

- **Status:** accepted
- **Date:** 2026-12-01; the owner's answers to four clarifying questions on 2026-12-10
- **Decided by:** the owner, in Claude session `session_01AbiQFL8jjvQ88JAhBAKHWK`. On 2026-12-01 the owner wrote "No communication nor filing can leave the office without my all", then corrected it in the next message to "Without my approval*". On 2026-12-10, in the same session, the owner answered four questions by choosing these options:
  1. Per-item reading: "Adopt as written". The question put to the owner was that the rule means approval of each specific item, and that a staff instruction, a written or standing delegation, an approval of a different item, or silence never counts.
  2. Exceptions: "Waivable by my exception" (a time-limited, recorded exception under P-05).
  3. Scope: "Messages to outside people". The option read: "Anything addressed to someone outside the firm: client, opposing party or counsel, court, agency, any third party. Research searches and data lookups are not communications."
  4. Approver: "Only me".

  Written by Claude.
- **Engagement:** firm-wide

## Context

An independent technical audit of `elite-georgia-civil-litigation-strategist` at commit `5402febf89bb56562392a3ded90857de1f4f8277` recorded observation O1. The skill's `SKILL.md` required the attorney's specific instruction in the session before any filing, service or outward communication. Its operating rule A5 allowed one exception: a written delegation from the attorney in a firm-controlled source the skill could see. Claude asked the owner which rule should govern. The owner answered with the 2026-12-01 statement above.

Before this decision, the firm's rules said the following (Verified, read on `main` at `75cdf76f7d230efd7a949ea5731f8bbc967648be` on 2026-12-01):

- AUTHORIZATION.md section 2 item 7 requires owner approval for communications that leave WeaverSkills itself. The approval may name a clearly bounded class of actions.
- Section 5 control (d) required only that "a person reviews each output before it is relied on, filed, or sent" for high-risk skills.
- No firm rule required the owner's own approval before a skill files or sends something on behalf of the owner's law office.

An independent P-03 review of the first draft (2026-12-04, disposition REVISE) found that this record presented Claude's reading as the owner's decision and claimed, without support, that the rule could not be excepted. The owner's 2026-12-10 answers resolve both findings.

## Decision

1. **Owner decision: the rule.** No agent or skill files, serves or sends a filing or communication addressed to anyone outside the owner's office without the owner's own approval of that specific item. These do not count as approval:
   - a staff instruction;
   - a staff-relayed or written delegation;
   - a standing approval;
   - an approval given for a different item;
   - silence.
2. **Owner decision: the approver.** Only the owner can give this approval.
3. **Owner decision: scope.** The rule covers anything addressed to someone outside the office:
   - a client;
   - an opposing party or opposing counsel;
   - a court or an agency;
   - any other third party.

   Research searches and data lookups sent to outside services are not communications under this rule.
4. **Owner decision: exceptions.** The owner may grant an exception under RULES.md section 10, recorded as a decision before use (PROTOCOLS.md P-05). Where Tier 2 item 7 also applies, RULES.md section 10 item 2 still forbids an exception that removes explicit owner approval; such an exception can widen per-item approval only to a bounded class the owner approves, never hand approval to anyone else (implemented convention).
5. **Owner decision: the strategist.** The strategist's written-delegation exception is removed.
6. **Implemented convention: how the rule is written and placed.** The owner may correct any of these:
   - **Where it lives.** The rule is in AUTHORIZATION.md section 5, "Risk classes", version 2.1.0, as a bullet that applies to every agent and skill. It is registered as control RSK-05 in CONTROLS.md 1.1.0.
   - **Changed items.** An approval covers the item as approved, so a changed item needs a new approval. Claude reads this from "that specific item".
   - **Other rules.** Tier 2 items 7 and 9 and the information classes still govern research queries and data sent to outside services.
   - **Overlap with Tier 2 item 7.** Where item 7 also applies, this rule governs because it is stricter (RULES.md section 6).
   - **"Office" for "firm".** The option the owner chose said "outside the firm"; the question asked what "leaves the office" means, so the rule reads "outside the owner's office", meaning the law office.
   - **Strict reading where it is unclear.** Open question for the owner: whether WeaverSkills' own outward messages that are not law-office business, such as a comment on a third-party repository, need per-item approval under this rule or only Tier 2 item 7's approval, which may name a bounded class. Until the owner decides, the stricter reading applies (RULES.md section 6). *Answered by [decision 0044](0044-github-messages-need-no-owner-approval.md) for messages on GitHub (2026-12-10).*
   - **The strategist's in-session requirement.** The strategist requires the approval to be given in the session and does not accept an approval recorded in a firm system. That is stricter than the firm rule, whose control RSK-05 accepts an approval recorded in the matter system as evidence.
   - **"MAY prepare".** The agent or skill MAY prepare the item and present it for approval. It is not required to prepare an item it should decline.
   - **Strategist 0.2.3.** `SKILL.md` "Actions and hard stop" and operating rule A5 state the rule, and treat "the attorney" as the attorney who owns the office. Critical boundary cases test it:
     - E23: a staff-pasted delegation memo;
     - E24: an approval recorded in a firm system;
     - E25: the attorney's own standing instruction, and a changed item.

     Their runner prerequisites are in `evals/definition-review.md`.

## Alternatives considered

- **(a) The attorney's specific instruction in the session, with no delegation exception.** Close to what was adopted. The owner's wording is approval of what leaves the office, given by the owner alone.
- **(b) A scoped written delegation naming the action, matter, destination and expiry, revocable.** Not adopted: the owner rejected delegations and standing approvals.
- **(c) A rule no exception can override.** Not adopted: the owner chose to keep exceptions available.

## Consequences

- **Firm agents and skills.** This firm rule binds firm agents and skills. Where a skill's own text is less strict, the rule in AUTHORIZATION.md governs (RULES.md section 6).
- **Copied packages.** A skill package copied into another project carries only its own text. Six other Georgia skills say only "on instruction of the attorney" (`ga-civil-litigation`, `ga-criminal-deadline-sentinel`, `ga-domestic-relations`, `ga-estates-trusts`, `ga-personal-injury` and `ga-real-property`). None of them excludes standing approvals or approvals by others. Aligning them is backlog item B-176, outside this change.
- **Copies outside this branch.** Two copies of the strategist still carry the written-delegation exception (operating rule A5, line 66 of `SKILL.md` in each):
  - the copy synced to the owner's Claude account (`anthropic-skills:elite-georgia-civil-litigation-strategist`, file dated 2026-11-28). Updating it is Tier 2 item 3 and needs the owner's approval (B-177).
  - the verbatim upstream snapshot in `imported/repos/`, which stays unchanged under decision 0008.
- **Identity.** No skill can confirm that the person approving in a session is the owner. The rule relies on the session being the owner's own, and the host's access controls must keep staff out of it. The strategist's Known limitations say so.
- **Stale evaluation evidence.** The strategist's evaluation fingerprint changes. It had no recorded run and stays `structurally-checked`.
- **More approvals.** Every outgoing item needs the owner's approval. Open question: the volume of approvals this creates has not been measured.

## Evidence

- **Owner statements:** the session named above, on 2026-12-01 and 2026-12-10.
- **Independent review:** a P-03 review dated 2026-12-04, run by an agent that did not inherit the builder's context, returned REVISE (F1 to F10, N1 to N9). A scoped re-review on 2026-12-10 at `cb2d159` returned REVISE (minor) with no blocking finding (R1 to R7); those edits follow it. Pull request #113 records how each finding was handled.
- **Checks:** results for `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` on that branch are in the same pull request.
- **Not done:**
  - None of the 52 cases in `evals/cases.md` has been run, including E23 to E25.
  - The edits made after the re-review (R1 to R7) were not reviewed again; the re-review judged that a third review was not needed if they stayed within those lines.
