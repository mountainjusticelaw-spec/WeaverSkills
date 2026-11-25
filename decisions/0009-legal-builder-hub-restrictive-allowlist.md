# 0009 — legal-builder-hub: restrictive allowlist, nothing pre-trusted, config kept in GitHub

- **Status:** accepted for items 1 to 4. Item 5 holds defaults the agent chose and the owner did not discuss; they stay proposed until the owner confirms them in review.
- **Date:** 2026-11-24 (owner's local date, America/New_York)
- **Decided by:** owner, in the project conversation, replying "Yes" on 2026-11-25 04:50 UTC to the bounded action quoted below. Items 1 to 4 also rest on the owner's earlier statements quoted under Evidence.
- **Engagement:** [legal-builder-hub](../engagements/legal-builder-hub/README.md)

Numbering: 0008 is already claimed on two unmerged branches (`engagement/law-office-agents` and `foundation/consolidate-skill-repos`), so this record uses 0009 to avoid a collision.

## Context

The legal-builder-hub plugin needs a populated practice profile and an `allowlist.yaml` before it will vet or install anything. Neither existed when this started. The plugin's shipped default allowlist is restrictive but pre-trusts the lpm-skills and lawvable registries and their publishers. The owner's standing rules for hub work say to keep the allowlist restrictive, add no registry, publisher or connector unless asked in that message, never use `--apply`, and approve each update separately. The plugin reads its configuration only from `~/.claude/plugins/config/claude-for-legal/legal-builder-hub/`, which does not survive a cloud container being reclaimed, so a durable copy has to live somewhere else.

## Decision

1. The allowlist is `mode: restrictive` with `registries`, `publishers` and `connectors` all empty. Nothing is pre-trusted, including the registries the plugin ships with.
2. Deployment context is firm-internal. The owner stated the use is personal and firm, and that WeaverLawOS is the firm and not for resale. The `licenses:` list is the personal set (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0) plus LGPL-2.1-only, LGPL-3.0-only and MPL-2.0. Unlicense is deliberately not on the list: the plugin's allowlist reference names it as a personal default but its cold-start seeding omits it, and the owner chose to leave it out when asked on a decision card (2026-11-25). Adding it needs the owner to ask. No product-embedding caveat applies. If skills are ever embedded in something shipped to others, this list is revisited first.
3. Updates: notify only, per-update approval, full diff against the pinned commit, skills-qa re-run on the new version, never `--apply`.
4. The two files are kept in this repository at `engagements/legal-builder-hub/` (`hub-profile.md` and `allowlist.yaml`) and restored into the plugin's config path by each session that needs them, per that folder's README. The repository copy is the durable record; the `~/.claude` copy is session-local.
5. Defaults the agent chose, not discussed with the owner: freshness reminders use the plugin's table (regulatory 6 months, procedural 12, stylistic 24, unknown 3); new-skill notifications are "none" because no registry is watched; Slack is recorded as not configured and untested, with no connector added; no starter pack is installed.

The approved action, as the plan posted to the owner worded it: push a branch `claude/project-thread-83mc2e` with `engagements/legal-builder-hub/` ("your profile plus a restrictive `allowlist.yaml` with empty registries, publishers and connectors") and `decisions/0008`, run the repo validator and tests, and open a PR for review, not merged. The plan said 0008; the record is numbered 0009 for the reason given at the top.

## Alternatives considered

- Permissive mode, which the plugin suggests for a solo practice. Not chosen: the owner's standing rules say to keep it restrictive.
- The plugin's shipped default allowlist (restrictive, with lpm-skills and lawvable pre-trusted). Not chosen: the owner's rules say to add no registry or publisher unless asked in that message.
- Writing the files only to `~/.claude` or `/mnt/project-files`. Not chosen: the owner asked for the files to go into GitHub, and the `~/.claude` path is lost when the container is reclaimed.

## Consequences

- Until a session restores the files, the hub config does not exist there and the installer behaves as permissive with an empty list, warning on every install. Each hub session starts by checking for the files and restoring them (task E-001).
- With every source list empty, the installer refuses every skill. The first skill the owner wants will need the owner to ask in that message for the registry and publisher to be added, in addition to the vetting order and a typed "yes".
- Reversal: change both copies, the repository files through a PR and any restored live files in `~/.claude` to match, and keep `mode: restrictive`. Never delete the live `allowlist.yaml`: with no file the installer treats the environment as permissive and only warns. Reverting the PR alone leaves a restored live copy in force. None of this affects any first-party plugin or the owner's own skills.

## Evidence

- Owner's standing rules, in the project topic: "Keep the allowlist restrictive. Do not add a registry, publisher, or connector, or switch to permissive, unless I ask in that message." "Updates: show the full diff against the pinned commit, re-run skills-qa on the new version, and get approval per update. Never use --apply."
- Owner, on a decision card, 2026-11-25 05:03 UTC: chose "Leave Unlicense out" in answer to "Add Unlicense to the allowed licenses?"
- Owner, interview answers in this conversation: deployment "Personal and Firm"; practice areas "About equal"; tooling comfort "Trying to be / trying to learn"; "I want the files to go into my GitHub"; "WeaverLawOS is my firm, not for resale".
- Plugin sources read for this record: the plugin's template profile, `skills/skill-installer/references/allowlist.md`, `references/allowlist-default.yaml`, and `skills/cold-start-interview/SKILL.md` (license seeding by deployment context, freshness defaults).
- What was checked when this was committed is in the pull request description, not here, because it is not known when this file is written.
