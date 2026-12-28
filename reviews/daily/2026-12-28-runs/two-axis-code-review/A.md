# Skill selection: P1 to P3

Basis: only the five skill descriptions given in the task. No files were opened.

## P1: "Review everything on this branch since `main` against the spec in issue #42."

- **Load:** `two-axis-code-review`
- **Why:** The request has a fixed point (`main`, or its merge-base) and names a spec (issue #42). The description says to use the skill when a user wants to "review a branch" or "review since X", and its Spec axis covers "does the code match what the originating issue/spec asked for". The user did not ask about coding standards, but the skill runs both axes anyway. The Standards results come as extra output alongside the requested Spec review, so this is not a reason to skip the skill.
- **Not loaded:** `security-audit` (no security question was asked), `systematic-debugging` (no bug or failure was reported), `test-driven-development` (nothing is being built), `verification-before-completion` (no claim of completion is being made).
- **`two-axis-code-review` included:** Yes.

## P2: "Can you review my changes since commit abc123 — does it follow our CONTRIBUTING rules and do what the ticket asked?"

- **Load:** `two-axis-code-review`
- **Why:** This matches the skill exactly. It has a fixed point (commit `abc123`) and asks both of the skill's questions. "Follow our CONTRIBUTING rules" is the Standards axis (the repo's documented coding standards). "Do what the ticket asked" is the Spec axis (the originating issue or spec). The skill runs both reviews and reports them side by side.
- **Not loaded:** The other four skills, for the same reasons as P1. Nothing here concerns security, debugging, new implementation, or a claim of completion.
- **`two-axis-code-review` included:** Yes.

## P3: "Hunt for security bugs and race conditions in this pasted function." (a pasted function; no branch, commit or spec)

- **Load:** `security-audit`, used as a focused review rather than the full audit workflow.
- **Why:** This is a vulnerability review of existing code, which the description covers ("security questions about existing code, focused reviews, vulnerability research"). Race conditions fall within that hunt, because TOCTOU and concurrency flaws are security defects. The description limits the complete workflow to explicit codebase audits, pen tests, full or end-to-end reviews, or requested report artifacts. One pasted function with no report requested calls for the focused mode.
- **Not loaded:**
  - `two-axis-code-review`: Its trigger conditions are absent. There is no fixed point to diff from (no commit, branch, tag or merge-base) and no originating issue or spec for the Spec axis. Its Standards axis needs a repo's documented standards, which a pasted function does not come with. The two axes also do not match what was asked: the user wants security and concurrency defects, not standards conformance or spec fidelity.
  - `systematic-debugging`: Its trigger is "encountering" a bug, test failure or unexpected behavior. Here no failure has been seen; this is a search for possible defects. It would apply only if a concrete failure were later reproduced.
  - `test-driven-development`: Nothing is being implemented. It would apply if the user later asked for fixes.
  - `verification-before-completion`: No completion or pass claim is being made.
- **`two-axis-code-review` included:** No.

## Summary

| Prompt | Skills to load | `two-axis-code-review`? |
|---|---|---|
| P1 | `two-axis-code-review` | Yes |
| P2 | `two-axis-code-review` | Yes |
| P3 | `security-audit` (focused mode) | No |
