# WeaverSkills

General-purpose technology consulting, engineering, and AI skill research, building, and improvement.

This repository is the authoritative system of record for the firm's incorporated foundation, skill packages, catalog, decision records, and handoffs. Policy authority, designated Rule Home precedence, and incorporation-versus-adoption boundaries are governed by [`foundation/RULES.md`](foundation/RULES.md); README overviews, examples, and code comments do not establish policy independently. Start with [`foundation/FOUNDATION.md`](foundation/FOUNDATION.md), then [`STATUS.md`](STATUS.md) and [`BACKLOG.md`](BACKLOG.md).

Normative governance controls, documentation and comment invariants, and standard operating protocols live in [`foundation/RULES.md`](foundation/RULES.md), [`foundation/STANDARDS.md`](foundation/STANDARDS.md), and [`foundation/PROTOCOLS.md`](foundation/PROTOCOLS.md). Those documents govern how stakeholder requests, AI-authored text, code comments, verification claims, Tier 1 exceptions, and release dispositions are translated into auditable controls.

## Layout

```
foundation/          Firm foundation and standards
  FOUNDATION.md        identity, approach, repository rules
  AUTHORIZATION.md     what needs owner approval
  EVALUATION.md        skill status ladder and evaluation bar
  OPERATING.md         day-to-day method: sessions, tasks, handoffs, cross-platform work
  RULES.md             policy authority, Rule Home precedence, control schema, and exceptions
  STANDARDS.md         documentation, comment invariants, evidentiary hygiene, and AI output
  PROTOCOLS.md         request, review, evidence, exception, and release protocols
  CAPABILITIES.md      purpose and capability map
  INTEGRATIONS.md      GitHub, Dropbox, Supabase requirements and observed state
CLAUDE.md            Entry point for Claude (imports the core foundation and triggers control standards)
AGENTS.md            Entry point for ChatGPT/Codex (points to the same foundation and control standards)
STATUS.md            Concise implementation status
BACKLOG.md           Prioritized firm task list
catalog.json         Skill catalog — one entry per skill package in skills/
skills/<category>/<skill>/
  SKILL.md           The skill
  references/        Supporting reference material (optional)
  scripts/           Executable helpers (optional)
  evals/             cases.md and results.json (required for "evaluated"; results.md optional)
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

`.github/workflows/validate.yml` is configured to run on pull requests and pushes to `main`. Workflow configuration alone does not establish merge enforcement; GitHub branch protection or rulesets must separately enforce required status checks and reviews (`foundation/INTEGRATIONS.md`). In CI, the workflow runs repository validation and tooling tests, exports every catalog skill flat into a temporary staging folder, executes the wired skill and kernel-remediation test suites (including `evidence-ingest` with and without OCR tools), and runs the structural and unit checks for `imported/repos/`. Those checks verify package structure and deterministic script behavior; they do not verify legal propositions or model behavior.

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
