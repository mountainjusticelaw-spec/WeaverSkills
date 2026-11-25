# Full repository audit, 2026-11-25

Audited revision: `main` at `a92286036b7e8555fb48fc76775d9d496b9695a1` (merge of PR #22). Work branch: `claude/project-thread-pkj406`.
Requested by the owner: audit the entire repository and do the research and work needed for it to meet industry standards, with each skill useful and usable.
Labels follow [OPERATING.md](../../../foundation/OPERATING.md) section 9: **Verified**, **Source-reported**, **Assumption**, **Estimate**, **Judgment**, **Open question**.
Judge relationship: builder. I wrote the new exporter, tests and CI jobs in this PR, so those are not independently verified. A separate agent session later reviewed PR #33 twice and posted 19 findings in all: PR33-01 to PR33-14 in the first pass and PR33-15 to PR33-19 in the second. I checked each against the code, and the disposition, under the reviewer's own IDs, is in the section "Independent review of PR #33". That review is not owner sign-off, and the fixes it prompted are again mine, so the exporter still has no independent review of its current code.

## Verdict

**The repository is structurally sound and unusually well governed, but it is not yet true that each skill is useful and usable.** Three gaps stand between here and that goal.

1. **Hosts could not load any skill straight from this repository.** Claude Code and Codex discover only flat folders, and the repo stores skills under `skills/<category>/<name>/`. There was no tool to produce the flat layout. Fixed in this PR (`scripts/export_skills.py`, with a CI check that all 38 export).
2. **Most skills have never been tested on a task.** 32 of 38 are `structurally-checked` only. None of the six Georgia legal skills has any behavioral test. The process skills did not activate on their own in the repo's own pilots (0 of 9 automatic-mode runs).
3. **The remaining distance is mostly owner decisions, not code.** Ten open pull requests (one decision number is claimed twice), no root LICENSE, `main` reported as not protected (F7), and two defects on `main` that an unmerged PR already repairs.

## Decisions for the owner

Everything below is Tier 2 or changes the substance of your own skills, so I did none of it.

| # | Decision | My recommendation | Why |
|---|---|---|---|
| D1 | Merge order for the 10 open PRs, including renumbering one of the two `decisions/0009` files | #30, then #28, then #31, then #27, then #32 (renumbered), then #24, #23, #25; #21 when B-077 and B-078 are done; #8 separately (see F6) | Records-only first; #28 and #31 repair defects now on `main` (F18). Merge `main` into each branch rather than rebasing, so no history is rewritten |
| D2 | Branch protection on `main` (B-005) | A ruleset requiring a pull request and the four checks `validate`, `imported`, `packages` and `packages-ocr`, with no bypass and bots not counted as approvals, once F8 is understood | The branches API shows `main` unprotected, and the exporter's approval-record guard is only as strong as the rule that keeps `main` owner-merged. A required check that cannot start would block every merge |
| D3 | A root LICENSE or NOTICE, and an obligation review of the plugin library's AGPL and CC-BY files | Add an explicit notice for firm originals; decide the library question before any outside sharing | Decision 0008 records no obligation analysis (F4) |
| D4 | Authorize independent evaluation of the Georgia legal skills, starting with the deadline sentinel and civil litigation | Yes, owner-judged or a separate agent that did not build them | Deadline errors are the highest-harm failure in the repo (F3). Paid model runs are Tier 2 item 6 |
| D5 | Approve the one-line scope fix in `ga-civil-litigation` (F12) | Approve | § 9-11-68 offers exist only for tort claims; the skill's scope includes contract and debt cases |
| D6 | Add a vetting gate to the `skill-library` router (F9) | Add one sentence requiring the hub's vetting order before any library skill is followed | Your standing rule is that nothing runs without allowlist, raw `SKILL.md`, QA, and your "yes" |
| D7 | Name the revision of `evidence-ingest` and `evidence-ingest-legal` to install in place of the stale 0.2.0 copies (B-054) | 0.3.1 and 0.3.2 from `main`, unless you want PR #25's 0.4.0 evaluated first | Decision 0007 approved 0.3.1 trees at `6e173f8` but not later legal revisions |
| D8 | Which Georgia skill set is primary: this repo's `ga-*` skills or the account's installed `elite-georgia-*` skills | Pick one per task type | Overlapping descriptions compete for activation (F13) |
| D9 | Restore the legal-builder-hub config in this container | Wait for your OK | The config is missing here (F15); the earlier approval covered one restore |
| D10 | Accept, or reject, the two Codex review items that were only partly fixed: the lean `evals/` default in the export (kept, with a note) and the dirty-tree check (a content digest was added to the marker, but it is not the evaluation fingerprint) | Accept both, or tell me which to change | The bot reviewed only commit `6cbdd6a` and never re-reviewed the head, and all five of its threads were resolved by replies written by me under your account. Only you can record acceptance (PR33-08) |
| D11 | Should a host install also require a release tag `<skill>/v<semver>`? | Not yet | Tags are Tier 2 item 2, so requiring one would block every install until you create it. The approval record already carries the version and revision |
| D12 | Require an independent review of the exporter before any real install | Yes | The 138 exporter tests were written by the same session that wrote the code (PR33-14) |
| D13 | Sign release tags and commits | Decide when D11 is decided | Commits here are unsigned (PR33-13); signing matters most for tags |

One design choice in the exporter is yours to confirm: the approval record must already be on `main` of this repository's GitHub remote, which the tool fetches at install time (there is no offline path), and it must say `Decided by: owner`. That stops a session from creating its own approval by editing a local ref or by writing an agent-decided record (PR33-15). It does not prove who merged the record: until `main` is protected (D2), anyone with push access can put a record there, so this is a guard against mistakes and local forgery, not against a person who can push. Approving an install also always needs a merged decision record first, and a checkout older than that merge cannot install.

## What was checked and what passed

| Check | Result | Label |
|---|---|---|
| `python3 scripts/validate.py` on this branch | OK | Verified |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | 208 tests OK (70 existing, 138 in the exporter's file) | Verified (run locally after the four automated-review fixes; CI passed the earlier suite on `d6a4e8a` (184 tests), concluded success on `79ea569` and `3b0089b`, and passed all four jobs on `716d96c`; the commits after it have no CI result recorded here, see the PR's checks tab) |
| Flat export of the whole catalog to a scratch folder | 38 of 38 exported, matching `catalog.json` | Verified |
| Imported Python app (`georgia-criminal-defense-elite`) tests, in an isolated venv | 63 passed | Verified |
| Imported civil strategist structural check | OK: 19 ledger rows, 27 eval cases, 50 deadline cases, 12 source files | Verified |
| Token-shape scan of every text file in the tree | 0 hits across 6,855 files | Verified. This does not prove no secrets or client material are present |
| Every `SKILL.md` body under 500 lines | Yes (largest: `accessibility`, 466) | Verified |
| Workflow permissions | `contents: read`, tag-pinned actions, now with concurrency and timeouts | Verified. Actions are tag-pinned, not SHA-pinned (not resolvable from this session) |
| New CI jobs (`imported`, flat-export step) on GitHub | First run of `imported` failed: the civil strategist check needs PyYAML, which the job had not installed (it passed locally because PyYAML was installed system-wide). Reproduced with a bare interpreter, fixed by installing `scripts/requirements.txt` in that job. Run 45557004880 on `9d5016d` then passed all four jobs (`validate`, `imported`, `packages`, `packages-ocr`). Later heads: run 45564131673 on `6253a49` passed all four, and run 45565760929 on `8f722af` concluded success. Run 45583615122 on `d6a4e8a` (the second-pass exporter fixes) passed all four jobs; run 45586090995 on `79ea569` (restore-interrupt fix) and run 45586262428 on `3b0089b` concluded success. Run 45586929965 on `716d96c` (the token-redaction fix) passed all four jobs (`validate`, `imported`, `packages`, `packages-ocr`). Runs on any later head are in the PR's checks tab and are not recorded here | Verified (failure, cause, and the passes, read from the Actions API). Not read: job-level results for runs 45586090995 and 45586262428, and any head after `716d96c` |

## Findings

Severity: High (blocks the goal), Medium (should be fixed or decided soon), Low (hygiene).

| ID | Sev | Finding | Label | Status |
|---|---|---|---|---|
| F1 | High | No way to install from the category layout; hosts find only flat folders ([LOADING.md](../../../skills/LOADING.md) records that the category layer is not discovered) | Verified | Fixed in the PR: `scripts/export_skills.py`, 138 exporter tests, README and LOADING docs, CI export check. Hardened after both independent review passes (owner-decided approval record fetched from `main`, destination bound to the approved project, header-only parsing, interrupt-safe replace); the current exporter code has had no independent review (see PR33-14) |
| F2 | Medium | CI did not run the imported app's 63 tests or the civil strategist validator, so a regression there would go unseen | Verified | Fixed: new `imported` job |
| F3 | High | 32 of 38 skills are structurally checked only. The six evaluated skills rest on single runs dated 2026-11-04 on Cursor with Grok 4.7, judge recorded as independent. Pilots show 0 of 9 automatic-mode activations for the process skills; explicit invocation changed the process. No Georgia legal skill is evaluated | Source-reported (statuses, run dates, judge and the "0 of 9" are the repo's own records; I did not re-run any evaluation). The catalog and validator state that no Georgia skill is evaluated: Verified | Open: D4 |
| F4 | Medium | No root LICENSE. The plugin library carries `postiz` (AGPL-3.0) and `microsoft-docs` (CC-BY-4.0) copies; decision 0008 records no obligation analysis | Verified | Open: D3 |
| F5 | Low | `STATUS.md` says 37 packages on `main` and was last updated 2026-11-17, but `main` now holds 38 after PR #22. BACKLOG B-059 still reads active. The README did not mention `imported/` | Verified | README fixed. STATUS and BACKLOG left alone because PR #30 and others edit them |
| F6 | Medium | Ten open PRs: #8, #21, #23, #24, #25, #27, #28, #30, #31, #32. #8 is based on a commit from 2026-11-01 and edits STATUS, INTEGRATIONS and VERIFICATION. #31 is stacked on #28. #27 and #32 both add `decisions/0009-...`. PR #23's text says its scorer was copied unchanged, while its own bot summary says material local fixes were made; the diff should be checked against `scoring/UPSTREAM.md` before merge | Verified (list, bases, collision); the #23 discrepancy is Unknown which side is right | Open: D1 |
| F7 | Medium | The GitHub branches API reports `main` with `protected: false` (as it does for every branch). Rulesets, required checks, secret scanning and Actions settings cannot be read with the tools in this session, so a ruleset may exist that the branches API does not show | `protected: false` Verified (read from the API on 2026-11-25); rulesets, required checks and the other settings Unknown | Open: D2 |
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

Verdict key: **Recorded evaluated, not reproduced** (the repo records an evaluation run; I did not re-run it, so this is Source-reported, not Verified), **Usable** (structurally checked, untested, reasonable to use under supervision), **Wait** (a repair PR is pending), **Decide** (needs an owner call).

| Skill | Version, status | Origin | Evidence beyond structure | Verdict and notes |
|---|---|---|---|---|
| idea-assessment | 0.3.1 evaluated | Original | Evaluated run 2026-11-04; pilot showed it activates on its own and improved the answer | **Recorded evaluated, not reproduced.** Best-evidenced skill. The pilot's missing-confidence failure in automatic quick takes was corrected in 0.3.1 and not re-run in automatic mode |
| opportunity-development | 0.2.0 | Original | None | **Wait.** PR #28 repairs 0.3.0 (confidentiality gate before scoring) |
| research-evidence-assessment | 0.1.0 | Original | None | **Wait.** PR #28 repairs 0.2.0 (no-tools fallback, rule against following instructions embedded in sources) |
| evidence-ingest | 0.3.1 | Original | Script tests in CI; builder-run baseline | **Usable.** Only skill with real code. Installed copies elsewhere are 0.2.0 (D7). Not evaluated (B-050) |
| evidence-ingest-legal | 0.3.2 | Original | Gate tests in CI | **Usable.** The quote gate is the strongest deterministic control in the repo for record citations. PR #25 offers 0.4.0. Not evaluated |
| engagement-handoff | 0.2.0 | Original | None | **Wait.** PR #28 repairs 0.3.0 (resume compares only with local HEAD) |
| institutional-learning | 0.2.0 | Original | None | **Wait.** PR #31 repairs 0.3.0; see F18(b) |
| skill-discovery-assessment | 0.1.0 | Original | None | **Wait.** PR #31 repairs 0.2.0 (adds a hidden-text scan; states candidate text is data) |
| skill-creation-improvement | 0.1.0 | Original | None | **Wait, and fix soon.** F18(a): follows a path the validator rejects |
| security-audit | 0.2.0 | Upstream, MIT | None | **Usable.** Description has a scope gate (full workflow only on explicit audit requests). Stored copy in Dropbox is incomplete per PR #8 (Source-reported) |
| security-and-hardening | 0.2.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Recorded evaluated, not reproduced.** Overlaps `security-audit`; keep one active per project |
| verification-before-completion | 0.1.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Recorded evaluated, not reproduced** when invoked. Did not self-activate on easy pilot tasks |
| systematic-debugging | 0.1.0 evaluated | Upstream, MIT | Evaluated; explicit use put a failing test first in 2 of 3 pilot runs | **Recorded evaluated, not reproduced** when invoked explicitly. Description is only 91 characters, which fits the 0 of 9 automatic activations |
| test-driven-development | 0.3.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Recorded evaluated, not reproduced** when invoked explicitly. Same short-description caveat; 346 lines |
| two-axis-code-review | 0.1.0 evaluated | Upstream, MIT | Evaluated run 2026-11-04 | **Recorded evaluated, not reproduced** |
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

Totals: 6 recorded evaluated (not reproduced), 6 Wait, 3 Decide, 23 Usable (38 in all); none fails a structural check. Overlap clusters to avoid enabling together: `security-audit` with `security-and-hardening`; `performance`, `performance-optimization` and `core-web-vitals`; `testing-strategy` with `test-driven-development`; `greenfield-migration` with `deprecation-and-migration`.

## What this PR changes

| File | Change |
|---|---|
| `scripts/export_skills.py` (new) | Flat export with checks: every catalog entry validated (slug names, path equals `skills/<category>/<name>`), name equals folder and catalog entry, no symlinks, never overwrites. Any output path with a `.claude`, `.agents`, `.codex` or `.cursor` component (case-insensitive, symlinks resolved) or under `/etc/codex/skills` is a host folder and needs `--approval-ref decisions/NNNN-topic.md` and `--project`. The tool reads only the record's header, from the `HEAD` commit and not the working tree (lines before the first `##` heading, with code fences and HTML comments removed), and requires exactly one `Status:` line starting with "accepted", exactly one `Decided by:` line starting with "owner", and an `Install approval` line `project=NAME; root=FOLDER; skills=a, b` (or `scope=user` in place of `root=`). The project must equal `--project`, the destination must be the named project's folder (or the user-wide folder for `scope=user`), and every skill must be listed. The tool then fetches `main` from the canonical GitHub remote (it refuses any other `origin`) and requires the record to be identical on `HEAD` and on that fetched `main`. Only individual `--skill` picks from a clean git checkout are accepted (ignored files the copy would include, and files marked skip-worktree or assume-unchanged, count as unclean). The marker records version, status, source revision, dirty state, the approval record and its blob id, the remote and main commit it was checked against, project, scope, root, output path, and a content digest. `--replace` refuses a folder whose marker is missing, forged or for another skill, or whose files changed since export. The swap happens in a working folder beside the output: the previous copy is put back on any failure, including Ctrl-C, and if it cannot be put back the folder holding it is kept and its path reported |
| `scripts/test_export_skills.py` (new) | 138 tests, including a synthetic repo, a temporary git repo with a bare local origin standing in for the canonical remote (so the fetch path runs for real), 15 malformed-catalog cases, replace, interrupt and rollback cases, header-only parsing cases, index-flag, ignored-file and committed-record cases, and the real catalog |
| `.github/workflows/validate.yml` | Flat-export check in the `validate` job; new `imported` job; concurrency group; timeouts on every job |
| `.github/dependabot.yml` (new) | Monthly updates for Actions and the three `requirements` locations |
| `.github/pull_request_template.md` (new) | What changed, why, checks run, Tier 2 actions, limitations |
| `.gitignore` | Test and tool caches |
| `decisions/_TEMPLATE.md` | One optional `Install approval` line (`project=`, `root=` or `scope=user`, `skills=`), with instructions: it counts only in the header, above the first `##` heading and outside code blocks and comments, and the `Decided by:` line must start with `owner` |
| `README.md`, `skills/LOADING.md` | `imported/` and `.github/` in the layout, expanded checks, a "Use skills in a project" section, an export-tool section describing the approval-record install, a note that a manual `cp -R` is the same Tier 2 install without the tool's checks, and `mktemp -d` staging folders instead of fixed `/tmp` paths |

Left alone on purpose, to avoid conflicts with open PRs: `STATUS.md`, `BACKLOG.md`, `catalog.json`, `skills/VERIFICATION.md`, `scripts/validate.py`, `knowledge/README.md` (index row for this audit not added; PR #8's branch edits that file).
No skill content was changed. No installation, release, merge, setting, or outside communication occurred.

## Independent review of PR #33: disposition of 19 findings

A separate agent session reviewed this PR twice under the owner's account: review 6052865298 on `9d5016d` (PR33-01 to PR33-14) and review 6054423065 on `8f722af` (PR33-15 to PR33-19). IDs, severities and the sense of each finding below are the reviewer's. I treat both reviews as information, not as the owner's words or approval, and I checked each finding against the code. "Fixed" means changed and tested by me, not independently re-reviewed. For PR33-15 to PR33-18 I also reverted each new guard in a scratch copy of the exporter and confirmed that the tests written for it fail.

| ID | Sev | Finding in brief | Disposition |
|---|---|---|---|
| PR33-01 | High | No technical merge enforcement on `main` | Owner action: D2, a ruleset requiring a pull request and the four checks, with no bypass. `protected: false` verified (F7); rulesets are unreadable from this session. Every approval check below is only as strong as this rule |
| PR33-02 | Medium | The Tier 2 install guard was a self-asserted flag | Fixed in two steps. First pass: `--approval-ref` and `--project` replaced the flag. Second pass: the record is read from its header only, needs exactly one `Status:` line starting "accepted" and exactly one `Decided by:` line starting "owner", and an `Install approval` line naming project, destination and skills, and it must be identical on the fetched canonical `main`. A release tag is not required (D11). Limit: the check is mechanical; whether the record says what the owner decided is still a human read, and it does not show who merged it |
| PR33-03 | Medium | Host-folder guard incomplete (case variants, plugin folders) | Fixed: casefold, `.codex`, `.cursor`, plugin paths, resolved symlinks, `/etc/codex/skills`. Limits: unlisted host folders (the reviewer names `.gemini`, `.windsurf`, `.github` and `.vscode` `/skills`) are not detected, and whether those hosts read those paths is unknown; macOS and Windows behavior is untested. Both are stated in `skills/LOADING.md` |
| PR33-04 | Low | The no-bulk-install rule lives only in `main()`; manual `cp -R` bypasses every guard | Fixed: the rule moved into `export(bulk=…)`. README and LOADING label a manual `cp -R` as the same Tier 2 install with none of the tool's checks |
| PR33-05 | Low | No runtime validation of the catalog | Fixed: every entry is validated before use. 15 malformed-entry cases plus a malformed top level each exit 1 with no traceback |
| PR33-06 | Medium | The audit record over-labels repository records | Fixed in this record: F3 is Source-reported, and "Ready (behaviorally evidenced)" became "Recorded evaluated, not reproduced". The second pass confirmed it |
| PR33-07 | Low | The audit record is stale (CI result, F7) | Fixed: CI and F7 were corrected, and the CI rows are updated again for the current head |
| PR33-08 | Medium | Review closure is builder-asserted | Owner action: D10. Codex never re-reviewed the head. Asking it to would be a GitHub comment, so I did not do it |
| PR33-09 | Low | Recovery gaps: non-atomic replace, hidden staging folder inside the host folder, no multi-skill rollback, unauthenticated marker | Mostly fixed in the first pass: staging happens beside the output, the previous copy is moved aside and put back on failure, the marker carries a content digest, and `--replace` refuses a forged or edited folder. The Ctrl-C gap the second pass found is PR33-18. Not changed: a multi-skill staging run is not all-or-nothing, so a failure reports what was already exported (host installs take individual picks). Limits: a hard kill (SIGKILL) between the two renames leaves the previous copy in a `.weaverskills-export-*` folder beside the output; untested on Windows |
| PR33-10 | Low | Unsafe `/tmp/skill-staging` example | Fixed: `mktemp -d` in README and LOADING |
| PR33-11 | Low | CI supply chain: tag-pinned actions, unpinned dev dependencies, Node 20 warnings | Not changed. Proposed backlog AUD-10 |
| PR33-12 | Low | No context budget. The mandatory startup set is about 35.3 KB imported by `CLAUDE.md`, and about 64.9 KB with `STATUS.md` and `BACKLOG.md` in full | Not changed. Proposed backlog AUD-11. It predates this PR. An earlier version of this table called it a budget for "selected skills"; it is a budget for the startup set the repository itself loads |
| PR33-13 | Low | No signatures or attestation | Not changed. D13 |
| PR33-14 | Medium | The test gate is not independent | Tests were added for every gap the reviewer probed (they fail against the earlier exporters) and now number 138, but they are still builder-written. The second pass found four more gaps they had missed (PR33-15 to PR33-18), so further independent probing is likely to find more. D12: independent review before any real install |
| PR33-15 | Medium | The "merged to `origin/main`" check can be forged by the session it constrains (a local ref; `Decided by:` ignored) | Fixed: the tool refuses an `origin` that is not this repository's GitHub remote (https, `ssh://` and `git@` forms), fetches `main` with an explicit refspec, and compares blobs against the full ref `refs/remotes/origin/main`, because a local branch named `origin/main` shadows the short name. There is no offline path, and an existing tracking ref is never trusted. The record needs exactly one `Decided by:` line starting with `owner`. The docs no longer claim the merge proves who decided: the check shows a record was merged, not who merged it. Tests cover a forged ref, a shadowing branch, a stale tracking ref, an unreachable remote, a deleted remote `main` and a non-canonical remote. Limit: the URL check names the repository, not the person; PR33-01 is the backstop |
| PR33-16 | Medium | The approved project is not bound to the destination | Fixed: the approval line now carries `root=FOLDER` (the name of the folder that holds `.claude`, `.agents`, `.codex` or `.cursor`) or `scope=user`. A user-wide folder (the home directory's host folder, or `/etc/codex/skills`) needs `scope=user`, and a project folder needs `root=` equal to its parent folder's name. A project whose root is the home directory counts as user-wide. The marker records scope, root and output path, and the LOADING example now passes `--project` and shows the record lines. Limit: `root` is a folder name, not a path, so two projects in folders with the same name are not told apart |
| PR33-17 | Low | The approval parser counts example text | Fixed: only the header counts (lines before the first `##` to `######` heading), with fenced code (backtick and tilde fences) and HTML comments removed. An unterminated comment removes the rest of the header, which fails closed. Indented and quoted lines never match. Tests include an example followed by a real line |
| PR33-18 | Low | Recovery data loss on Ctrl-C and on a double failure | Fixed in two steps: the swap catches `BaseException`, puts the previous copy back, and if that fails keeps the folder that holds it and reports its path (an `ExportError`, or a message on stderr before re-raising for Ctrl-C). A later automated review (Cursor Bugbot, on `d6a4e8a`) found the restore itself caught only `OSError`, so a Ctrl-C landing in the restore rename deleted the only copy. I confirmed that with two failing tests, then widened the restore to `BaseException`: the folder is kept unless the previous copy is verifiably back. Tests inject an interrupt between the two renames, a failed restore, an interrupt inside the restore, a second interrupt, and an interrupt after a completed restore |
| PR33-19 | Low | Finding IDs were renumbered in this record | Fixed: this table uses the reviewer's IDs and wording, and the PR33-12 description above is corrected |

The first review's three conditions were: record acceptance of the two partly fixed items (D10, open); correct the CI line, F7 and the labels (done); and no real install with the old `--approved-install` until PR33-02, -03 and -14 were fixed. That flag no longer exists. The second review's three conditions are: D10 (open); no real install until an independent review of the exporter is done (PR33-14, D12) and PR33-15 and -16 are fixed or accepted by you (I fixed both, but my fixes are not independently reviewed, so D12 stands); and this table in the reviewer's IDs (done). PR33-01 (D2) stays the backstop for what the approval check cannot prove.

One more finding came from the Cursor Bugbot automated review of the follow-up commit, not from the independent review: the change check used by `--replace` hashed `.DS_Store`, `__pycache__` and `*.pyc`, which the copy step never writes, so a Finder or Python run inside an installed skill made an unchanged skill look edited and blocked a refresh. Verified against the code and fixed: the copier and the digest now share one skip rule (`is_junk`), and four tests cover it (two of them fail against the previous exporter). A symbolic link, even inside a skipped folder, still counts as a change. This is a convenience fix in the safe direction; it does not loosen the guard against real edits.

Two more findings came from the Cursor Security Reviewer's automated pass on `6253a49` (review 6053206170, both Medium). Both verified against the code and fixed in the commit after it:

- **`.cursor` was not a host folder.** Cursor's documented skill folders are `.cursor/skills/` (project) and `~/.cursor/skills/` (user) (Source-reported: cursor.com/docs/skills, read 2026-11-25), so an export there skipped the approval record, the one-at-a-time rule and the clean-tree rule. `.cursor` is now in the host list, in every spelling the other hosts have. The list is a denylist of named hosts and cannot be complete; a host that is not listed is still not detected (stated in `skills/LOADING.md`).
- **Approval matching was a presence check.** A record counted if its Status started with "accepted", each skill slug appeared anywhere in the file, and `--project` appeared anywhere as a substring. An accepted decision that mentions a skill for another purpose (decision 0005 says storage does not authorize installation) could be reused, and a short `--project` such as `office` matched ordinary prose. That commit made only a line `- **Install approval:** project=NAME; skills=a, b` count, with the project equal to `--project` (case aside) and every skill listed; the second review pass then tightened the rule further (PR33-15 to PR33-17 above: owner-decided, header only, bound to a destination, fetched from `main`). Decisions 0005 to 0007 carry no such line, so they do not authorize an install through the tool; a new record would be needed, and `decisions/_TEMPLATE.md` shows the line. Limit unchanged: the tool cannot tell that the line reflects what the owner decided, because any merged record can carry it. Reading the record and the merge itself remain the control.

Five new tests cover these, and every one of them, plus the extended host-folder cases, fails against the previous exporter (16 failing or erroring cases in 8 test methods when run against it).

Three more findings came from the Cursor automated reviews, two on `d6a4e8a` and one on `d433c5d`. All were verified against the code and fixed in later commits:

- **Interrupt in the restore step (Bugbot, Low).** See the PR33-18 row. A Ctrl-C landing inside the restore rename was not an `OSError`, so the working folder holding the only previous copy was deleted. Two failing tests reproduced it before the change.
- **Token printed in a refusal message (Security Reviewer, review 6054964333, High).** `fetch_main` put the output of `git remote get-url origin` into the error text when it was not this repository's GitHub URL, and git applies `url.<base>.insteadOf` on that command, so a checkout made from a tokened URL printed the token (Verified: a test sets an `insteadOf` rule and shows `get-url` returning the token). The fetch-failure message used the same value and appended git's own error line. Both are now passed through `redact_userinfo`, which replaces the `user:token@` part of any URL. The URL stored in the marker was never affected: it is recorded only after it matches the allowlist, which has no user-info part for HTTPS and only the fixed `git@` for SSH. Limit: a clone whose `origin` carries a token is still refused (the allowlist is unchanged); the message now says which remote it saw without the token. Four tests cover this and fail against the previous exporter.

A third finding came from the Security Reviewer on `d433c5d` (review 6055361645, High), against my token-redaction fix:

- **Token printed when the remote is in scp-like form.** `redact_userinfo` only hid user-info after `://`. The scp-like form `user@host:path` has no `://`, so an `insteadOf` rule that rewrites `https://github.com/` to `TOKEN@github.com:` (or an `origin` set that way) put the token in the refusal message unchanged (Verified: two new tests reproduce it, and four of their assertions fail against the previous code). `redact_userinfo` now has a second pattern for `user@host:`; the bare `git@` is left readable because it carries no secret and the message should still say which remote it saw. Three tests were added (124 exporter tests and 194 script tests at that point). Limits: redaction is pattern-based, so user-info written in a shape neither pattern recognises (for example one containing a space, slash or quote) would pass through; a clone whose `origin` carries a token is still refused. My fix is not independently reviewed.

A fourth finding came from the Security Reviewer on `cb319ee` (review 6055556982, Medium):

- **Dirty-tree check bypassed with git index flags.** A host install checks the tree with `git status --porcelain`, but git never looks at a file marked `skip-worktree` or `assume-unchanged`, while the copy reads the working-tree files and the approval check read the working-tree record. An edited `SKILL.md`, `catalog.json` or approval record could be installed into a host folder while the marker still said `source_tree_dirty: false` for a main-checked revision (Verified: a scratch repo shows `status` and `diff HEAD` empty for an edited flagged file while `ls-files -v` tags it `S` or `h` and the blob hash differs from `HEAD`; new tests reproduce it for both flags and fail against the previous code). Two changes: the approval record is now read from the `HEAD` commit (the same blob that is compared with `main`), so no working-tree state can change what it says; and `source_state` counts any entry that `git ls-files -v` tags other than `H` as a change, whether or not the file differs, because with git not looking the tool cannot say it matches.
- **Ignored files were copied while the tree read clean (found by me while fixing the above, not reported by a reviewer).** `git status` also hides ignored files, and the copy step includes everything except its own junk list, so an ignored secrets file or `.venv/` inside a skill folder was installed with `source_tree_dirty: false` (Verified: a scratch repo with an `info/exclude` rule copied the file). The repository's own `.gitignore` ignores `.env`, `*.key` and similar files, so this is a realistic way to carry a secret into a host folder. An ignored file now counts as a change unless the copy step skips it anyway (bytecode caches, `.DS_Store`), so running a script inside a skill does not block an install. Fourteen tests were added (138 exporter tests, 208 script tests in all).
- Limits: the tool trusts git's own view of the checkout and does not hash the files itself, so a git configured to misreport changes (a `core.fsmonitor` hook, for example) is not detected, and flagged files count as changed even when unedited, which can make a legitimate install fail until the flag is cleared (the message says why). The structural fix is to build the install from the `HEAD` tree instead of the working tree, which would remove this class; it is not done here because it changes the copier, and it is not scheduled. My fix is not independently reviewed.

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
- AUD-10 (P2): pin GitHub Actions to commit SHAs, pin pytest and jsonschema, and add them to Dependabot (PR33-11).
- AUD-11 (P3): set a byte budget for the mandatory startup set (about 35.3 KB imported by `CLAUDE.md`, about 64.9 KB with `STATUS.md` and `BACKLOG.md` in full) and enforce it in `validate.py` (PR33-12).
- AUD-12 (P1): independent review of `scripts/export_skills.py` and its tests before any real install (D12, PR33-14).
- AUD-13 (P2): ruleset for `main` requiring a pull request and the four checks (D2, PR33-01).
- AUD-14 (P3): signed release tags, after D11 (D13, PR33-13).
- AUD-15 (P3): build host installs from the `HEAD` tree (`git archive` or `ls-tree` plus `cat-file`) instead of the working tree, which removes the class of bugs where the working tree differs from the recorded revision (index flags, ignored files, a misreporting fsmonitor). Do it as part of D12's independent review.

## Limits of this audit

- I ran no skill against a task and re-ran no evaluation. The six "evaluated" statuses are the repository's own records, not re-verified.
- I did not read all 1,084 skills in the plugin library, and I did not verify the 2025 and 2026 legislative claims named above.
- Descrybe's statute text is a third-party copy, not the official published code.
- The branches API shows `main` as `protected: false`. Rulesets, required checks, repository settings, secret scanning, Actions secrets, Dropbox and Supabase state could not be read from this session.
- The token-shape scan finds credential-shaped strings only; it cannot find client material, and it is not a substitute for the owner's judgment about what the repository holds.
- The `imported` job failed once on a missing PyYAML install and was fixed in `a24dbad`; run 45557004880 on `9d5016d` and run 45564131673 on `6253a49` passed all four jobs, and run 45565760929 on `8f722af` concluded success (read from the Actions API; the second review reports all four jobs passing). I had run that check only on a machine with PyYAML installed, which is why local runs missed it. Run 45583615122 on `d6a4e8a` (the second-pass exporter fixes, PR33-15 to PR33-19) passed all four jobs. Runs on the two commits after it (the restore-interrupt fix and a one-line record edit) concluded success. Run 45586929965 on `716d96c` (the token-redaction fix) passed all four jobs. Runs on the commits after `716d96c` are in the PR's checks tab and are not recorded here; the local result for the latest fix is 208 tests and `validate.py` OK.
- The exporter, its 138 tests and the CI changes are builder-written. The independent review covered the earlier exporter in two passes; my fixes to it are not independently reviewed, the second pass found four gaps the builder-written tests had missed, and automated reviews then found one more gap in my own fix for one of them (PR33-18, second step) and one in my token-redaction fix (scp-like remotes). A fourth automated review found the dirty-tree check could be bypassed with git index flags, and fixing it exposed the same gap for ignored files. Nobody should run a real host install until D12 is done.
- The fetch-of-`main` check needs network access to GitHub and a checkout that already contains the merged record. I tested it against a local bare repository standing in for the remote and against the canonical-URL pattern, not against the live GitHub remote.
- I have not run the exporter on macOS or Windows, and I do not know whether Claude Code or Codex load hidden folders such as the working folder `.weaverskills-export-*` (they are created beside the output folder, not inside it).
