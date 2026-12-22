# Repository, merge and release checks

Read this file when the target is in a Git repository, or when the audit covers a merge or release. The rules in [SKILL.md](../SKILL.md) govern every check here.

## Pins and identity

- Pin the commit the user names. Otherwise verify the repository's identity, resolve its default branch from authoritative metadata, not from the current checkout, and pin its head. Record the full commit and any tree identifier you can get, how fresh the metadata is, and the limits on source access.
- Before attributing an observation to the pinned commit, compare the critical files you inspected or ran with the pinned blobs, computing the Git blob hashes yourself. Keep three things apart: identifiers the host reports, hashes you computed, and verified correspondence of the bytes you read. Allow for export omissions, checkout transformations, generated content, submodules, external objects and links. When you cannot compare, narrow the claim: a reported commit or one matching blob does not verify the whole tree.
- Commit and tree hashes the host reports are Source Verified, unless you rebuild the full object graph.
- If the head moves during the audit, report the new head and stay on one commit: the one selected, unless the user authorizes a new scope. A reading from the other commit carries forward only for a file whose blob hash is identical at both, labelled carried forward. Re-read every other file on the pinned commit.
- Recheck the identity of the relevant files at the end. Report object identity, branch movement and working-tree changes separately.

## Reading without writing

- To inspect another commit, use pinned reads, a separate clone or an exported copy. Never use `git worktree`, a checkout, or anything else that writes to the audited repository's working tree or `.git` metadata.
- Run git on the audited repository with `git --no-optional-locks` (or `GIT_OPTIONAL_LOCKS=0`), fetch only in the separate clone, and avoid repository hooks, filters and external diff programs.
- A clone or export does not authorize running the target's code. The containment rule in Boundaries still applies.

## Merge and release controls

- Verify whether tests and reviews are technically enforced before merge: branch protection or rulesets, required status checks, required reviews, and limits on bypasses and direct pushes. Confirmed absence of enforceable controls is a High finding. Settings you could not read are a gap, not a finding and not a pass.
- Tell declared settings, observed enforcement and metadata you could not read apart. When protection settings, rulesets or check runs cannot be retrieved, record that gap; never infer enforcement.
- Check that identifiers, skills and policy documents agree with their authoritative sources.
- Signed commits, signed tags or release attestations are preferred for high-consequence artifacts. An unsigned foundation commit is Low; no attestation path before a production release is a gap. Where they exist, verify the links between source commit, build, artifact and deployment environment. A signature does not establish behavior.
- Workflow definitions, commit associations and artifact identities you retrieved are Source Verified. Test outcomes, pass counts and evaluation conclusions that CI or another reviewer reports are Developer Reported until you re-execute them, even when the source tree is hash-matched; your reruns are Independently Measured. For each test gate, CI run or evaluation you cite, say whether you re-executed it or only checked its metadata.
