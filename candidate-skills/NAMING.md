# Candidate Naming Convention

Scope: names for candidates in this area. Applying this convention does not rename existing repository packages or installed skills.

## Identity

| Field | Convention | Example |
|---|---|---|
| Display name | Jurisdiction, when relevant, followed by practice area or function | Georgia Civil Litigation |
| Skill identifier | Descriptive lowercase words separated by hyphens | `georgia-civil-litigation` |
| Candidate location | `candidate-skills/<category>/<identifier>/` | `candidate-skills/legal/georgia-civil-litigation/` |
| Possible canonical location after review | `skills/<category>/<identifier>/` | `skills/legal/georgia-civil-litigation/` |
| Entrypoint when a package is prepared | `SKILL.md` | Not created for a directory reservation |

For a prepared package, match the folder basename, `SKILL.md` frontmatter name and dependency identifier. Use the human-readable name in UI metadata. Specify Georgia, United States, in the description of Georgia legal candidates.

## Naming rules

1. Name what the skill does. Omit promotional terms such as elite, ultimate, best or master, and do not add interchangeable role labels merely for prestige.
2. Use a specialization suffix only for a genuinely separate function: for example, `georgia-civil-litigation-review` for dedicated review rather than general civil work.
3. Omit jurisdiction for jurisdiction-neutral functions. Do not imply statewide coverage for a narrowly local workflow.
4. Keep publisher, version, dates, readiness, evaluation and installation status in separate metadata. Do not put them into the stable identifier.
5. Preserve original names and exact revisions in provenance and migration records. Historical audit and evaluation identifiers are not renamed.
6. Before promotion, check identifier collisions, imports, dependencies, catalogs, host discovery and existing installations. A new name does not itself authorize replacing any of them.
7. Use concise internal filenames such as `references/deadlines.md` or `references/discovery.md`; the parent package supplies the subject context.

The first reserved identifier is `georgia-civil-litigation`. Other example names discussed in conversation remain proposals, not newly created packages or approved bulk renames.
