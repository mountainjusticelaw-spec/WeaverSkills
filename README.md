# WeaverSkills

General-purpose technology consulting, engineering, and AI skill research, building, and improvement.

This repository is the authoritative record for the firm: its governing documents, skill source, catalog, decisions, and handoffs. Which statements bind work is set by [`foundation/RULES.md`](foundation/RULES.md); this README summarizes and does not create requirements. Start with [`foundation/FOUNDATION.md`](foundation/FOUNDATION.md), then [`STATUS.md`](STATUS.md) and [`BACKLOG.md`](BACKLOG.md).

## Governance

The governing documents are in `foundation/`, in tiers; a lower tier implements a higher one and does not weaken it. Applicable law and the owner's recorded decisions rank above all of them ([`foundation/RULES.md`](foundation/RULES.md) section 6).

| Tier | Document | Governs |
|---|---|---|
| 1 Charter | [FOUNDATION.md](foundation/FOUNDATION.md) | What the firm is and how it judges |
| 2 Framework | [RULES.md](foundation/RULES.md) | Rule authority, precedence, requirement keywords, request classification, rule records, exceptions |
| 3 Policy | [AUTHORIZATION.md](foundation/AUTHORIZATION.md) | Standing authority (Tier 1), owner approval (Tier 2), information and risk classes |
| 4 Standards | [EVALUATION.md](foundation/EVALUATION.md), [STANDARDS.md](foundation/STANDARDS.md), [INTEGRATIONS.md](foundation/INTEGRATIONS.md) | Skill evidence; documentation, comments and evidence; GitHub, Dropbox, Supabase and secrets |
| 5 Procedures | [OPERATING.md](foundation/OPERATING.md), [PROTOCOLS.md](foundation/PROTOCOLS.md) | Day-to-day work; review gates for rule changes, documentation, AI-drafted changes, evidence, exceptions and releases |
| 6 Rule register | [CONTROLS.md](foundation/CONTROLS.md) | Every firm-wide control, its home, operator, evidence and enforcement |
| 7 Reference | [QUICK-REFERENCE.md](foundation/QUICK-REFERENCE.md), [GLOSSARY.md](foundation/GLOSSARY.md), [CAPABILITIES.md](foundation/CAPABILITIES.md), [register](foundation/README.md), [CHANGELOG.md](foundation/CHANGELOG.md) | Summaries, terms, services, rule homes, version history; no requirements |

Every governing document binds at all times. Agents load the charter, the policy, the operating procedures and the quick reference at session start, and read the others before the work that triggers them ([`foundation/OPERATING.md`](foundation/OPERATING.md) section 1.1).

## Layout

```
foundation/          Governing documents (see Governance above; index: foundation/README.md)
CLAUDE.md            Entry point for Claude (imports the session-start documents, names the trigger documents)
AGENTS.md            Entry point for ChatGPT/Codex (same documents and triggers as CLAUDE.md)
STATUS.md            Concise implementation status
BACKLOG.md           Prioritized firm task list
catalog.json         Skill catalog — one entry per skill package in skills/
skills/<category>/<skill>/
  SKILL.md           The skill
  references/        Supporting reference material (optional)
  scripts/           Executable helpers (optional)
  evals/             cases.md and results.json (required for "evaluated"; results.md is an optional narrative)
skills/LOADING.md    How to install selected skills into Claude Code or Codex (flat, per project)
skills/VERIFICATION.md  Per-package status evidence
sources/             Candidate register, tools register, upstream records, research inputs, license policy
imported/            Material brought in verbatim from other places; nothing here is a catalogued skill (imported/README.md)
  plugin-library/      Cold library of plugin skills, searched through the skill-library skill (licenses: LICENSES.md)
  repos/               Snapshots of three attorney-built repositories (Georgia criminal defense, Georgia civil, Agent 28)
.github/             CI workflow (validate.yml) and Dependabot configuration
.claude/agents/      Claude Code agent definitions for Weaver IT; adapters that read skills/engineering/weaver-it (decision 0020)
templates/skill/     Starting point for a new skill
templates/upstream/  Inspection and adaptation records for retrieved skills
engagements/         Per-engagement records; start from engagements/_TEMPLATE/
decisions/           Numbered decision records
handoffs/            Handoff records between agents and sessions
knowledge/           Lessons learned, labeled by scope and status
scripts/             Repository tooling: validate.py, upstream.py (pinned retrieval and diff),
                     export_skills.py (flat export for skill hosts), tests
```

## Checks

```bash
python3 -m pip install -r scripts/requirements.txt   # PyYAML, once
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p "test_*.py"
```

Run both before every commit ([`foundation/OPERATING.md`](foundation/OPERATING.md) section 5).

**What the repository configures.** [`.github/workflows/validate.yml`](.github/workflows/validate.yml) defines CI
jobs that run on every pull request and on pushes to `main`: the two checks above, a flat export of every catalog
skill, the package test suites the workflow lists (some with and without OCR tools), and the tests and structural
checks of the code carried in `imported/repos/`. The workflow file is the authority for which suites run. These checks
test structure and behavior; they do not verify any legal proposition.

**What it does not enforce.** A workflow file does not block a merge. Blocking merges that fail CI, requiring review,
and preventing direct or force pushes to `main` are repository settings administered on GitHub, outside the source
tree; whether they are enabled is recorded in [`STATUS.md`](STATUS.md), not assumed from this file.

## Use skills in a project

Hosts find skills only as direct child folders of a skills directory, so the category layout cannot
be pointed at directly. List and stage selected skills flat:

```bash
python3 scripts/export_skills.py --list
python3 scripts/export_skills.py --out "$(mktemp -d)/skills" --skill systematic-debugging --skill test-driven-development
```

Staging is a local copy. Installing into a consuming project is Tier 2 and needs the owner's approval;
the tool refuses host skills folders (any path with a `.claude`, `.agents`, `.codex` or `.cursor` component,
and `/etc/codex/skills`) unless it is given `--approval-ref decisions/NNNN-topic.md` and `--project NAME`. In
its header the record must have Status `accepted`, say the owner decided it, and carry
`- **Install approval:** project=NAME; root=FOLDER; skills=a, b` (`scope=user` instead of `root=` for a folder
every project on the machine loads), and it must be identical on `main`, which the tool fetches from this
repository's GitHub remote first. Even then it takes only individual `--skill` selections from a clean git
checkout. These checks show a record was merged, not who merged it. Details, host behavior, and the
confirmation steps are in [skills/LOADING.md](skills/LOADING.md).

## Start a new skill

```bash
mkdir -p skills/<category>
cp -r templates/skill skills/<category>/<skill-name>
# edit skills/<category>/<skill-name>/SKILL.md (name must equal <skill-name>)
# add the catalog.json entry, then:
python3 scripts/validate.py
```

The `skill-creation-improvement` skill describes the full method, and `skill-discovery-assessment` covers checking for an existing skill first.

## Import an upstream skill

```bash
# clone the upstream repository somewhere outside this repo, then:
python3 scripts/upstream.py retrieve --clone <clone> --repo <url> --revision <sha> \
    --path <path/in/upstream> --dest skills/<category>/<name> --license-from <license path>
# read every file, write INSPECTION.md (templates/upstream/), adapt only where necessary,
# record each change in CHANGES.md, add the catalog entry (source.modified if changed), then:
python3 scripts/upstream.py diff --clone <clone> --dest skills/<category>/<name>
python3 scripts/validate.py
```

To use skills in a project, see [skills/LOADING.md](skills/LOADING.md).
