# 0015 — Standard baseline for every agent; extra controls per skill by risk class

- **Status:** accepted. Direction accepted 2026-11-26; AUTHORIZATION.md 2.0.0 adopted as written by the owner on 2026-11-27 (see "Adoption").
- **Date:** 2026-11-26
- **Decided by:** owner, in the Claude session of 2026-11-26: "Make the rules typical standard rules, modeled after industry standards, and if an agent needs to have more security because of its function we structure that individual agent not the entire system for no reason." Earlier in the same session: "The rules need to be to industry standard, proper and safe, but not overly burdensome and conflicting."
- **Engagement:** firm-wide

## Context

Decision 0014 consolidated the foundation without changing rules and listed eight proposed rule changes (C1 to C8). The owner then set the principle above. Two parts of the existing rules applied one control to everything: every skill needed full evaluation evidence before it could be recorded as installed, whatever it did; and every single action touching client material needed its own approval, even for a skill whose job is to work on that material.

## Decision

1. **Baseline for every agent and skill** ([AUTHORIZATION.md](../foundation/AUTHORIZATION.md) 2.0.0): Tier 1, Tier 2 and unlisted-action rules, unchanged in substance except items 2 and 3 below, plus four information classes (public, internal, confidential, client-privileged) with where each may be stored.
2. **Risk classes, per skill:** each catalog entry records `risk` (`low`, `moderate` or `high`), set by what the skill can do. Low adds nothing. Moderate adds a boundary section and a critical boundary test case before installation. High adds evaluation before unsupervised use (supervised use may be approved without it, as in decision 0006), a person reviewing each output before it is relied on, filed or sent, per-matter access to client material, and run records kept in the matter's own system. `scripts/validate.py` requires the field and checks the installation controls it can check.
3. **Client-privileged access** (Tier 2 item 9) is approved per matter and per skill, not per action. Sending the material outside its approved systems still needs approval under item 7.
4. **Lighter routines** ([OPERATING.md](../foundation/OPERATING.md) 1.1.0): Quick requests skip the full session start; decision records are written only for rule changes, Tier 2 approvals, choices later work depends on, and engagement direction; record numbers are checked across all branches before use.
5. **Precedence and review** ([foundation/README.md](../foundation/README.md)): a rule's home governs over any summary; the owner reviews the foundation yearly or when a rule changes.
6. Low-risk skills may be recorded as installed once structurally checked ([EVALUATION.md](../foundation/EVALUATION.md) 1.2.0). Every installation still needs Tier 2 approval.

## Classification of the 67 catalogued skills

By function, first pass by the agent; the owner may move any skill.

| Class | Count | Skills |
|---|---|---|
| high | 36 | every skill in the `legal` category (35), and `evidence-ingest-legal` |
| moderate | 10 | `accessibility` (live audits and keyboard runs through authenticated, user-created state), `evidence-ingest` (user PDFs that may be confidential), `incident-response` (live production, outside communications), `promptfoo-evals` (paid model calls, data to providers), `mcp-builder` (servers acting on external services), `security-audit` (may run code and probes), `greenfield-migration` and `deprecation-and-migration` (move or remove real systems and data), `sql-pro` (queries and schema changes on real databases), `skill-library` (loads uninspected third-party instructions) |
| low | 21 | all other skills: advice, planning, research, review, design, and engineering method skills. `engagement-handoff` stays low: it commits and pushes a working branch, which is Tier 1 baseline work |

After PR #48 merged on 2026-11-26, `weaver-it` and `independent-technical-auditor` joined the catalog as `moderate`, making 69 skills: 21 low, 12 moderate, 36 high.

None of the 46 moderate and high skills is recorded as installed, so nothing fails today. The controls apply when one is proposed for installation. The two skills installed for supervised use under decision 0006 (`evidence-ingest`, `evidence-ingest-legal`) remain under that decision.

## Alternatives considered

- **Apply the high-risk controls to every skill:** what the owner asked to avoid; it burdens 22 skills that only advise or plan.
- **No classes, approval per action for anything sensitive:** the earlier item 9; it made a client-document skill need approval for every step of its normal work.
- **Classify by topic (all legal is high, everything else low):** misses non-legal skills that act on real systems or spend money, hence the moderate class.

## Consequences

- Branches that add catalog entries without `risk` fail the validator once this merges. `weaver-it` and `independent-technical-auditor` (branch `claude/eloquent-shannon-awbv4y`) are proposed as `moderate`: one orchestrates external effects; the other runs code under review, and when unsure the rule takes the higher class.
- High-risk legal skills will each need a boundary section and evaluation before unsupervised installation; that work happens per skill, when the owner wants that skill installed.

- The four documents loaded every session grew from 4,386 to 5,213 words (about 840 words, mostly the two class tables in AUTHORIZATION.md). The tables replace per-action approvals and blanket evaluation, so day-to-day work is lighter even though the text is longer.

## Changes after review (PR #49, 2026-11-26)

Codex review findings, applied: `accessibility` moved from low to moderate; the moderate definition says that pushing a working branch is baseline work; a supervised high-risk installation is recorded in the catalog as `supervised_install` naming its decision, and the validator then accepts it without evaluation evidence; the boundary test case must say "boundary" in its row, so an unrelated critical case no longer satisfies the check. Classification counts above are after these changes.

## Adoption (2026-11-27)

The agent recommended, in the Claude session of 2026-11-26 to 27: "Authorization 2.0.0: adopt it. It is the model you asked for: one standard set of rules for everyone, with extra controls only on the skills that need them. The validator already enforces it. I'd record your adoption in the decision record for that standard (0015)." The owner replied: "Go". That adopts [AUTHORIZATION.md](../foundation/AUTHORIZATION.md) 2.0.0 as written and closes decision 0014, C1. It does not cover branch protection or the classification review below.

## Still open (owner)

- **Protect `main` in GitHub** (C2, B-005): an access setting only the owner can change.
- Review the classification table above.

## Evidence

- `python3 scripts/validate.py` passes; `python3 -m unittest discover -s scripts -p "test_*.py"` passes, including five new tests for risk classes (run 2026-11-26).
