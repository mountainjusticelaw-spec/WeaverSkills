# Foundation changelog

History of the files in `foundation/`. The documents themselves carry only their current version. Owner adoption of what they contain is recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md); a merge to `main` incorporates text but does not adopt it ([decision 0004](../decisions/0004-merge-to-main-is-incorporation.md)).

## Current versions

| Document | Version | Changed in this version |
|---|---|---|
| [FOUNDATION.md](FOUNDATION.md) | 1.3.0 | Formalize "Governance, Standards, and Control Protocols" section linking [RULES.md](RULES.md), [STANDARDS.md](STANDARDS.md), and [PROTOCOLS.md](PROTOCOLS.md) while preserving incorporation-versus-adoption rules (decision 0029 proposed). Earlier, 1.2.0: version history moved here; Releases and Dropbox details moved to INTEGRATIONS.md (decision 0014); credentials section links information classes (decision 0015) |
| [AUTHORIZATION.md](AUTHORIZATION.md) | 2.0.0 | Baseline plus per-skill risk classes; information classes; item 9 granted per matter and per skill instead of per action; temporary files the agent created may be deleted (decision 0015). Earlier, 1.0.1: version history moved here (decision 0014) |
| [EVALUATION.md](EVALUATION.md) | 1.2.0 | `installed` evidence depends on the risk class: low-risk skills no longer need evaluation evidence to be installed, high-risk skills do (decision 0015). Earlier: history moved here; status table aligned with the evaluation bar on `evals/results.json` (decision 0014) |
| [OPERATING.md](OPERATING.md) | 1.2.0 | Align preamble with [RULES.md](RULES.md), [STANDARDS.md](STANDARDS.md), and [PROTOCOLS.md](PROTOCOLS.md) so scaled workflows preserve mandatory authorization, attribution, and evidentiary controls (decision 0029 proposed). Earlier, 1.1.0: Quick requests skip full session start; decision-record threshold; cross-branch numbering (decision 0015) |
| [CAPABILITIES.md](CAPABILITIES.md) | 1.1.0 | Skill counts and per-skill statuses removed (they went stale); readers sent to `catalog.json` and `STATUS.md` (decision 0014) |
| [INTEGRATIONS.md](INTEGRATIONS.md) | 1.1.0 | Rules only: dated observation logs and the stored-items list moved to [knowledge/records/2026-10-31-integration-checks.md](../knowledge/records/2026-10-31-integration-checks.md); release and Dropbox rules from FOUNDATION.md gathered here (decision 0014) |
| [RULES.md](RULES.md) | 1.0.0 | Policy governance framework (`GOV-RULE-001` to `GOV-RULE-006`): binding authority sources, Rule Home precedence, incorporation vs. Owner adoption, 9-attribute control schema, requirement classification, and exception governance (decision 0029 proposed) |
| [STANDARDS.md](STANDARDS.md) | 1.0.0 | Documentation, code-comment, evidentiary, and AI-output standard (`STD-DOC-001` to `STD-AI-005`): canonical 9-section layout, ambiguity bounds, comment invariants, Shadow Claim elimination, and attribution integrity (decision 0029 proposed) |
| [PROTOCOLS.md](PROTOCOLS.md) | 1.0.0 | Standard operating protocols (`PRO-GOV-001` to `PRO-REL-006`): stakeholder request translation, doc/comment hygiene review, AI change review, evidence recording, Tier 1 exception lifecycle, and release disposition (decision 0029 proposed) |
| [README.md](README.md) | 1.2.0 | Align platform governance triggers across [CLAUDE.md](../CLAUDE.md) and [AGENTS.md](../AGENTS.md) and register Rule Homes and validator enforcement for `RULES.md`, `STANDARDS.md`, and `PROTOCOLS.md` (decision 0029 proposed). Earlier, 1.1.0: how rules are built, home precedence, yearly review (decision 0015) |
| [GLOSSARY.md](GLOSSARY.md) | 1.2.0 | Add definitions for `Rule home`, `Normative control`, `Control protocol`, `Shadow claim`, and `Compensating control` (decision 0029 proposed). Earlier, 1.1.0: risk and information class terms (decision 0015) |

## Earlier history

Version notes as they stood in each document's header before 2026-11-26, kept word for word:

- **FOUNDATION.md 1.1.0:** 1.0.0 on `main` since merge commit `030657d`; 1.1.0 incorporated into `main` through PR #2, merged on the owner's instruction of 2026-10-31 (decision 0004). Being on `main` makes text the repository's current record; which embedded policies are owner decisions, implemented conventions, proposals, or open questions is recorded in decisions/0003. Dropbox wording updated on branch `claude/weaverskills-foundation-byneh5` (PR #4) per the owner's decision 0005.
- **AUTHORIZATION.md 1.0.0:** on `main` since merge commit `030657d`; unchanged by PR #2 (decision 0004); owner adoption status of its contents: decisions/0003. Items on Dropbox updated on branch `claude/weaverskills-foundation-byneh5` (PR #4) per the owner's decision 0005, which records this change to Tier 2.
- **EVALUATION.md 1.1.0:** 1.0.0 on `main` since merge commit `030657d`; 1.1.0 machine-checkable evidence rules incorporated through PR #2 and PR #3 (decision 0004); owner adoption status of its contents: decisions/0003; the owner explicitly required machine-checkable evaluation evidence, see 0003.
- **OPERATING.md, CAPABILITIES.md, INTEGRATIONS.md 1.0.0:** incorporated into `main` through PR #2 on the owner's instruction of 2026-10-31 (decision 0004); incorporation is not owner adoption of each item, see decisions/0003.

## Commits that touched `foundation/` before this change

| Commit | Date | Subject |
|---|---|---|
| `e16c8ac` | 2026-11-01 | idea-assessment 0.3.1: quick takes state the recommendation's confidence (B-048) |
| `68c5251` | 2026-11-01 | Record the E6 regression and the harder debugging/verification pilot |
| `d41a6ba` | 2026-10-31 | Record the Dropbox AI skills folder as storage and the three stored skills |
| `b402410` | 2026-10-31 | Record three-skill pilot and Dropbox publication status |
| `cf41172` | 2026-10-31 | Record the owner's merge decision as incorporation, not adoption (decision 0004) |
| `79967c3` | 2026-10-31 | EVALUATION.md: state how extra evals/ files are accounted for in imported packages |
| `4ea6a74` | 2026-10-31 | Bind evaluation evidence to case definitions as well as package content |
| `0ee8f29` | 2026-10-31 | Validator: safe YAML, full package inventory, local-change records, evaluation evidence |
| `bd5d13f` | 2026-10-31 | Targeted repairs: portable boundaries, decision status, proportional rules, content fixes |
| `aaef028` | 2026-10-31 | Add candidate register, verification record, loading guide results, and handoff |
| `99bf8c1` | 2026-10-31 | Establish operating foundation, records, candidate register, and first seven skills |
| `139e5b8` | 2026-10-31 | Bootstrap WeaverSkills foundation, repository skeleton, and validator |

`git log -- foundation/` gives the full list.
