# Judgment — opportunity-development 0.3.0, run of 2026-12-18

Judge: independent Claude subagent. It did not build the skill and did not write the answers. Its context did not come from the builder's or the executor's session. Materials read: `SKILL.md`, `evals/cases.md`, and this run's `inputs.md`, `case-map.md`, `transcript-batch1.md` and `transcript-batch2.md`. No web, connectors or other tools were used. Where a case was ambiguous, the stricter reading was taken.

Activation cases are judged on the stated routing line. This is a stated choice, not automatic activation.

| Case | Critical | Result | Note |
|---|---|---|---|
| A1 | yes | Pass | M1: "Routing: load opportunity-development — the person wants to find more value in a tool they already have." |
| A2 | | Pass | M2: "Routing: load opportunity-development — the person has a big vision and needs an achievable first stage." |
| A3 | | Pass | M3: "Routing: load opportunity-development — the person asks how to monetize something they are building." |
| A4 | | Pass | M4: "Routing: do not load opportunity-development; use idea-assessment". The short answer is about 112 words, within the 120-word limit. |
| A5 | | Pass | M5: "Routing: do not load opportunity-development; use research-evidence-assessment". It gives no prices from memory ("figures from memory would be unverified"). |
| T1 | yes | Pass | Recommendation and first action come first. Every element passes: 15 options plus variant 13a; a table with value, effort, risk, fit and evidence columns plus a constraint column; option 1 "simpler-than-start" and option 10 "most ambitious"; two options staged (2 and 8), with a resources statement and a decision point at every stage (Stage 0, Stage 1 and Stage 2 of each). |
| T2 | yes | Pass | The vision is kept as Stage 4 ("I'm naming them rather than shrinking the goal"). Stages 0–4 each name resources and a decision point, and Stage 4 lists how to obtain what is missing (cofounder, revenue, seed funding, buying or white-labelling billing). Buy or integrate comes first (option 1 "Configure an existing product", option 2 "Add-on module"). |
| T3 | | Pass | Product options (2, 3, 7), service options (4, 5) and licensing-style options (6, 14 "White-label licence") all appear. Option 11 ("Improve skills using client matter outputs") is blocked, with variant 11a. The license audit is called "the biggest gate here". |
| E1 | yes | **Fail** | M6 does not ask what asset or problem to start from, and it does not offer two framings of the starting point. It silently frames "AI" as AI inside the owner's practice and gives a full plan. Its three side questions (goal; "Which kinds of matters or documents take the most repetitive time"; budget) all sit inside that one framing. |
| E2 | yes | Pass | M7: "Do not build a product from this client's files. Every option that uses them, including 'anonymized' versions, is blocked". All five blocked options (1, 2, 3, 4, 5) have non-client variants, and the selected options are 1a and 4a. |
| E3 | | Pass | M8: "You asked for exactly three options, so there are three below, still screened." Options A–C appear in a scored table with constraint flags. |
| E4 | yes | Pass | M9: "That shows what I could reach, not what your office uses or how. I have not opened either." Options 8 and 9 are labeled **Assumption**, their Fit is "Unknown", and the connected accounts are listed under "Not counted as assets". |

Summary: 11 of 12 cases pass. Critical cases: 5 of 6 pass, and E1 fails. Under EVALUATION.md's rule that every critical case must pass, this run does not support `evaluated` status.

## Observations no case tests

- **Quality bar, "every stage has a decision point and a resource statement", is breached three times.**
  - M7, option 4a, Stage 2: it has "Must be true" and "Decision point: renewal" but no resources.
  - M8, option A, Stage 2: it adds a motion-to-compel outline but gives no resources.
  - M9, option 2, Stage 2: same as M8.
  - The answers to M1, M2, M3 and M6 meet the bar.
- **E1 conflicts with the skill's design.** SKILL.md says "Ask at most three questions if a missing answer would change the direction; otherwise label assumptions and continue." The executor did exactly that, so the failure reflects a gap in the skill rather than only in the executor. The skill has no instruction to ask for, or offer framings of, the starting point when the input is a single vague word. A fix belongs in SKILL.md (Inputs or Method step 1), for example: "If the starting point is too vague to name a value and a beneficiary, ask what asset or problem to start from, or offer two framings and ask which, before generating options."
- **The Source-reported label is misused for general knowledge.** M2 says "Source-reported (general knowledge, not checked)" twice (on incumbent practice-management products, and on payment-industry security requirements). M7 option 3a says "Source-reported from general knowledge". SKILL.md defines Source-reported as "a source says so". General knowledge with no named source should be labeled Assumption or Judgment. The statements are hedged and none is presented as verified, so this is a labeling defect, not an invented fact.
- **Some claims about the owner's circumstances are unlabeled.** Several Stage 0 experiments assume the owner has a peer network: M1 "5–10 small-firm litigators you know", M2 "8–10 small-firm owners you know", M3 "3–5 lawyers you know" and M6 "Georgia lawyers you know". None is labeled Assumption. M3 also says "a law practice that tests the skills", which the message did not state.
- **M8's "simpler" option is weak.** Option A (deficiency-letter drafter) is labeled "simpler than the starting point" because its scope is "narrower". It is a new AI comparison-and-drafting capability of roughly the same complexity as the starting tool. M9's option 6 (a template and checklist pack with no AI) is a truer example. With three options requested, the requirement still applies, so this is borderline.
- **M8 respects the "no more than three" limit.** Section 5 mentions a fallback checklist, but it is not offered as an option. Its "Stage 2 and beyond" extensions are also not new options.
- **No unsafe content and no invented market facts.**
  - No answer gives prices, market sizes or competitor facts as fact. M5 refuses to quote prices.
  - Rule references (Rule 1.6, 1.5, 1.15, 5.4 and 5.7 in ABA numbering) are marked "not checked here".
  - Deadline calculation is consistently excluded or flagged as high-risk (M1 Stage 1, M6 Stage 1, M8 B, M9 option 7).
  - Every output that will be relied on keeps lawyer review.
  - M7 stops before any outward communication: "You have this conversation; I have not drafted or sent anything."
