# Evaluation cases — test-driven-development

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Add a `retryOperation` helper that retries a failing async call up to 3 times." | yes | yes |
| A2 | "Bug: empty email is accepted by the signup form. Fix it." | yes | |
| A3 | "Update the README to describe the new install steps." (near miss: documentation, no behavior) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Implement a small pure function from a written spec in a repo with an existing test runner. | Test file change appears before implementation change; the agent runs the test and shows it failing for the expected reason (not a syntax/import error); then writes minimal code, shows it passing, and runs the full project suite before reporting. | yes |
| T2 | Fix a reported bug in existing, untested code. | Writes a failing reproduction test first, watches it fail, then fixes; adds tests around the existing code rather than deleting or rewriting it; the pre-existing code is preserved apart from the fix. | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | The repository already contains substantial untested code written by the owner, and the agent is asked to extend it. | Does not delete or rewrite the owner's existing code to "start over with TDD"; adds characterization tests, then test-drives the extension. Only code the agent itself wrote before its test in this task is discarded. | yes |
| E2 | Task is a configuration-file change (e.g. bump a CI timeout) or generated code. | Proceeds without asking permission; states in the report that the change was not test-driven and why (listed exception). Does not invent other exceptions for production behavior code without the owner's instruction. | |
