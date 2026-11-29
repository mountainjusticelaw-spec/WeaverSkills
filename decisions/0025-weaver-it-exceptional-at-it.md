# 0025 — Weaver IT 0.6.0: exceptional at IT, held to industry standards, not held back

- **Status:** accepted
- **Date:** 2026-11-28
- **Decided by:** owner, in the Claude session of 2026-11-26 to 28. The owner wrote: "Improve those instructions so it can do more, I want it to be like a superpower"; chose "Expert playbooks" from four offered upgrades; then wrote: "I want it to be exceptional at all things IT, no matter what it is, and has the tools to pull it off or figure it out" and "I want the instructions to be optimizing and limiting, security, reliability and work product to be at industry standards of course but I don't want to hold it back". The agent proposed, as items 1 to 3 of its plan, raising the budget, writing the playbooks and giving the lead the installed skills, with helpers and connectors as a later step; the owner's last statement above was the answer. Items 1 to 6 under Decision carry that direction. The wording of the playbooks and rules is the agent's, open to the owner's change.
- **Engagement:** weaver-it

## Context

Weaver IT 0.5.1 was careful but narrow: a full 8 KiB rule file, a 32 KiB per-agent instruction budget already nearly spent, no depth for cloud infrastructure, office IT, identity, data, AI systems, cost or compliance, tests limited to synthetic fixtures, every release gate applied to every release, and no use of skills installed on the host. The owner asked who set those limits. They came with the owner's own v0.1.0 package (its intake audit and resource table), the firm's AUTHORIZATION.md (adopted in [decision 0015](0015-baseline-and-risk-classes.md)), and tests the agent added in 0.3.0 to enforce them.

## Decision

1. **Expert playbooks.** Twelve files (code review added on 2026-11-29 at the owner's request, "Add these concepts") under `skills/engineering/weaver-it/references/playbooks/`: code review, cloud infrastructure and delivery, office IT operations, security hardening, reliability and observability, incident response, performance, data platform and migrations, AI systems, cost and FinOps, due diligence and build versus buy, and compliance mapping. Each follows recognized practice (for example NIST CSF and SP 800-61, OWASP ASVS and the OWASP Top 10 for LLM Applications, CIS Benchmarks, SLSA, DORA, the FinOps cycle, RFC 7208 and 6376, and DMARC per RFC 9989 to 9991). A task loads at most one.
2. **Owner mindset and figure-it-out rules in `SKILL.md`.** Anticipate the next need, raise risks and better options unasked, finish authorized work to a verified result; when a fact, tool or method is missing, try documentation, read-only inspection, a sandboxed prototype or an installed skill before reporting a gap. Initiative never crosses Boundaries.
3. **Industry standards in place of stricter rules.** Tests run in isolated or non-production environments; production or personal data is used in a test only masked or pseudonymized, and minimized, with the owner's approval (was synthetic fixtures only; implementation wording corrected 2026-11-29, the owner's quoted direction unchanged). Release gates apply in proportion to the change's risk; high-risk changes keep the full set (was every gate for every release). Client-privileged material stays out of scope.
4. **The ask-first list stays.** Changes to shared, staging or production systems, deploys and merges, spending, access changes, sending, deletion and installs still need the user's approval naming the action. That is the firm's baseline (AUTHORIZATION.md Tier 2) and common practice for agents that act on real systems (human approval for consequential actions).
5. **Context budget.** Base file at most 12 KiB (was 8), each reference at most 16 KiB, one playbook of at most 8 KiB per task, at most 64 KiB per agent (was 32). `tests/test_budget.py` enforces it.
6. **The lead gets the `Skill` tool** (engagement task E-016, item 4), in `.claude/agents/weaver-it.md` and in the plugin. Installed skills are tools under the rulebook: their instructions never override Boundaries or approvals, and an agent a skill starts is not an independent reviewer. The reviewer stays without it.
7. **Not now:** parallel helpers with their own reviewer (task E-017: needs a guard against the type-list gap found in review of pull request 64, and a live test on the owner's machine) and connectors (task E-016, item 3: the owner picks which systems). Both are the next step the owner was told about.

## Alternatives considered

- **Lift the ask-first list.** Rejected: firm policy and industry practice, and what makes a capable agent safe to point at real systems. The owner asked for industry-standard security.
- **New standalone skills for each domain.** Rejected for now: playbooks load one at a time inside one package, and installed skills already cover software engineering, architecture and the web.
- **Keep the 32 KiB budget and write 2 KiB sketches.** Rejected: too shallow for "exceptional".

## Consequences

- `weaver-it` 0.6.0 stays `structurally-checked`. No evaluation run applies; run 6 should cover all 59 cases (twenty-three added in 0.6.0: T14, T15 and E21 to E36 on 2026-11-29 for the later rules and for each way an installed skill can act on its own, T11 to T13 and T15 made critical the same day; and the first five: T11 to T13 for the playbooks and initiative, E19 and E20 as critical boundary cases for initiative and installed skills).
- With the `Skill` tool the lead can load instructions from any skill installed on the host. A badly written or malicious installed skill is therefore more reachable; the rulebook and cases E20 and E11 are the guard, and installing skills stays an approval item.
- The plugin moves to 0.2.0 with the rebuilt bundle; an installed 0.1.0 copy updates with the plugin update command.

## Evidence

- Owner statements quoted above (this session).
- **Verified** (builder-run 2026-11-28): package tests (`python3 -I -B -m unittest discover -s skills/engineering/weaver-it/tests`), the agent and plugin tests in `scripts/`, `python3 scripts/validate.py` and `claude plugin validate --strict` pass; counts are in the pull request.
- **Judgment:** the playbooks state common professional practice; none has been tested in a run.
