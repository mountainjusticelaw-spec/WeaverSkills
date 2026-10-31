# Lesson: Upstream skill collections can carry instructions that force their own use

- **Date:** 2026-10-31
- **Scope:** general (skill discovery)
- **Status:** provisional (one collection examined)
- **Source:** candidate examination recorded in sources/candidates.md (C-011) and sources/upstream/obra-superpowers.md

## What happened

A popular MIT-licensed skill collection installs a session-start hook that injects a skill instructing the agent to invoke skills whenever there is "even a 1% chance" one applies, before any response. Several individual skills in it also declare mandatory chains to other skills in the same collection.

## Evidence

- Verified: the hook file and the quoted instruction exist at the pinned revision (read from the shallow clone).
- Judgment: enabling the collection whole would override the owner's own instructions about proportional process.

## What to do differently

During discovery, check for hooks, plugin manifests, and "MUST use skill X" lines before considering any collection, and take individual skills without their hooks. The skill-discovery-assessment skill includes this check.

## Limits and contrary evidence

The same collection states that user instructions take precedence over its skills; in practice the force of the injected text is untested here.
