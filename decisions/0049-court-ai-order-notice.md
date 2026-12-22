# 0049 — Which Georgia legal skills carry the court AI-order notice

- **Status:** accepted (items 1 to 5, which skills carry the notice); items 6 to 8 are an implemented convention
- **Date:** 2026-12-21
- **Decided by:** owner, for items 1 to 5. Asked "Do you approve putting the court AI-order warning in those 18 skills and leaving it out of the rest?", the owner answered "Yes" (conversation, 2026-12-21, 20:55 Eastern). He had been given the groups in summary and the full list in pull request #135. Items 6 to 8 (one repeated text and its wording, the single court list, the test) were not put to him one by one and are the agent's convention, which he may correct. That answer approved neither the merge nor an update of any installed copy. Asked "Do you want me to merge pull request 135, the court AI-order warning, into the main branch of WeaverSkills?", the owner answered "Yes" (same conversation, 21:03 Eastern). Updating installed copies still needs his approval.
- **Engagement:** firm-wide

## Context

Georgia courts have begun to order anyone who uses AI on a filing to disclose or certify it. The Appalachian Judicial Circuit's superior-court order applies to filings submitted after May 18, 2026, civil and criminal, and reaches AI used "to prepare, draft, alter or review a filing or evidence." Before this change two of the firm's 38 legal skills had a rule on it: `ga-proposed-order-candor-gate` and `elite-georgia-civil-litigation-strategist`.

## Decision

1. A legal skill carries the notice when it drafts, checks or packages a paper for filing. Subject alone does not decide it.
2. **Carries the notice (18):** `ga-draft-motion`, `ga-draft-order`, `ga-draft-note`, `ga-draft-declaration`, `ga-statewide-format`, `ga-pro-se`, `ga-schedule-hearing` and `ga-first-30-days` draft; `ga-fact-check` and `ga-quality-check` check; `ga-file-packet` and `ga-submit-order` package or send; `georgia-criminal-defense-elite`, `ga-civil-litigation`, `ga-domestic-relations`, `ga-estates-trusts`, `ga-personal-injury` and `ga-real-property` draft and check.
3. **Keeps its own stricter rule (2):** the gate and the strategist.
4. **Left out because it sends the paper to a skill in item 2 (13):** `ga-cobb`, `ga-consumer-debt`, `ga-county-courts`, `ga-deadlines`, `ga-discovery`, `ga-family-court`, `ga-family-law`, `ga-fulton`, `ga-gwinnett`, `ga-hearings`, `ga-magistrate`, `ga-post-judgment`, `ga-state-court`.
5. **Left out because it produces no paper for filing (5):** `ga-criminal-deadline-sentinel`, `ga-law-references`, `ga-research-standards`, `ga-statute-authority-ledger`, `georgia-obligation-register-draft`.
6. The notice is one text, repeated word for word, because a skill can be installed alone. It states no court's rule as current: it says to look for the order, list the AI tools used, mark where a certification goes, and leave the certification to the attorney.
7. What is known about each court stays in one place, `ga-proposed-order-candor-gate/references/circuit-ai-orders.md`.
8. A new legal skill is placed in one of these classes in `scripts/test_court_ai_order_notice.py`; the test fails until it is.

## Alternatives considered

- **All 38 skills.** Repeats the notice where no paper is produced and adds text to every session that loads several of these skills.
- **Only the drafting skills.** Misses the checking skills. The Appalachian order reaches AI used to review.
- **One shared skill that the others name.** Fails when a skill is installed without it.

## Consequences

- A venue skill used without `ga-statewide-format` or a drafting skill does not show the notice.
- Discovery requests and responses are not covered by the notice. Whether a court's order reaches papers that are served and not filed is an open question for the attorney.
- Copies already installed in the owner's Claude account do not change. Updating them is Tier 2.
- Decision 0048 is on another open branch (pull request #134), and both branches edit `catalog.json`, `BACKLOG.md` and `STATUS.md`. A trial merge on 2026-12-21 conflicted only in `STATUS.md`. The second to merge reconciles it.

## Evidence

- **Verified:** the classes, by reading each skill's description, drafting sections and hand-off list on `main` at `59a9d6e`, 2026-12-21. The test checks that the copies match, that each skill in item 4 names a skill in item 2, and that every legal skill has a class.
- **Source-reported:** the Cherokee County Superior Court order (The Expert Record; WSB-TV, October 7, 2026) and the Cherokee County Magistrate Court order (tribuneledgernews.com, mid-2025). Neither order was opened.
- **Not run:** no evaluation case. One critical case was added to each of the six skills in item 2 that have cases; the twelve court-document skills have none.
