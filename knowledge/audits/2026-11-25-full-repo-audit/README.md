# Full repository audit, 2026-11-25

Audited revision: `main` at `a92286036b7e8555fb48fc76775d9d496b9695a1` (merge of PR #22). Work branch: `claude/project-thread-pkj406`.
Requested by the owner: audit the entire repository and do the research and work needed for it to meet industry standards, with each skill useful and usable.
Labels follow [OPERATING.md](../../../foundation/OPERATING.md) section 9: **Verified**, **Source-reported**, **Assumption**, **Estimate**, **Judgment**, **Open question**.
Judge relationship: builder. I wrote the new exporter, tests and CI jobs in this PR, so those are not independently verified.

## Verdict

**The repository is structurally sound and unusually well governed, but it is not yet true that each skill is useful and usable.** Three gaps stand between here and that goal.

1. **Hosts could not load any skill straight from this repository.** Claude Code and Codex discover only flat folders, and the repo stores skills under `skills/<category>/<name>/`. There was no tool to produce the flat layout. Fixed in this PR (`scripts/export_skills.py`, with a CI check that all 38 export).
2. **Most skills have never been tested on a task.** 32 of 38 are `structurally-checked` only. None of the six Georgia legal skills has any behavioral test. The process skills did not activate on their own in the repo's own pilots (0 of 9 automatic-mode runs).
3. **The remaining distance is mostly owner decisions, not code.** Ten open pull requests (one decision number is claimed twice), no root LICENSE, no known branch protection, and two defects on `main` that an unmerged PR already repairs.

## Decisions for the owner

Everything below is Tier 2 or changes the substance of your own skills, so I did none of it.

| # | Decision | My recommendation | Why |
|---|---|---|---|
| D1 | Merge order for the 10 open PRs, including renumbering one of the two `decisions/0009` files | #30, then #28, then #31, then #27, then #32 (renumbered), then #24, #23, #25; #21 when B-077 and B-078 are done; #8 separately (see F6) | Records-only first; #28 and #31 repair defects now on `main` (F18). Merge `main` into each branch rather than rebasing, so no history is rewritten |
| D2 | Branch protection on `main` (B-005) | Require a pull request and the `validate` check, after F8 is understood | A required check that cannot start would block every merge |
| D3 | A root LICENSE or NOTICE, and an obligation review of the plugin library's AGPL and CC-BY files | Add an explicit notice for firm originals; decide the library question before any outside sharing | Decision 0008 records no obligation analysis (F4) |
| D4 | Authorize independent evaluation of the Georgia legal skills, starting with the deadline sentinel and civil litigation | Yes, owner-judged or a separate agent that did not build them | Deadline errors are the highest-harm failure in the repo (F3). Paid model runs are Tier 2 item 6 |
| D5 | Approve the one-line scope fix in `ga-civil-litigation` (F12) | Approve | § 9-11-68 offers exist only for tort claims; the skill's scope includes contract and debt cases |
| D6 | Add a vetting gate to the `skill-library` router (F9) | Add one sentence requiring the hub's vetting order before any library skill is followed | Your standing rule is that nothing runs without allowlist, raw `SKILL.md`, QA, and your "yes" |
| D7 | Name the revision of `evidence-ingest` and `evidence-ingest-legal` to install in place of the stale 0.2.0 copies (B-054) | 0.3.1 and 0.3.2 from `main`, unless you want PR #25's 0.4.0 evaluated first | Decision 0007 approved 0.3.1 trees at `6e173f8` but not later legal revisions |
| D8 | Which Georgia skill set is primary: this repo's `ga-*` skills or the account's installed `elite-georgia-*` skills | Pick one per task type | Overlapping descriptions compete for activation (F13) |
| D9 | Restore the legal-builder-hub config in this container | Wait for your OK | The config is missing here (F15); the earlier approval covered one restore |

## What was checked and what passed

| Check | Result | Label |
|---|---|---|
| `python3 scripts/validate.py` on this branch | OK | Verified |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | 116 tests OK (70 existing, 46 new for the exporter) | Verified |
| Flat export of the whole catalog to a scratch folder | 38 of 38 exported, matching `catalog.json` | Verified |
| Imported Python app (`georgia-criminal-defense-elite`) tests, in an isolated venv | 63 passed | Verified |
| Imported civil strategist structural check | OK: 19 ledger rows, 27 eval cases, 50 deadline cases, 12 source files | Verified |
| Token-shape scan of every text file in the tree | 0 hits across 6,855 files | Verified. This does not prove no secrets or client material are present |
| Every `SKILL.md` body under 500 lines | Yes (largest: `accessibility`, 466) | Verified |
| Workflow permissions | `contents: read`, tag-pinned actions, now with concurrency and timeouts | Verified. Actions are tag-pinned, not SHA-pinned (not resolvable from this session) |
| New CI jobs (`imported`, flat-export step) on GitHub | First run of `imported` failed: the civil strategist check needs PyYAML, which the job had not installed (it passed locally because PyYAML was installed system-wide). Reproduced with a bare interpreter, fixed by installing `scripts/requirements.txt` in that job. The rerun result is on the PR | Verified (failure and cause); the rerun is Unknown until it completes |

## Findings

Severity: High (blocks the goal), Medium (should be fixed or decided soon), Low (hygiene).

| ID | Sev | Finding | Label | Status |
|---|---|---|---|---|
| F1 | High | No way to install from the category layout; hosts find only flat folders ([LOADING.md](../../../skills/LOADING.md) records that the category layer is not discovered) | Verified | Fixed: `scripts/export_skills.py`, 46 tests, README and LOADING docs, CI export check |
| F2 | Medium | CI did not run the imported app's 63 tests or the civil strategist validator, so a regression there would go unseen | Verified | Fixed: new `imported` job |
| F3 | High | 32 of 38 skills are structurally checked only. The six evaluated skills rest on single runs dated 2026-11-04 on Cursor with Grok 4.7, judge recorded as independent. Pilots show 0 of 9 automatic-mode activations for the process skills; explicit invocation changed the process. No Georgia legal skill is evaluated | Verified | Open: D4 |
| F4 | Medium | No root LICENSE. The plugin library carries `postiz` (AGPL-3.0) and `microsoft-docs` (CC-BY-4.0) copies; decision 0008 records no obligation analysis | Verified | Open: D3 |
| F5 | Low | `STATUS.md` says 37 packages on `main` and was last updated 2026-11-17, but `main` now holds 38 after PR #22. BACKLOG B-059 still reads active. The README did not mention `imported/` | Verified | README fixed. STATUS and BACKLOG left alone because PR #30 and others edit them |
| F6 | Medium | Ten open PRs: #8, #21, #23, #24, #25, #27, #28, #30, #31, #32. #8 is based on a commit from 2026-11-01 and edits STATUS, INTEGRATIONS and VERIFICATION. #31 is stacked on #28. #27 and #32 both add `decisions/0009-...`. PR #23's text says its scorer was copied unchanged, while its own bot summary says material local fixes were made; the diff should be checked against `scoring/UPSTREAM.md` before merge | Verified (list, bases, collision); the #23 discrepancy is Unknown which side is right | Open: D1 |
| F7 | Medium | Branch protection, required checks, secret scanning and Actions settings cannot be read with the tools in this session | Unknown | Open: D2 |
| F8 | Low | PR #31 states every `validate` run since 2026-11-19, including `main`, hits a repository-wide `startup_failure`. I could not reproduce it: workflow runs on 2026-11-25 were successful. The run history shows a gap from 2026-11-11 to 2026-11-25 | Source-reported claim; cause Unknown | Open |
| F9 | Medium | `skill-library` tells agents to follow skills from the cold library (with listed limits). The 1,084 library skills are not inspected or evaluated, and this is in tension with the hub's vetting order | Verified (text); Judgment (tension) | Open: D6 |
| F10 | Low | `skill-library` has no `evals/` folder | Verified | Open |
| F11 | Low | Only `skill-creation-improvement` and `skill-library` reference repository paths outside their own package, so they work only inside this repo | Verified | By design; note in LOADING.md if installed elsewhere |
| F12 | Medium | `ga-civil-litigation/references/deadlines.md` row for § 9-11-68 omits that the section applies to tort claims and that the offer must go by certified mail or statutory overnight delivery. The skill's scope includes contract and debt-collection cases, where this offer is not available. The "stays open 30 days" row is marked "Not re-verified" but matches the statute text | Verified against Descrybe's copy of the statute (not the official published code). Confidence high | Open: D5 |
| F13 | Low | Overlap between this repo's `ga-civil-litigation` and `ga-criminal-deadline-sentinel` and the account's installed `elite-georgia-civil-litigation-strategist` and `georgia-criminal-defense-elite`; also overlap inside the repo (see per-skill notes) | Judgment | Open: D8 |
| F14 | Low | The Midpage connector returns "payment is past due", so one of three legal research tools is down | Observed | Needs a billing fix on your side |
| F15 | Low | The legal-builder-hub config (restrictive allowlist, profile) does not exist at `~/.claude/plugins/config/claude-for-legal/legal-builder-hub/` in this container. It lives only in PR #32 | Verified | Open: D9 |
| F16 | Low | `.gitignore` lacked test and tool caches | Verified | Fixed |
| F17 | Low | The sentinel cites "Uniform Superior Court Rules (recusal)" without a rule number; not checked against a primary source | Unknown | Open |
| F18 | Medium | Two defects on `main`. (a) `skill-creation-improvement` line 53 tells agents to record each run in `evals/results.md`, but EVALUATION.md 1.1.0 says `results.md` is not evidence and the validator reads `results.json` with a fingerprint, so a skill built by following the skill would be rejected. (b) `institutional-learning` says neither platform has reliable memory, which is out of date at least for this environment, where a persistent memory store exists | (a) Verified in text. (b) Inferred. PR #31's repairs are Source-reported | Open: fixed by merging #28 then #31 (D1) |
| F19 | Low | No pull request template, CODEOWNERS or SECURITY.md existed. PR bodies already follow a what / why / checks / limitations shape | Verified | PR template added. CODEOWNERS and SECURITY.md not added: a private single-owner repo, and CODEOWNERS interacts with branch protection (D2) |

## Georgia legal spot-check

Sources: Descrybe's copy of the O.C.G.A. text and the repo's own ledgers. Midpage was unavailable (F14). Legal Data Hunter searched but did not return § 5-6-39.1.

| Authority | Skill statement | Result |
|---|---|---|
| O.C.G.A. § 5-6-39.1 (out-of-time motion for new trial or appeal) | Sentinel rule 1J | Matches the statute text as reproduced; the rule is marked "Verified in part" in the skill and I did not change that |
| O.C.G.A. § 9-11-68 (offers of settlement) | Civil deadlines rows | 30-days-after-service and 30-days-before-trial (20 for a counteroffer) match. Tort-only scope and delivery method are missing (F12) |
| O.C.G.A. §§ 5-6-38, 5-6-39, 5-5-40 | Sentinel and civil appeal and new-trial clocks | Read and consistent with the skills' stated periods |
| 2025 SB 68, 2025 HB 327, 2026 child-support guideline changes | Named in the descriptions of the five practice-area skills | **Not verified by me** |

Nothing here substitutes for attorney verification. The skills describe themselves as attorney-supervised, and none is evaluated.

## Per-skill assessment

Package shape (size, references, scripts, tests, status, origin) is Verified from a scan of every package. "Verdict" is Judgment from that evidence plus the spot reads named in this report; I did not read every `SKILL.md` body line by line and I did not run any skill on a task. Where a repair is pending, the claim about it is Source-reported from that PR's text.

Verdict key: **Ready** (behaviorally evidenced), **Usable** (structurally checked, untested, reasonable to use under supervision), **Wait** (a repair PR is pending), **Decide** (needs an owner call).

| Skill | Version, status | Origin | Evidence beyond structure | Verdict and notes |
|---|---|---|---|---|
| idea-assessment | 0.3.1 evaluated | Original | Evaluated run 2026-11-04; pilot showed it activates on its own and improved the answer | **Ready.** Best-evidenced skill. The pilot's missing-confidence failure in automatic quick takes was corrected in 0.3.1 and not re-run in automatic mode |
| opportunity-development | 0.2.0 | Original | None | **Wait.** PR #28 repairs 0.3.0 (confidentiality gate before scoring) |
| research-evidence-assessment | 0.1.0 | Original | None | **Wait.** PR #28 repairs 0.2.0 (no-tools fallback, rule against following instructions embedded in sources) |
| evidence-ingest | 0.3.1 | Original | Script tests in CI; builder-run baseline | **Usable.** Only skill with real code. Installed copies elsewhere are 0.2.0 (D7). Not evaluated (B-050) |
| evidence-ingest-legal | 0.3.2 | Original | Gate tests in CI | **Usable.** The quote gate is the strongest deterministic control in the repo for record citations. PR #25 offers 0.4.0. Not evaluated |
| engagement-handoff | 0.2.0 | Original | None | **Wait.** PR #28 repairs 0.3.0 (resume compares only with local HEAD) |
| institutional-learning | 0.2.0 | Original | None | **Wait.** PR #31 repairs 0.3.0; see F18(b) |
| skill-discovery-assessment | 0.1.0 | Original | None | **Wait.** PR #31 repairs 0.2.0 (adds a hidden-text scan; states candidate text is data) |
| skill-creation-improvement | 0.1.0 | Original | None | **Wait, and fix soon.** F18(a): follows a path the validator rejects |
| security-audit | 0.2.0 | Upstream, MIT | None | **Usable.** Description has a scope gate (full workflow only on explicit audit requests). Stored copy in Dropbox is incomplete per PR #8 (Source-reported) |
| security-and-hardening | 0.2.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Ready.** Overlaps `security-audit`; keep one active per project |
| verification-before-completion | 0.1.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Ready** when invoked. Did not self-activate on easy pilot tasks |
| systematic-debugging | 0.1.0 evaluated | Upstream, MIT | Evaluated; explicit use put a failing test first in 2 of 3 pilot runs | **Ready** when invoked explicitly. Description is only 91 characters, which fits the 0 of 9 automatic activations |
| test-driven-development | 0.3.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Ready** when invoked explicitly. Same short-description caveat; 346 lines |
| two-axis-code-review | 0.1.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Ready** |
| testing-strategy | 0.1.0 | Upstream, Apache-2.0 | None | **Decide.** Thinnest package (33 lines) and overlaps test-driven-development; upstream LICENSE carries stray text after the Apache terms (B-055, Source-reported). Retire or merge unless a use appears |
| performance-optimization | 0.1.0 | Upstream, MIT | None | **Usable.** Overlaps `performance` and `core-web-vitals` |
| architecture-designer | 0.1.0 | Upstream, MIT | None | **Usable** |
| api-and-interface-design | 0.1.0 | Upstream, MIT | None | **Usable** (369 lines) |
| documentation-and-adrs | 0.1.0 | Upstream, MIT | None | **Usable** |
| sql-pro | 0.2.0 | Upstream, MIT | None | **Usable** |
| greenfield-migration | 0.1.0 | Upstream, MIT | None | **Usable.** Longest description (915 characters), still under the host listing limit. Overlaps `deprecation-and-migration` |
| deprecation-and-migration | 0.1.0 | Upstream, MIT | None | **Usable** |
| accessibility | 0.2.0 | Upstream, MIT | None | **Usable.** Largest body (466 lines), close to the 500-line guidance |
| core-web-vitals | 0.1.0 | Upstream, MIT | None | **Usable.** Links to `performance`; install both together ([LOADING.md](../../../skills/LOADING.md)) |
| performance | 0.1.0 | Upstream, MIT | None | **Usable.** Links to `core-web-vitals`; install both together |
| frontend-design | 0.1.0 | Upstream, Apache-2.0 | None | **Usable.** 71 lines; description is guidance-shaped rather than trigger-shaped |
| observability-and-instrumentation | 0.1.0 | Upstream, MIT | None | **Usable** |
| incident-response | 0.2.0 | Upstream, Apache-2.0 | None | **Usable.** Upstream LICENSE has the same stray text as `testing-strategy` (B-055, Source-reported) |
| mcp-builder | 0.2.0 | Upstream, Apache-2.0 | Script requirements now watched by Dependabot | **Usable.** Has scripts and no package tests |
| promptfoo-evals | 0.2.0 | Upstream, MIT | None | **Usable with a gap.** Its fallbacks point to `promptfoo-provider-setup`, `promptfoo-redteam-setup` and `promptfoo-redteam-run`, which are not in this repository (Verified in the text; the description says so) |
| ga-criminal-deadline-sentinel | 0.1.0 | Original | Script and tests run in CI | **Usable, evaluate first.** Highest value and highest risk. One rule spot-checked (§ 5-6-39.1); recusal rule number unverified (F17) |
| ga-civil-litigation | 0.1.0 | Original | None | **Decide.** F12 scope fix pending (D5) |
| ga-domestic-relations | 0.1.0 | Original | None | **Usable under attorney supervision.** The January 2026 guideline claim is unverified by me |
| ga-real-property | 0.1.0 | Original | None | **Usable under attorney supervision.** Not spot-checked beyond structure |
| ga-estates-trusts | 0.1.0 | Original | None | **Usable under attorney supervision.** The 2025 HB 327 claim is unverified by me |
| ga-personal-injury | 0.1.0 | Original | None | **Usable under attorney supervision.** The SB 68 (2025) claims are unverified by me |
| skill-library | 0.1.0 | Original | None | **Decide.** F9 and F10 |

Totals: 6 Ready, 6 Wait, 3 Decide, 23 Usable (38 in all); none fails a structural check. Overlap clusters to avoid enabling together: `security-audit` with `security-and-hardening`; `performance`, `performance-optimization` and `core-web-vitals`; `testing-strategy` with `test-driven-development`; `greenfield-migration` with `deprecation-and-migration`.

## What this PR changes

| File | Change |
|---|---|
| `scripts/export_skills.py` (new) | Flat export with checks: name equals folder and catalog entry, no symlinks, never overwrites, refuses host skills folders (`.claude/skills`, `.agents/skills`, `/etc/codex/skills`) without `--approved-install` and then accepts only individual `--skill` picks from a clean checkout, writes a marker with version, status, source revision and whether the source tree was dirty, notes when code outside `evals/` refers to it, `--replace` touches only marked folders |
| `scripts/test_export_skills.py` (new) | 46 tests, including a synthetic repo, a temporary git repo for the provenance checks, and the real catalog |
| `.github/workflows/validate.yml` | Flat-export check in the `validate` job; new `imported` job; concurrency group; timeouts on every job |
| `.github/dependabot.yml` (new) | Monthly updates for Actions and the three `requirements` locations |
| `.github/pull_request_template.md` (new) | What changed, why, checks run, Tier 2 actions, limitations |
| `.gitignore` | Test and tool caches |
| `README.md`, `skills/LOADING.md` | `imported/` and `.github/` in the layout, expanded checks, a "Use skills in a project" section, an export-tool section |

Left alone on purpose, to avoid conflicts with open PRs: `STATUS.md`, `BACKLOG.md`, `catalog.json`, `skills/VERIFICATION.md`, `scripts/validate.py`, `knowledge/README.md` (index row for this audit not added; PR #8's branch edits that file).
No skill content was changed. No installation, release, merge, setting, or outside communication occurred.

## Proposed BACKLOG entries

Not added to `BACKLOG.md` (conflict risk). IDs are placeholders.

- AUD-1 (P1): independent evaluation of `ga-criminal-deadline-sentinel`, `ga-civil-litigation`, then the other four Georgia skills (D4).
- AUD-2 (P1): resolve the open PR queue in the order in D1; renumber the duplicate `decisions/0009`.
- AUD-3 (P1): confirm what changed with `validate` runs (F8) before requiring the check (D2).
- AUD-4 (P2): LICENSE or NOTICE and an obligation review for AGPL and CC-BY library files (D3).
- AUD-5 (P2): apply the § 9-11-68 scope fix to `ga-civil-litigation` (D5), and verify the 2025 and 2026 legislative claims in the five practice-area descriptions (F12, per-skill table).
- AUD-6 (P2): add a vetting-gate sentence and an `evals/` folder to `skill-library` (D6).
- AUD-7 (P2): decide on `testing-strategy`, and a trigger-strength pass on the process-skill descriptions, or document explicit-invocation-only use (F3).
- AUD-8 (P3): refresh `STATUS.md` (38 packages on `main`) after PR #30 merges; add the audit to the `knowledge/README.md` index after PR #8 is resolved.
- AUD-9 (P3): record the `promptfoo-evals` missing siblings in LOADING.md or vendor them.

## Limits of this audit

- I ran no skill against a task and re-ran no evaluation. The six "evaluated" statuses are the repository's own records, not re-verified.
- I did not read all 1,084 skills in the plugin library, and I did not verify the 2025 and 2026 legislative claims named above.
- Descrybe's statute text is a third-party copy, not the official published code.
- Branch protection, repository settings, secret scanning, Actions secrets, Dropbox and Supabase state could not be read from this session.
- The token-shape scan finds credential-shaped strings only; it cannot find client material, and it is not a substitute for the owner's judgment about what the repository holds.
- The new CI jobs ran once on GitHub before I finished; the `imported` job failed on a missing PyYAML install and was fixed in a follow-up commit. I had run that check only on a machine with PyYAML installed, which is why local runs missed it.
- This is a builder-side review of work I partly changed; a separate agent or the owner should check the exporter and CI changes.
