# Engagement: legal-builder-hub configuration

- **Status:** active
- **Type:** internal firm work
- **Opened:** 2026-11-24
- **Lead platform(s):** Claude
- **Current stage:** operate

## Objective

Keep a durable, reviewable copy of the owner's legal-builder-hub configuration (practice profile and install gate) in GitHub, so any session can restore it. The hub plugin only reads `~/.claude/plugins/config/claude-for-legal/legal-builder-hub/`, and that path does not survive a cloud container being reclaimed. It worked if a fresh session can restore both files in two commands and the installer then refuses every unlisted source.

## Scope

- In: `hub-profile.md` (the practice profile), `allowlist.yaml` (the gate), the decision record, restore steps.
- Out: installing, vetting, or updating any community skill (each needs its own typed "yes" per the standing rules in `hub-profile.md`); any client or matter material; changing any first-party plugin or the owner's own skills.

## Users and stakeholders

The owner, a sole-attorney Georgia firm. No other users.

## Established decisions

| Date | Decision | By | Record |
|---|---|---|---|
| 2026-11-24 | Restrictive allowlist with empty registries, publishers and connectors; firm-internal license list; per-update approval, never `--apply` | owner | [decisions/0009](../../decisions/0009-legal-builder-hub-restrictive-allowlist.md) |

## Constraints and requirements

- No credentials and no client or matter material in this folder.
- The plugin reads `allowlist.yaml`, not the profile, as its gate. If the two disagree, `allowlist.yaml` controls.
- Tests of any vetted skill use invented facts only.

## Authorization (stricter than the firm standard, if any)

This engagement follows ../../foundation/AUTHORIZATION.md. Additional restrictions:

- Any change to `allowlist.yaml` that adds a registry, publisher or connector, or sets `mode: permissive`, needs the owner to ask for that change in the same message. Approval does not carry over.
- Installing or updating a community skill follows the vetting order in `hub-profile.md`, and is also Tier 2 item 3.

## Confidential material

None is held here. This engagement never touches client files or matter facts.

## Restore into a session

The live config path is empty in every new cloud session. Restore from a checkout of this repository's `main` once this folder is merged (or from the PR branch before then). Run from the repository root. The loop copies a file only when its target is absent, so it never overwrites a live file, and it needs nothing beyond a shell:

```
D=~/.claude/plugins/config/claude-for-legal/legal-builder-hub
mkdir -p "$D"
for pair in hub-profile.md:CLAUDE.md allowlist.yaml:allowlist.yaml; do
  src=engagements/legal-builder-hub/${pair%%:*}; dst="$D/${pair##*:}"
  if [ -e "$dst" ]; then echo "EXISTS, not copied: $dst"; else cp "$src" "$dst" && echo "restored: $dst"; fi
done
grep -qx 'mode: restrictive' "$D/allowlist.yaml" && echo "mode: restrictive" || echo "MODE IS NOT RESTRICTIVE"
for k in registries publishers connectors; do grep -qx "$k: \[\]" "$D/allowlist.yaml" || echo "NOT EMPTY: $k"; done
```

If a live file already exists, `diff` it against the repository copy and ask the owner before replacing it. A live copy that differs may hold a change the owner made in that session. Never delete the live `allowlist.yaml` to reset it: with no file the installer treats the environment as permissive.

Restoring writes to `~/.claude`, which is local to that session. Say so when a session does it.

## Tasks

Statuses per ../../foundation/OPERATING.md section 4.

| ID | Task | Status | Owner | Branch | Evidence |
|---|---|---|---|---|---|
| E-001 | Restore the two files into the live plugin path in a session that will vet a skill, and confirm the installer reads them | open | claude | | Not done when this was written: nothing was written outside this repository |
| E-002 | Owner confirms or changes the agent-chosen defaults listed in decision 0009 item 5 | open | owner | claude/project-thread-83mc2e | Raised in the PR |

## Records

- Decision: [0009](../../decisions/0009-legal-builder-hub-restrictive-allowlist.md)
- Handoffs: none
- Skills built for this engagement: none

## Open questions

- Are the freshness-reminder defaults right for Georgia procedural content, or should they be tighter?
- Should new-skill notifications stay at "none" while no registry is watched?

## Closing notes

Not closed.
