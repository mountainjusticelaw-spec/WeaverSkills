# Institutional knowledge

The firm's own record of what it has learned: lessons from engagements, incidents, evaluations, and research that are worth reusing. Separate from engagement records (which describe one engagement) and from decisions (which bind the firm).

## Layout

```
knowledge/
  README.md           this file, including the index below
  _TEMPLATE.md        lesson record template
  lessons/YYYY-MM-DD-<topic>.md
```

## Rules

- **Label every lesson** with its scope (general, industry, technology, or engagement-specific) and its status: `provisional` (seen once or not yet checked), `verified` (confirmed by evidence or repetition, with the evidence linked), or `superseded` (replaced; link the replacement and keep the file).
- **One experience is not a rule.** A provisional lesson becomes firm-wide guidance only through a decision record that cites the evidence.
- **Keep contrary evidence.** When a later result disagrees, add it to the lesson rather than deleting the earlier finding.
- **No confidential client material.** Describe the pattern, not the client facts.
- Before starting similar work, search here (`grep -ril <term> knowledge/`). The `institutional-learning` skill describes capture and retrieval.

## Index

| Date | Lesson | Scope | Status |
|---|---|---|---|
| 2026-10-31 | [Upstream skill collections can force their own use](lessons/2026-10-31-skill-collections-force-use.md) | general (skills) | provisional |
| 2026-10-31 | [Skill folder licenses can differ from the repository root](lessons/2026-10-31-per-folder-skill-licenses.md) | general (skills) | verified |
| 2026-10-31 | [Install skills flat; categories are not discovered; plugin validate is not evidence for skills](lessons/2026-10-31-skill-hosts-need-flat-layout.md) | technology (Claude Code) | verified |
