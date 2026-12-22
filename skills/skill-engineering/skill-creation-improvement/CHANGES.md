# Version history — skill-creation-improvement

Firm original. This file records changes between versions and why. It is a firm record and is not part of the evaluation fingerprint.

## 0.2.2 (2026-12-20, daily review)

- **SKILL.md, Create step 4:** write the package as text the model reads; leave out `allowed-tools`, `hooks` and load-time `` !`command` `` lines unless the owner has a recorded reason, and if one is needed set risk class at least moderate and name it in the boundary section. The 2026-12-19 review found that Claude Code acts on these without asking (pre-approved tools, commands on events, shell commands run when the skill loads), and 121 `SKILL.md` files under `imported/` declare `allowed-tools`; the authoring skill still called `allowed-tools` "experimental" and said nothing about the others.
- **references/authoring-guide.md:** the `allowed-tools` row says what the field does; a paragraph names the other Claude Code fields that the firm validator rejects and the load-time command syntax; the skill-creator source note is re-checked (public `HEAD` `c82f95b`, skill-creator unchanged since 2026-04-20 and still on `evals/evals.json`) and warns that its trigger tester writes into the nearest `.claude/commands/` and its viewer stops whatever process holds its port (BACKLOG B-007).
- **evals/cases.md:** new critical case E7 (request to add a wide tool grant and a load-time command).
- **Verification of this change:** structural checks only (`scripts/validate.py`, repository unit tests). No eval case has been run on any version.

## 0.2.1 (2026-12-10, skill audit fixes)

- **SKILL.md, Create step 4:** set the catalog entry's `risk` class by what the skill can do (higher class when unsure), and for moderate or high skills add the boundary section and critical "boundary" edge case that `foundation/AUTHORIZATION.md` section 5 requires before installation. The validator rejects an entry without `risk`, and the skill gave no guidance (audit finding SCI-1).
- **SKILL.md, Improve step 6:** re-check the risk class when what the skill can do changes (AUTHORIZATION.md section 5; audit finding SCI-1).
- **evals/cases.md, case T2:** expected behavior now follows Improve step 5: the version level is chosen per step 5 and stated, and any prior evaluated status lapses because SKILL.md changed. T2 said "patch or minor" and "lapses if behavior changed materially", which contradicted step 5 and the fingerprint rule (audit finding SCI-2).
- **Verification of this change:** structural checks only (`scripts/validate.py`, repository unit tests). No eval case has been run. Version number is set by the lead when the change is committed.

## 0.2.0 (2026-11-20)

- **SKILL.md, Create step 5 (Evaluate):** runs are recorded in a machine-checkable form with a content fingerprint and the judge's relationship to the skill; in WeaverSkills that is `evals/results.json`, which the validator checks, with `evals/results.md` as narrative only. Version 0.1.0 still told the agent to record runs in `evals/results.md`, which the firm's evaluation standard (EVALUATION.md 1.1.0) says is not evidence on its own, so following the skill could not produce an `evaluated` status.
- **SKILL.md, Improve step 5 (Version):** any change to fingerprinted content (instructions, supporting files, cases) makes earlier runs stale, not only "material" changes; change logs, provenance records, and result files are outside the fingerprint and do not reset status (narrowed after Codex's review of PR #31, which noted the first wording reset status for any file); change log named.
- **SKILL.md, Create step 3:** case ID format (`A`, `T`, `E` plus a number; `yes` in the last column for critical cases), which the validator expects.
- **SKILL.md, Inputs:** keep client material out of the package (critical case E4 expected this; the instructions did not mention confidentiality).
- **SKILL.md, Create step 2:** credentials rule (critical case E3 expected this; nothing in the instructions covered it): the requirement goes in the body always and in `compatibility` unless the target installer rejects that field. (The first draft called `compatibility` both optional and required in one sentence; corrected after Cursor Bugbot's review of PR #31, and E3 now states the same rule.)
- **SKILL.md, Create step 4:** tests for bundled scripts and a hidden-text check on the package itself. While this review was writing a test file, escape sequences became literal invisible characters in the file without being visible in the editor; the new check caught them.
- **SKILL.md, Quality bar:** status matches evidence for the current version and content; no client material or credential in the package.
- **references/evaluation-guide.md:** ID format; fingerprint; the `results.json` fields and validator step; stale runs are history, not evidence.
- **references/authoring-guide.md:** the single-line frontmatter rule is labeled as the WeaverSkills validator's rule (the specification allows a multi-line `metadata` map; B-016); installer strictness noted; the Agent Skills specification re-checked at `83021e2` (frontmatter unchanged); Anthropic skill-creator's newer per-case folder layout noted, with the public repository at `e4bb5d9` still on `evals/evals.json` (open question under B-007).
- **evals/cases.md:** new critical cases E5 (status after a change) and E6 (machine-checkable run record).
- **Why:** the 2026-11-20 daily review (`reviews/daily/2026-11-20.md` in the WeaverSkills repository). Partial progress on BACKLOG B-040: the evaluation guide now states what matters outside the repository.
- **Verification of this change:** structural checks only (`scripts/validate.py`, repository unit tests). No model calls were made; no eval case has been run on 0.2.0. Behavioral effect not established.

## 0.1.0 (2026-10-31)

First version.
