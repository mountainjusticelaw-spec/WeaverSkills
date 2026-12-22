# Institutional knowledge

The firm's own record of what it has learned: lessons from engagements, incidents, evaluations, and research that are worth reusing. Separate from engagement records (which describe one engagement) and from decisions (which bind the firm).

## Layout

```
knowledge/
  README.md           this file, including the index below
  _TEMPLATE.md        lesson record template
  lessons/YYYY-MM-DD-<topic>.md
  pilots/YYYY-MM-DD-<topic>/   small usefulness pilots of skills (harness, fixtures, results);
                               not evaluation evidence under foundation/EVALUATION.md
  audits/YYYY-MM-DD-<topic>/   audits of this repository
  records/YYYY-MM-DD-<topic>.md  dated observations kept for history (for example, integration
                               checks moved out of foundation/INTEGRATIONS.md)
```

## Rules

- **Label every lesson** with its scope (general, industry, technology, or engagement-specific) and its status: `provisional` (seen once or not yet checked), `verified` (confirmed by evidence or repetition, with the evidence linked; a repeat counts only when its evidence was checked), or `superseded` (replaced; link the replacement and keep the file).
- **One experience is not a rule.** A provisional lesson becomes firm-wide guidance only through a decision record that cites the evidence.
- **Keep contrary evidence.** When a later result disagrees, add it to the lesson rather than deleting the earlier finding.
- **No confidential client material.** Describe the pattern, not the client facts.
- Before starting similar work, search here (`grep -ril <term> knowledge/`). The `institutional-learning` skill describes capture and retrieval.

## Index

| Date | Lesson | Scope | Status |
|---|---|---|---|
| 2026-12-19 | [Before changing a script's output, search every skill's text for instructions that rely on it](lessons/2026-12-19-search-skill-text-for-dependents.md) | general (skill maintenance) | provisional |
| 2026-11-28 | [A planted-defect check proves nothing until the unchanged code passes in the same harness](lessons/2026-11-28-mutation-checks-need-a-control-run.md) | general (testing) | provisional |
| 2026-11-27 | [An evaluation input must hand the executor every value its row asks the answer to state](lessons/2026-11-27-evaluation-inputs-must-supply-what-rows-require.md) | general (skill evaluation) | provisional |
| 2026-11-27 | [A record number taken on a branch is only safe if something checks it again at merge time](lessons/2026-11-27-record-numbers-collide-across-branches.md) | general (numbered records) | provisional |
| 2026-11-27 | [A skill that sends the agent to another skill adds that skill's file to its context budget](lessons/2026-11-27-named-skills-count-against-context-budget.md) | general (skills) | provisional |
| 2026-11-27 | [In a Claude Code agent definition the `tools` line is the boundary](lessons/2026-11-27-claude-code-agent-tool-lists.md) | technology (Claude Code) | provisional |
| 2026-10-31 | [Upstream skill collections can force their own use](lessons/2026-10-31-skill-collections-force-use.md) | general (skills) | provisional |
| 2026-10-31 | [Skill folder licenses can differ from the repository root](lessons/2026-10-31-per-folder-skill-licenses.md) | general (skills) | verified |
| 2026-10-31 | [Install skills flat; categories are not discovered; plugin validate is not evidence for skills](lessons/2026-10-31-skill-hosts-need-flat-layout.md) | technology (Claude Code) | verified |
| 2026-10-31 | [Headless skill runs inherit the account's connectors and the easy path; isolate both before judging a skill](lessons/2026-10-31-isolate-headless-skill-runs.md) | technology (Claude Code) | provisional |
| 2026-11-01 | [The Dropbox connector's text-file tool turns literal `\uXXXX` text into characters](lessons/2026-11-01-dropbox-text-upload-decodes-unicode-escapes.md) | technology (Dropbox connector) | verified |

## Pilots

| Date | Pilot | Result |
|---|---|---|
| 2026-10-31 | [verification-before-completion, systematic-debugging, idea-assessment](pilots/2026-10-31-three-skills/README.md) (coding transcripts and diffs added 2026-11-01) | idea-assessment useful (one labeling failure); the two process skills not activated on easy tasks, so no evidence either way. Builder judge; statuses unchanged |
| 2026-11-01 | [E6 regression and harder debugging/verification pilot](pilots/2026-11-01-e6-and-harder-pilot/README.md) | idea-assessment 0.3.0 fixed the provider-claim failure (6 of 6) but omits confidence in automatic quick takes; 27 harder coding task-runs at ceiling in every condition; 0 of 9 automatic-mode activations; explicit systematic-debugging changed the process; slash-command loading verified by probe |
