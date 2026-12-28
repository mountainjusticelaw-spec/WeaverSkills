# Spec conformance and evaluation-harness scan, 2026-12-22

Read-only research for WeaverSkills. Nothing in `<repository>/` was changed. All work ran in a detached scratch worktree of `origin/main` at `b5345c53033081e292a08cfbaeaf9664325ed3f6` (removed at the end) and in virtual environments under `<session scratch, not kept>/specscan/`. No model API calls, keys, pushes, issues or comments. Evidence labels follow `foundation/OPERATING.md` section 9.

Not repeated (already surveyed): sqs-skills, skillci, OpenSkillEval, promptfoo, Dawes-Institute benchmark, RewardAudit, auto-bench-audit.

---

## 1. Spec conformance

### 1.1 Sources

| Item | Repo / file | Commit | License | Status |
|---|---|---|---|---|
| Agent Skills specification | `agentskills/agentskills` `docs/specification.mdx` | `83021e2be457a9b6679148719c1f6074f0ad975e` (2026-11-04, "AAIF Donation: Add governance and maintainers") | Root Apache-2.0; `docs/LICENSE` CC-BY-4.0 | **Verified:** `git diff 69ef37e9..HEAD -- docs/specification.mdx skills-ref` is empty, so the spec text and reference validator are unchanged since the revision the firm recorded in `sources/upstream/agentskills-specification.md`. Only governance files changed (repo donated to AAIF). |
| Reference validator `skills-ref` 0.1.0 | same repo, `skills-ref/` | same | Apache-2.0 | README: "intended for demonstration purposes only". Deps: click, strictyaml 1.7.3 |
| Anthropic `quick_validate.py` | `anthropics/skills` `skills/skill-creator/scripts/quick_validate.py` | `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04) | Apache-2.0 (folder `LICENSE.txt`) | Read in full; run (below) |

### 1.2 Runs (Verified: executed)

```
python3 -m venv specscan/venv && venv/bin/pip install src/agentskills__agentskills/skills-ref pytest pyyaml
venv/bin/python -m pytest -q skills-ref/tests          # 40 passed (validator's own self-test)
for d in skills/*/*/; do venv/bin/skills-ref validate "$d"; done
for d in skills/*/*/; do venv/bin/python -I quick_validate.py "$d"; done
```

| Validator | Skill folders | Pass | Fail |
|---|---|---|---|
| `skills-ref validate` | 74 | **74** | 0 |
| Anthropic `quick_validate.py` | 74 | **74** | 0 |
| `skills-ref validate templates/skill` | 1 | 0 | 1: `Directory name 'skill' must match skill name 'skill-name'` — **deliberate firm convention** (template placeholder; not catalogued) |

No failure types exist for the 74 catalogued skills, so there are **no real spec defects** found by the reference validator.

Context run (not firm skills): `skills-ref` over the 1,005 `SKILL.md` files in `imported/plugin-library/` (cold-storage verbatim copies, decision 0008): 524 pass, 481 fail. Failure types: 437 unexpected frontmatter fields (top: `argument-hint` 231, `version` 81, `triggers` 77, `department` 66, `disable-model-invocation` 33), 86 directory/name mismatch, 11 missing `name`, 6 description > 1024, 2 strictyaml rejections of valid YAML flow mappings (`{...}`), 1 missing frontmatter. These are upstream packages kept verbatim; listed only to show the validator's behaviour on non-conforming input.

### 1.3 Differential test: firm validator vs `skills-ref` (Verified: 13 synthetic fixtures run through `scripts/validate.py:check_skill_md` from the scratch worktree and through `skills_ref.validate`)

| Fixture | Firm `check_skill_md` | `skills-ref` | Spec says | Classification |
|---|---|---|---|---|
| description `"   "` (whitespace only) | **pass** | fail ("must be a non-empty string") | 1-1024 chars, non-empty | **Firm gap** (minor; none of the 74 affected) |
| `compatibility: ""` | fail | **pass** | 1-500 if provided | skills-ref limitation |
| `name: bad--name` | pass in `check_skill_md`; **caught** by the catalog `SLUG` regex `^[a-z0-9]+(?:-[a-z0-9]+)*$` | fail | no `--` | No gap in the full validator |
| `name: unicode-ñame` | caught by catalog `SLUG` | **pass** (uses `str.isalnum`) | "a-z, 0-9" | skills-ref looser than spec text |
| `metadata: {version: 1}` (block form) | fail (string-to-string) | **pass** (coerces to str) | string→string map | skills-ref limitation; firm stricter |
| `metadata: {author: x}` (flow mapping) | pass | **fail** ("ugly disallowed JSONesque flow mapping") | valid YAML | skills-ref (strictyaml) limitation |
| `allowed-tools` as YAML list | pass | pass | "space-separated string" | Both looser than spec; firm accepts list deliberately (`frontmatter_type_errors`) |
| description containing `<tag>` | fail | pass | no rule (Claude Code shows `<`/`>` as `&lt;`/`&gt;` — Verified from code.claude.com/docs/en/skills) | Firm convention (from Anthropic) |
| name containing `claude` | fail | pass | no rule (Claude platform reserved word) | Firm convention |
| duplicate `description` key | fail | fail | — | agree |
| BOM before `---` | fail | fail | — | agree |
| `name: yes` (YAML 1.1 boolean) | fail (type) | pass (strictyaml reads string) | — | parser difference |
| 700-line body | pass | pass | "keep under 500 lines" (recommendation) | neither checks |

### 1.4 Spec rules vs what `scripts/validate.py` enforces

Enforced (Verified by reading `scripts/validate.py` lines 94-128, 178-229, 432-468): name equals folder and catalog name; slug pattern via catalog; 64-char name; reserved words; description present, ≤1024, no angle brackets; only the six spec fields; typed fields; metadata string→string; compatibility 1-500; duplicate YAML keys rejected; relative Markdown links resolve (item 6).

**Not checked by the firm** (recommendations or minor rules), measured on the 74 skills with `scripts/softrules.py` (Verified: run; token figure is an Estimate = body chars / 4):

| Spec rule | Firm checks? | Result on 74 skills |
|---|---|---|
| Description non-empty after trimming | No (truthiness only) | 0 affected |
| `allowed-tools` is a space-separated string | No (list accepted) | 0 skills use `allowed-tools` |
| `SKILL.md` under ~500 lines | No | 3 over: `ga-consumer-debt` 533, `ga-family-law` 550, `ga-statewide-format` 553 body lines (median 194) |
| Body < ~5,000 tokens | No | 8 over (Estimate): `independent-technical-auditor` ~9,805, `ga-family-law` ~7,047, `ga-proposed-order-candor-gate` ~6,960, `greenfield-migration` ~6,705, `ga-statewide-format` ~6,580, `elite-georgia-civil-litigation-strategist` ~6,570, `ga-consumer-debt` ~6,526, `security-audit` ~6,395 (median ~2,913) |
| File references one level deep | No | 3 skills reach files only through a second hop: `georgia-criminal-defense-elite` (109 files, e.g. `assets/templates/apl-preservation-ledger.md`), `security-audit` (10, e.g. `AI-AND-LLM.md`), `weaver-it` (1, `scripts/kernel.py`) |
| Description says what and when | No | Sampled 5 descriptions flagged by a crude regex; all state triggers ("This skill should be used when…", "Trigger with…"). Not a finding |

Frontmatter fields in use: `name` 74, `description` 74, `metadata` 32, `license` 7, `compatibility` 1. Description length min 79, median 712, max 1,018; 15 descriptions exceed 900 chars (all but one in `skills/legal`).

### 1.5 Other conformance checkers found and run

**NVIDIA/SkillEvaluator** (`54511aaf6cc45d29ba01c19478c536e8de55355c`, 2026-12-21; Apache-2.0; 5,094 stars; v1.5.0). `skillevaluator harness-check` run on all 74 skills, offline, no keys (Verified: run):

| Harness profile | loads | degraded |
|---|---|---|
| claude-code (profile verified 2.1.316, 2026-11-01) | 57 | **17** |
| codex, copilot-cli, hermes, pi | 74 each | 0 |
| opencode | 57 | 17 |
| openclaw | 55 | 19 |

- **claude-code / opencode degraded (17):** dollar amounts in `SKILL.md` are read as positional argument placeholders when the skill is invoked as a slash command with arguments. Affected: api-and-interface-design, ga-cobb, ga-consumer-debt, ga-discovery, ga-fact-check, ga-file-packet, ga-first-30-days, ga-fulton, ga-gwinnett, ga-hearings, ga-law-references, ga-magistrate, ga-post-judgment, ga-pro-se, ga-quality-check, ga-state-court, ga-submit-order. **Verified against code.claude.com/docs/en/skills:** "`$N`: Shorthand for `$ARGUMENTS[N]`… An indexed placeholder with no corresponding argument… stays in the content unchanged… To include a literal `$` before a digit… such as `$1.00` in prose, escape it with a backslash: `\$1.00`." Across all SKILL.md files there are 86 `$<digits>` tokens; 14 have index 0-4 (most exposed), e.g. `ga-fulton` line 74 "$1,000 transfer fee", `ga-consumer-debt` line 84 "$3,000", lines 317/484 "$1,000", `ga-fact-check` line 290 "$4,500 … $4,000". Example: `/ga-fulton "transfer" case` would turn "$1,000" into "case,000". **Classification: concern requiring validation** (documented behaviour; not reproduced in a live session). Only affects slash invocation with ≥2 arguments; model-invoked skills are unaffected. Fix would be `\$` escapes, which change the evaluation fingerprint.
- **openclaw degraded (19):** SKILL.md over its 16,000-char read cap at <100K-token context. Judgment: not a firm target harness; note only.
- 33 skills: "Double quotes in the description are shown to the model as `&quot;`" (copilot-cli/codex/openclaw note). Cosmetic.

**google/skill-reach** `reach lint` (below, section 3): 74 checked, 0 errors, 41 warnings.

**Found but not run:** `agent-sh/agnix` (`4eb6d635…`, Apache-2.0/MIT, Rust linter + LSP for SKILL.md/CLAUDE.md; needs a cargo build). `skillland-io/skill-validator` (`ba3aca2d…`, MIT, v0.12.0; every rule quotes its source): built in scratch with `npm ci --ignore-scripts` + `tsup`, but **running it was blocked by the session's auto-mode permission check**; not retried. `krishyaid-coder/doodle`, `Lethe044/agentskill-kit`, `joeynyc/skillscore`: README-level only.

---

## 2. Evaluation harnesses

### 2.1 Searched

`gh api -X GET search/repositories -f sort=stars` with: "skill eval", "skill evaluation agent", "SKILL.md evaluation", "agent skills benchmark", "skill activation test", "trigger eval skill", "skills-ref", "agent skills validator", "skill triggering", "claude skills eval", "skill description optimization", "agent skills lint", "skill-bench", "skills evals harness", "SKILL.md lint", "skill overlap description", "skill collision", "skill routing conflict", "skills duplicate detection", "skill conflict detector" (+ 4 others). `gh api repos/<o>/<r>` is refused in this session (repositories are session-bound), so metadata came from `search/repositories?q=repo:<o>/<r>` and from shallow clones.

### 2.2 Candidates (commit = default-branch HEAD of the shallow clone)

| Repo | Commit / date | License | Stars | What it is |
|---|---|---|---|---|
| UKGovernmentBEIS/inspect_ai | `ef09b2f5` 2026-12-21 | MIT | 3,606 | General LLM eval framework; model roles; `.eval` logs; `mockllm` |
| confident-ai/deepeval | `3b6a94b1` 2026-12-21 | Apache-2.0 | 20,393 | pytest-style LLM metrics (G-Eval etc.) |
| openai/evals | `8eac7a7d` 2026-04-14 | MIT | 19,983 | YAML registry evals; needs `OPENAI_API_KEY`; last code commit April 2026 |
| NVIDIA/SkillEvaluator | `54511aaf` 2026-12-21 | Apache-2.0 | 5,094 | 3-tier skill gate: static, dedup, live with/without-skill lift |
| benchflow-ai/skillsbench | `c4fd665a` 2026-12-09 | Apache-2.0 | 1,980 | Benchmark of skill use; needs Modal cloud sandbox |
| google/skill-reach | `aa9bd3cc` 2026-12-20 | Apache-2.0 | 35 | Activation/routing/collision eval; offline lint, overlap, keyword agent |
| adewale/skill-eval-harness | `64bc5b2b` 2026-11-05 | MIT | 80 | Paired with/without-skill lift, judge alignment, trigger matrix |
| bharath31/tripwire | `7dd114f1` 2026-08-22 | MIT | 2 | Node; activation regression tests from real sessions |
| TanbirRamim/skill-trigger-bench | `64b77cca` 2026-12-10 | MIT | 1 | Offline TF-IDF overlap + ~15k-char budget lint; live trigger eval |
| lov-alt/skill-distill | `ffa1a762` 2026-07-03 | MIT | 11 | Description overlap/optimisation CLI |
| anthropics/skills skill-creator | `c82f95bc` 2026-12-04 | Apache-2.0 | — | `run_eval.py` trigger eval via `claude -p`; `agents/grader.md`; `evals.json`/`grading.json` schemas |
| (first-party) Claude Code `claude plugin eval` | — | — | — | Source-reported (code.claude.com/docs/en/skills): eval cases with a `tool_used: Skill` grader; for plugins; `claude plugin validate` checks frontmatter parse |

### 2.3 Top 3 for the firm's `evals/cases.md` format

| | **Inspect (inspect_ai)** | **deepeval** | **google/skill-reach** (activation only) |
|---|---|---|---|
| License / activity | MIT; daily commits; 3.6k stars | Apache-2.0; daily commits; 20k stars | Apache-2.0; active; 35 stars; "Development Status 4 - Beta"; v0.1.0 |
| Separate judge | **Yes, first-class:** `model_graded_qa(model_role=ModelRole("grader", required=True))`; bound with `--model-role grader=<provider/model>`; `required=True` refuses to fall back to the subject model; multi-grader majority panel; grader nonce markers against injection (Verified: docs read and dry run) | Yes: `GEval(model=…)` / any `DeepEvalBaseLLM` (Verified: source read) | Not a judge design: scores by which skill was invoked (exact match), so no LLM judge needed |
| Transcript storage | Local `.eval` file per run with every sample, message, model event (subject and grader role), score, grader prompt and verdict (Verified: read back from log) | Local test-run cache; optional upload to Confident AI cloud. **Telemetry to PostHog (`us.i.posthog.com`) unless `DEEPEVAL_TELEMETRY_OPT_OUT` is set** (Verified: `deepeval/telemetry/client.py` read) | `.reach/eval.json` artifacts; HTML view |
| Offline / mock | `mockllm/model` with `custom_outputs` (Verified: run) | Custom metrics only; G-Eval needs a model | `--agent keyword` BM25 driver; `lint`, `overlap`, `cluster`, `diff` offline (Verified: lint/overlap run) |
| Claude/Codex runtime | Any provider via model string; agent-style runs via its own agent/sandbox tools | Model APIs | Runtimes: antigravity, claude-code (README authenticates Claude Code via Google Vertex Model Garden), goose, pi |
| Mapping of one firm case | See 2.4 (built and run) | `LLMTestCase(input=prompt, actual_output=…)`; `GEval(criteria=<Expected behavior>, model=judge)`; critical flag kept in `additional_metadata` | `A*` rows → `{"query": prompt, "expected_skill": name}` or `out_of_scope` for "no" rows; "no (opportunity-development)" maps to `expected_skill: opportunity-development` |

**Recommendation (Judgment):** use **Inspect** as the harness for the firm's cases. It is the only one of the three that keeps the grader as a separately bound, non-fallback model role and stores grader prompts and verdicts in the same per-run log, which maps directly onto EVALUATION.md's `judge`/`judge_relationship` and per-case `pass`/`fail` (the log can sit under `evals/runs/`, which the evaluation fingerprint already excludes). It runs fully offline with a mock model for CI dry runs, has no default telemetry, and is MIT. Pair it with **skill-reach** (`lint` + `overlap` offline now; `eval` later) for activation and collision checks. deepeval is a reasonable alternative but its default telemetry is an outbound-data issue under AUTHORIZATION.md, and openai/evals is effectively unmaintained and OpenAI-only.

### 2.4 Dry run: one firm case file in Inspect (Verified: run, mock models, no network)

Files: `<session scratch, not kept>/specscan/scripts/firm_cases_task.py` and `run_mock.py`.

- Parses `skills/consulting/idea-assessment/evals/cases.md` with the same row rule as the validator (first cell `A|T|E` + number, last cell "yes" = critical).
- `A*` → system prompt lists all 74 `name: description` entries; the model must name one skill or `none`; exact-match scorer. "no (x)" rows currently map to `none` (a refinement would expect `x`).
- `T*`/`E*` → `SKILL.md` body as system message, row text as user input, `model_graded_qa` with `ModelRole("grader", required=True)`, criterion = "Expected behavior (checkable)".
- Run: subject `mockllm/model`, grader `mockllm/model` returning `GRADE: C`. Result: status `success`, 15 samples (matches the 15 cases in the current `results.json`), all `pass`; the log records `model_roles={'grader': …}`, a `ModelEvent` with role `grader`, and the full grading prompt with the criterion.

Mapping gaps seen: task rows that reference other rows ("T1 … the idea (A1)") need the referenced prompt substituted; edge cases that depend on connected tools (E6: Gmail and Calendar in session) need tool mocks or Inspect sandboxes; `content_digest` (`validate.py --digest`) and `skill_version` should be written into task metadata so results.json can be generated from the log.

---

## 3. Description overlap

### 3.1 Offline tool: google/skill-reach (Verified: run)

```
pip install src/google__skill-reach        # base deps: cyclopts, pydantic, pyyaml, rich
reach lint  wt/skills --format json         # 74 checked, 0 errors, 41 warnings
reach overlap wt/skills --all --format json # BM25, "Static analysis only: no probe was issued"
```

`reach lint` warnings: 36 `missing-mutual-handoff` (overlapping triggers without a "don't use for … (use X)" line), 3 `unbounded-attractor` ("any" phrasing: independent-technical-auditor, test-driven-development, observability-and-instrumentation), 1 `unknown-skill-reference` (promptfoo-evals description hands off to `promptfoo-provider-setup`, which is not in the catalog — **requirement ambiguity**: the parenthetical "those upstream skills are not included" may or may not cover it), 1 `catalog-budget-overflow`.

`reach overlap`: no skill is outranked by a rival on its own description (`outranked_by` = 0 for all 74). Highest rival ratios: ga-draft-note→ga-schedule-hearing 0.657, ga-schedule-hearing→ga-draft-note 0.602, ga-fulton→ga-gwinnett 0.600, ga-county-courts→ga-gwinnett 0.578, ga-draft-order→ga-submit-order 0.575.

Listing budget: descriptions total **48,161 chars** for 74 skills (31,357 for the 38 legal skills; Verified: computed). Claude Code's listing budget "scales at 1% of the model's context window" and drops descriptions of least-used skills when exceeded (Verified: code.claude.com/docs/en/skills). skill-reach models it as 30,000 chars, skill-trigger-bench as ~15,000 (both Source-reported estimates). Judgment: only matters when many firm skills are installed together; the catalog shows 2 installed skills.

### 3.2 TF-IDF cosine (Verified: `scripts/tfidf.py`, stdlib + PyYAML; sublinear tf, smoothed idf, stop-words removed; 2,701 pairs; 19 pairs ≥ 0.30)

| # | Cosine | Pair | Shared top terms | Could trigger on the same request? (Judgment) |
|---|---|---|---|---|
| 1 | 0.595 | ga-fulton / ga-gwinnett | county, atlanta, judicial, circuit, metro | Low: county names separate them; Fulton's generic "eFileGA"/"PeachCourt" triggers are the only shared hook |
| 2 | 0.534 | ga-draft-note / ga-schedule-hearing | nisi, hearing, rule, notice, motion | **High:** both list "rule nisi" and "notice of hearing Georgia" as triggers and both draft the Rule Nisi and Notice of Hearing; no handoff between them |
| 3 | 0.496 | ga-county-courts / ga-gwinnett | county, gwinnett, statewide, efilega | Low: ga-county-courts explicitly excludes Gwinnett |
| 4 | 0.472 | ga-county-courts / ga-fulton | county, circuit, fulton, filing | Low-moderate: designed exclusion, but "PeachCourt or eFileGA" matches both |
| 5 | 0.409 | ga-draft-note / ga-hearings | hearing, nisi, motion, rule, uscr | Moderate: "rule nisi" vs "rule nisi hearing"; different jobs (draft vs conduct) |
| 6 | 0.406 | ga-draft-order / ga-submit-order | order, judge, signed, proposed, draft | **Moderate-high:** "draft an order for the judge" vs "draft the order after hearing Georgia"; sequential jobs with no handoff |
| 7 | 0.399 | ga-civil-litigation / ga-personal-injury | workbench, offers, settlement, injury, ante litem | Low: civil-litigation excludes personal injury in its description |
| 8 | 0.397 | ga-cobb / ga-county-courts | county, cobb, peachcourt, circuit | Low: designed exclusion |
| 9 | 0.379 | ga-civil-litigation / ga-domestic-relations | workbench, attorney, stage, transition, gates | Low: shared boilerplate; civil-litigation excludes domestic relations |
| 10 | 0.368 | ga-cobb / ga-fulton | county, court, filing, standing, superior | Low: county names separate them |

Outside the top 10 but notable: **ga-domestic-relations / ga-family-law (0.353)** — both say "Use for any Georgia family-law matter" (High; skill-reach also flags missing handoff); ga-family-court / ga-family-law (0.363; family-court defers substance to family-law, so a designed split); core-web-vitals / performance (0.366; moderate); elite-georgia-civil-litigation-strategist vs ga-civil-litigation (skill-reach handoff warning).

Both methods agree on the leading pairs (draft-note/schedule-hearing, Fulton/Gwinnett/county-courts, draft-order/submit-order).

---

## 4. Limits

- Lexical overlap (BM25, TF-IDF) does not show routing behaviour; only a live trigger eval can.
- The `$N` substitution issue was checked against Claude Code documentation, not reproduced in a live session.
- skillland-io/skill-validator and skill-trigger-bench could not be run (auto-mode permission check); agnix not built.
- Harness metadata (stars, activity) from GitHub search on 2026-12-22; commits from shallow clones.

## 5. Scratch artifacts

`<session scratch, not kept>/specscan/`: `skillsref.txt` (empty: no failures), `imported.txt`, `softrules.json`, `fixtures/`, `reach-lint.json`, `reach-overlap.json`, `run/hc/*.json` (harness-check), `tfidf.json`, `run/inspect-logs/*.eval`, `scripts/` (softrules.py, compare.py, tfidf.py, firm_cases_task.py, run_mock.py), `search/*.json`, `src/` (clones).
