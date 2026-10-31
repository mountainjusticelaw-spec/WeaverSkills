# Candidate examination checklist

Work in an isolated scratch directory. Read; do not execute.

## Identity
- [ ] Repository URL, folder path, full commit SHA, commit date
- [ ] Repository status (active, archived, deprecated, moved) from its README

## Contents
- [ ] File list with sizes
- [ ] `SKILL.md` frontmatter: name, description, other fields; does name match folder?
- [ ] Which files were read fully, partly, not at all

## License
- [ ] Per-folder license file? Exact name and copyright line
- [ ] Root license, and whether it covers this folder
- [ ] Third-party text embedded in the package (copied docs, vendored code)

## Dependencies and environment
- [ ] Languages, packages (and declared versions), binaries
- [ ] Network calls (hosts, purpose), telemetry, remote assets
- [ ] Credentials or API keys and how the skill expects them to be supplied
- [ ] Platform-specific tools or metadata (for example Codex `agents/openai.yaml`)

## Behavior risks (quote each)
- [ ] Forced or mandatory use of skills, collections, or workflows
- [ ] Hooks or plugin manifests that inject content or run on events
- [ ] Instructions to install, publish, push, message, or spend without approval
- [ ] Instructions to run code before reading it, or to pipe downloads into a shell
- [ ] Instructions to override user or project instructions
- [ ] Destructive instructions (delete, force-push, overwrite)

## Fit
- [ ] Does it solve the stated need?
- [ ] Platform portability (Claude, Codex, both)
- [ ] Quality of trigger description; presence of tests or evaluations
- [ ] Maintenance signals

## Decision
- [ ] Adopt / adapt / reference only / build original / reject, with reasons
