# 0014 — Consolidate the foundation documents; proposed rule changes

- **Status:** proposed; part C partly superseded by decision 0015 (see part C). Parts A and B are implemented on branch `foundation/consolidate-rules` as structure and wording changes; the owner may reject any of them. Part C changes no rule until the owner approves each item.
- **Date:** 2026-11-26
- **Decided by:** the owner asked for the consolidation ("yes, draft the consolidation on a branch", 2026-11-26) and set the standard: "The rules need to be to industry standard, proper and safe, but not overly burdensome and conflicting." The changes themselves are the agent's, within Tier 1. No owner decision on part C yet.
- **Engagement:** firm-wide

## Context

A review on 2026-11-26 found the foundation sound in substance but hard to use as a whole: version history mixed into rule text, current state copied into rule documents and gone stale (`CAPABILITIES.md` said 29 packages and none evaluated; `STATUS.md` said 37 and that merged PR #21 was not merged), the same rule restated in three or four files, overlapping terms, two documents that contradicted each other, and decision numbers colliding across branches (two `0009`s earlier; two `0012`s now).

## A. Structure and wording changes made (no rule changed)

1. **Index and rule homes:** new [foundation/README.md](../foundation/README.md) lists each document, its scope, and the one home of each rule.
2. **Glossary:** new [foundation/GLOSSARY.md](../foundation/GLOSSARY.md), including the two meanings of "stage" and a table showing how the audit skills' five evidence classes correspond to the firm's labels.
3. **History out of rule text:** each document's header is now one line; the old version notes, word for word, and the commit list are in [foundation/CHANGELOG.md](../foundation/CHANGELOG.md). Versions bumped: FOUNDATION 1.2.0, CAPABILITIES 1.1.0, INTEGRATIONS 1.1.0, AUTHORIZATION 1.0.1, EVALUATION 1.1.1, OPERATING 1.0.1.
4. **One home per rule:** release and Dropbox details moved from FOUNDATION.md to INTEGRATIONS.md; FOUNDATION keeps the principle and a pointer. Every Dropbox rule that was in FOUNDATION ("list before writing", "never overwrite", stage labels, category subfolders, an index at the top) is now in INTEGRATIONS.md "Dropbox". Existing section headings were kept, because other records quote them by name.
5. **State out of rule documents:** INTEGRATIONS.md now holds rules only; its dated observations and the stored-items list moved word for word to [knowledge/records/2026-10-31-integration-checks.md](../knowledge/records/2026-10-31-integration-checks.md). CAPABILITIES.md no longer gives counts or per-skill statuses, and its map now includes the `legal` category and `skill-library`. FOUNDATION.md "Staging" no longer says which stage is current; STATUS.md does.
6. **STATUS.md:** the 5,237-character opening paragraph became a dated change log; two stale facts were corrected against git and `catalog.json` (PR #21 merged at `1e269b7`; 67 packages: 19 original, 48 upstream), and five merges it never mentioned are listed.
7. **Entry files:** CLAUDE.md and AGENTS.md also point to the index and glossary.

## B. Conflicts resolved toward the rule's home

| Conflict | Resolution |
|---|---|
| EVALUATION.md's status table required `evals/results.md` for `evaluated`; the same file's evaluation bar, and the validator, require `evals/results.json` and say `results.md` "is not evidence on its own" | Table now names `evals/results.json`, with `results.md` optional |
| CLAUDE.md and AGENTS.md: always write a handoff when stopping early; OPERATING.md section 6: skip it when the PR and BACKLOG already say everything | Entry files now say "when OPERATING.md section 6 calls for one" |

One conflict is not resolvable by wording and is item C6 below.

## C. Proposed rule changes

**Outcome (2026-11-26):** after the owner's instruction recorded in [decision 0015](0015-baseline-and-risk-classes.md), C3 to C8 are applied (C3 as AUTHORIZATION.md "Information classes"; C4, C6, C7 in OPERATING.md; C5, C8 in foundation/README.md). C1 (adopt AUTHORIZATION.md) and C2 (protect `main`) still need the owner. The table below is the proposal as first written.


Each item is meant to match common practice for a small firm without adding process. Reference points are general, not certifications: the NIST AI Risk Management Framework (AI RMF 1.0, "Govern" function), ISO/IEC 42001:2023 (AI management systems), and GitHub's documented protected-branch practice.

| # | Proposal | Why | Burden |
|---|---|---|---|
| C1 | **Adopt AUTHORIZATION.md** as written or amended, by an explicit owner statement recorded in a decision | Decision 0003 records the approval list as agent-written and never confirmed. Both reference frameworks put owner approval of policy at the center | One statement from the owner |
| C2 | **Protect `main`** in GitHub: require a pull request and the passing `validate` check; block force-push and deletion (B-005) | Turns "never commit to main" from a convention into an enforced control | One-time setting, owner only (Tier 2, access) |
| C3 | **Information classification**, text below | "No confidential client material" is the only rule today; agents need to know what counts | None beyond today's rules; it names the categories they already imply |
| C4 | **Record numbering:** before giving a new decision or BACKLOG item its number, fetch and take the next number not used on `main` or any remote branch; if two merges still collide, the later merge renumbers its record | Duplicate numbers have happened twice | One command: `git fetch origin && git ls-tree -r --name-only` over the remote branches, or a small script later |
| C5 | **Precedence:** when a restatement differs from the rule's home (foundation/README.md table), the home governs and the restatement is corrected | Prevents drift from becoming a conflict | None |
| C6 | **Decision-record threshold:** write a decision record when the owner changes a rule, approves a Tier 2 action, chooses between alternatives that later work depends on, or sets an engagement's direction. Other owner choices go in the commit or PR description | CLAUDE.md says "record any decision the owner makes"; OPERATING.md section 2 says records only when they carry information someone needs later. This removes the conflict and the paperwork | Less than today |
| C7 | **Scale session start to the work:** a Quick request (answer, opinion, short review, no changes) needs only the entry file and foundation; git state, STATUS, BACKLOG and open handoffs are checked before Task or Engagement work | OPERATING.md section 1 asks for every step every session, even when nothing will change | Less than today; safe because Quick work changes nothing |
| C8 | **Review cadence:** the owner reviews the foundation once a year, or sooner when a decision changes a rule; the agent prepares a one-page summary of changes since the last review; each document's header gains "Last reviewed: date" | Policies without a review date drift; ISO/IEC 42001 expects periodic review | One review a year |

### C3 draft text (for FOUNDATION.md "Credentials and confidential material")

> | Class | Examples | Where it may be stored |
> |---|---|---|
> | Public | Published skills, public law, open-source code | Anywhere, including this repository |
> | Internal | Firm records, skills, decisions, synthetic test data | This repository and the Dropbox AI skills folder |
> | Confidential | Credentials, API keys, the owner's personal or financial data, non-public vendor terms | Platform secret stores or the system that owns it; never this repository, a skill package or a prompt to an outside service unless the owner approves that disclosure |
> | Client-privileged | Client files, matter facts, communications, work product | Only the office's systems built to hold them (for example, the practice-management and matter folders). Agents touch it only with Tier 2 approval naming the matter and the action; never in this repository |
>
> When unsure, treat material as the higher class.

The Client-privileged row restates the existing Tier 2 item 9 and the existing "no confidential client material" rule; it reflects the lawyer's duty of confidentiality (for a Georgia lawyer, Georgia Rule of Professional Conduct 1.6; *not re-verified for this record*).

### Considered and not proposed

- **A decision record for every foundation change beyond wording:** adds paperwork without adding safety; the changelog and PR already record changes.
- **A full ISO/IEC 42001 management system, risk register or responsibility matrix:** disproportionate for a one-owner firm; C1, C2 and C8 cover the parts that matter here.

## Consequences

- Always-loaded text is only slightly shorter: the four documents CLAUDE.md imports went from 4,532 to 4,386 words (about 3 percent). The gain is in clarity, not size. INTEGRATIONS.md, read only when needed, fell from 126 to 80 lines.
- STATUS.md on this branch will conflict with other open branches that edit its first paragraph (for example `claude/eloquent-shannon-awbv4y`); whichever merges second re-applies its entry as a change-log line.

## Evidence

- `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` pass on this branch (run 2026-11-26).
- Moved text was copied by script from the earlier file, not retyped; `git diff` on this branch shows each move.
