# Candidate Skills

Separate working area for newly named skills and proposed skill consolidations. Existing packages in `skills/`, historical source material, and installed copies remain unchanged by creation of this area.

## Layout

```text
candidate-skills/
  README.md
  NAMING.md
  INDEX.md
  legal/
    georgia-civil-litigation/
      README.md
```

Use `candidate-skills/<category>/<skill-identifier>/` for each candidate. Add a category only when an actual candidate needs it. Use the functional categories already established in the repository where appropriate.

## Working rules

- Apply the [naming convention](NAMING.md), and record each candidate in [INDEX.md](INDEX.md).
- Copy source material into a candidate only after identifying its origin and version. Preserve the source names, commit references, audit IDs and unresolved limitations in the candidate's provenance record.
- Distinguish a rename, a content revision and a consolidation. Do not describe a directory reservation as a packaged, evaluated or installed skill.
- Record package version, content fingerprint, verification scope and approval separately from the skill name. Retain earlier findings and evaluation results as history; a new name does not close them.
- Do not move, overwrite, delete or deprecate an existing skill merely because a candidate exists. A later promotion must reconcile dependencies and duplicate triggers and follow the repository's review and approval requirements.
- Keep all client material, credentials and operational matter records out of this area. Use synthetic examples only.

This change creates documentation and a candidate directory only. It adds no `SKILL.md`, changes no catalog, exporter or loader, and installs or enables nothing. The root catalog remains the record for packages admitted to `skills/`; this area's index is an intake register, not a parallel installation catalog.

## First candidate

[Georgia Civil Litigation](legal/georgia-civil-litigation/README.md) has a reserved folder and an intake record. Its previously discussed downloadable consolidation has not been imported by this folder-creation change.
