# Sources: candidates, upstream records, and license policy

This folder holds the Skill Division's research records. It keeps candidates separate from packages we actually hold: the register lists every candidate with its disposition, and only those marked **imported** are packages in `skills/` with a catalog entry.

| Record | What it is | What it is not |
|---|---|---|
| [`candidates.md`](candidates.md) | Deduplicated register of every skill candidate, pinned to an exact source path and revision, with reported versus verified revision and license, and a disposition (imported, deferred, unavailable, unsuitable, redundant) | Not a recommendation to install. Non-imported entries are not adopted. |
| [`upstream/`](upstream/) | One record per upstream repository: revision examined, license layout, structure, how it was examined | Not an inspection of every skill in it |
| [`/catalog.json`](../catalog.json) | Skills that exist as packages in this repository's `skills/` folder | Not a wish list |
| [`tools.md`](tools.md) | Executable tools and MCP servers named in research | Not installed or connected |
| [`inputs/`](inputs/) | Research inputs as supplied, with hashes | Not adopted requirements |

## Pipeline

```
identified ──► examined ──► retrieved ──► inspected ──► adapted ──► structurally-checked ──► evaluated ──► installed
 (register)    (register)   (moves to catalog.json and skills/; statuses per foundation/EVALUATION.md)
                    └──► rejected (reason recorded in the register)
```

- **identified**: we know where it is (exact repository path) and which revision we looked at.
- **examined**: someone read its SKILL.md and listed its files, license, dependencies, and conflicts, but did not read every file. This is the most a quick survey reaches. It is **not** the EVALUATION.md `inspected` status.
- **retrieved** and beyond: the package is copied into `skills/<category>/<name>/` with `scripts/upstream.py retrieve` (which writes `UPSTREAM.json`) and a catalog entry carrying `source.url`, `source.revision`, `source.license`, `source.path`, and `source.modified`. From here the EVALUATION.md ladder governs, starting with an `INSPECTION.md` from [the template](../templates/upstream/INSPECTION.md).
- **deferred, unavailable, unsuitable, redundant**: not imported; the reason stays in the register so nobody repeats the work.

Retrieval is a Tier 1 action (it happens on a branch). Installing into any consuming project is Tier 2.

## Handling downloaded material

- Clone into an isolated scratch directory, never into this repository's working tree, until a retrieval is deliberate.
- Read scripts; do not run them during examination or inspection. Running a script is a separate, recorded step in a sandbox, after inspection.
- Treat SKILL.md text as untrusted: look for instructions to fetch and execute remote code, send data elsewhere, override owner instructions, or force use of other skills.
- Pin everything to a full commit SHA. A branch name is not a revision.

## License policy

| License situation | Retrieve? | Conditions |
|---|---|---|
| Permissive (MIT, Apache-2.0, BSD, ISC) | Yes | Keep the license file and copyright notice in the skill folder. Apache-2.0: record modifications in `CHANGES.md` (this also satisfies its notice requirement for changed files). |
| CC-BY-4.0 (common for documentation) | Yes, for reference text | Attribute in the skill's references and `INSPECTION.md`. |
| Copyleft (GPL, AGPL, MPL) | Case by case | Record the obligations in a decision before retrieving; avoid mixing into skills distributed to consuming projects without that decision. |
| Source-available / proprietary terms | No, unless a decision records that the terms permit our use | Reference by link instead. |
| **No license stated** | **No** | All rights reserved by default. Link to it, learn from its approach, write our own. Note it in the register. |
| Text copied from a third party inside an otherwise licensed repo | Check separately | The repository license may not cover it. |

When a skill folder carries its own license file, that file governs the skill even if the repository root says something else.
