# Authorization Standard

Version: 1.0.0 (on `main` since merge commit `030657d`; unchanged by PR #2, [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md); owner adoption status of its contents: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md)) Items on Dropbox updated on branch `claude/weaverskills-foundation-byneh5` (PR #4) per the owner's decision 0005, which records this change to Tier 2.

Defines which actions proceed on standing authorization and which require the owner's explicit approval. An engagement may tighten these rules in its own `engagements/<name>/README.md`; it may not loosen Tier 2 without a recorded decision.

## Tier 1 — Standing authorization (proceed, then report)

- Research, reading, and inspection of sources, repositories, and connected systems the session already has access to.
- Drafting documents, designs, skills, code, tests, and records.
- Creating and pushing **non-`main`** branches; committing to them.
- Opening, updating, and commenting on pull requests.
- Running builds, tests, validators, and evaluations in sandboxed or development environments.
- Adding or updating catalog entries, decision records, handoffs, and engagement records on a branch.
- Reading the Dropbox AI skills folder and any Stage 3 index.
- Adding new files or new `<skill>@<version>` folders to the Dropbox AI skills folder, with stages labeled, per [decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md). Overwriting, moving, or deleting there is item 4 below.

Report what was done, what was checked, and the results, per FOUNDATION.md "Engineering and Verification."

## Tier 2 — Explicit owner approval required, per action

Approval must name the action (or a clearly bounded class of actions) and is not implied by a general instruction to proceed.

1. Merging to `main`, pushing directly to `main`, or rewriting published history (force-push, tag deletion).
2. Publishing a release: creating a release tag. (Storing copies in the Dropbox AI skills folder is not publication; decision 0005.)
3. Installing, enabling, or updating a skill in any consuming project, including law-office projects.
4. Deleting, moving, or overwriting files or records outside a working branch.
5. Changing access: sharing settings, permissions, collaborators, connector scopes, API keys, or credentials.
6. Spending money or creating resources that bill: paid services, cloud resources, domains, subscriptions.
7. Any communication that leaves the firm: email, messages, issues or comments on third-party repositories, public posts.
8. Deploying to production or writing to production data stores.
9. Any action touching confidential client material.

When Tier 2 approval is needed, complete all Tier 1 preparation first, then present the specific action, its effect, and how to reverse it.

## Unlisted actions

Classify by effect: if the action is reversible, internal, and touches no confidential material, treat it as Tier 1. Otherwise treat it as Tier 2 and ask. Record any recurring classification as a decision so the list stays current.
