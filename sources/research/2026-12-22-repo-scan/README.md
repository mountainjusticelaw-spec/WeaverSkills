# Repository scan for verification and improvement: 2026-12-22 (second survey)

Owner request (2026-12-22): "Conduct additional search and analysis for repos on GitHub and other like sites and use keywords to search for useful repos for additional verification or improvements." Done by Claude in a cloud session, with three research agents working in parallel and the lead session checking their main claims. Nothing here is an owner decision. Evidence labels: [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9.

The first survey of the day ([2026-12-22-verification-tools](../2026-12-22-verification-tools/README.md)) covered legal citations, deadline calculators, Georgia statute data, legal benchmarks, skill linters and grader audits. This survey avoids that ground and covers three themes it left open.

## Contents

| File | Theme |
|---|---|
| `README.md` | Results, checks by the lead session, recommended work |
| [`ci.md`](ci.md) | CI and supply-chain security, secret scanning, link, Markdown and prose checks: 13 tools tried on a scratch copy |
| [`georgia-legal.md`](georgia-legal.md) | 2026 Georgia acts, court-rule text, holiday data, statute-citation parsers |
| [`skills.md`](skills.md) | Agent Skills specification conformance, evaluation harnesses, competing skill descriptions |

The three theme files are the agents' reports as written. Paths to their working files were replaced with `<session scratch, not kept>`; those files are not in the repository.

## Result

1. **The firm's skills now have a way to see 2026 Georgia acts, which the Georgia Code data cannot show.** The General Assembly's own web service (`webservices.legis.ga.gov`, keyless, plain HTTP only) lists every bill of the 2025-2026 session with act numbers and effective dates, and the act PDFs download without a key. Of the 175 general acts signed in 2026, the agent found **51 sections cited in `skills/legal` that a 2026 act amends**. In 27 skill-and-section pairs the skill never names the act. An independent dataset, `Votega/ga-legislation` (commit `87f0e009`, CC-BY-SA-4.0), gives the same 175 acts. Recall is not proven: the parser missed § 9-11-9.1 on its first pass. Full table: [georgia-legal.md](georgia-legal.md).
2. **The repository's CI has five checks worth adding.** These are zizmor (GitHub Actions security), actionlint with shellcheck (workflow syntax and scripts), gitleaks (secrets, including git history), lychee offline (in-page and cross-file anchors) and a three-rule Vale style written for STANDARDS.md 6.1 and 6.2. Each catches something `scripts/validate.py` does not. Run here, none needs cleanup before adoption except the B-211 pins. The details and the defects found are in [ci.md](ci.md).
3. **All 74 skills pass the Agent Skills reference validator** (`skills-ref`, from `agentskills/agentskills` at `83021e2b`), and Anthropic's `quick_validate.py` too. The specification text is unchanged since the revision the firm pinned. The open points are smaller:
   - 17 skills write dollar amounts such as `$1,000`, which Claude Code reads as argument placeholders when the skill runs as a slash command with arguments.
   - Three skill bodies exceed the specification's recommended 500 lines.
   - Three pairs of descriptions are likely to compete for the same request.
4. **UK AISI Inspect** (MIT) is the best harness found for running `evals/cases.md`. It keeps the grader as a separate model role, writes one log per run that could sit under `evals/runs/` (outside the evaluation fingerprint), and has a mock model for offline runs. A dry run of `idea-assessment`'s 15 cases with mock models worked. No model calls were made.

## Checked by the lead session

The lead session re-ran or re-read these claims itself on 2026-12-22 before accepting them:

| Claim | Check | Result |
|---|---|---|
| `actions/checkout@v7` and `actions/setup-python@v7` resolve to the SHAs in ci.md | `git ls-remote` on both repositories | Verified: `3d3c42e5aac5ba805825da76410c181273ba90b1` (= v7.0.1) and `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` (= v7.1.0) |
| zizmor findings | zizmor 1.33.1 `--offline` on `.github/` | Verified: 8 unpinned uses, 4 `artipacked` (no `persist-credentials: false`), 4 Dependabot cooldown |
| gitleaks: no real secret | gitleaks 8.30.1 over full history (500 commits) | Verified: 13 hits, all in `imported/plugin-library`. The one ci.md left open (`fastly-agent-toolkit/.../compute.md:154`) decodes to a 15-character plain-English placeholder; value not printed |
| 74/74 skills pass `skills-ref validate` | Re-ran over every `skills/*/*` folder | Verified: 74 folders, 0 failures |
| `ga-draft-note` and `ga-schedule-hearing` share triggers | Read both frontmatters | Verified: "rule nisi" appears in both (5 and 4 times) |
| `$1,000` at `ga-fulton` `SKILL.md` line 74 | Read the line | Verified |
| HB 295 and SB 447 each enact a different § 36-60-34 | Read both act texts | Verified: HB 295 is on fair market value of real property, SB 447 on building permits; both are titled 36-60-34 |
| HB 1185: "60 days becomes 90" for §§ 15-5A-3 and -4 | Read the act text around § 15-5A-4 | **Corrected.** Section 15-5A-3 is changed only in (a)(1)(A)(xi). In § 15-5A-4 the text as extracted shows a removal period of "60 days" replaced by "one year" and one transfer-petition period of "60" replaced by "90", while another stays at 60 days. The extraction loses strike-through formatting, so read the enrolled act before relying on this |

Not re-checked: the other 49 sections in the 2026-acts table, the holiday comparison, the Vale and lychee results, and the harness dry run. They are Source-reported (agent) until checked.

## Recommended work

These are proposals, not decisions. They are recorded as B-211 (updated with the SHAs) and B-223 to B-228 in [BACKLOG.md](../../../BACKLOG.md).

1. **Pin the actions (B-211)** to the SHAs above and add zizmor, actionlint and gitleaks as CI steps. Optionally add lychee offline and the Vale style. Changing CI is reversible repository work, but adding checks that can fail a build changes what blocks a merge, so the owner should agree first.
2. **Build a 2026-acts check** in the verification-tools folder, using the keyless service or the Votega data. Then review the 27 unnamed-act pairs, starting with:
   - `ga-cobb`, `ga-fulton` and `ga-gwinnett` on §§ 15-5A-3 and -4 (HB 1185);
   - `ga-discovery` and `ga-state-court` on § 9-11-30;
   - `ga-county-courts` on § 15-10-2;
   - `ga-criminal-deadline-sentinel` on § 17-16-2;
   - the strategist on § 36-60-34.

   Re-run when the Code Revision Commission publishes the 2026 supplement.
3. **Court-rule text.** No machine-readable dataset of Georgia court rules exists. The official Uniform Superior Court Rules PDF (2025-03-06 edition) extracts cleanly with 257 rule headings, but it predates the January 2026 order adding Rule 36.19. The official links for the State, Magistrate and Juvenile rules returned 404. `ga-law-references` takes its rule text from the courtrules.net mirror, which mixes AI-written summaries in with the rules. This adds to B-189 and B-191.
4. **Skill descriptions and packaging.**
   - Sharpen the competing pairs `ga-draft-note` / `ga-schedule-hearing`, `ga-draft-order` / `ga-submit-order` and `ga-domestic-relations` / `ga-family-law`.
   - Decide whether to escape `$` amounts in the 17 skills. That changes their evaluation fingerprints.
   - Make `scripts/validate.py` reject a description that is only whitespace.
5. **Evaluation harness.** Pilot Inspect on one skill's cases with a separate judge. That run needs model access, so it is the owner's call (Tier 2 if billable).
6. **For counsel:** whether § 1-4-1(a)(1) makes the federal Washington's Birthday dates (February 16, 2026 and February 15, 2027) legal holidays for deadlines although State offices stay open. Also whether December 31, 2027, which the `holidays` package and `ga-deadlines` both add, is a State holiday; the Governor's 2027 memo does not list it.

## Limits

- No tool was installed in CI or in any consuming project, nothing was pushed except this branch, and no account, token or paid service was used. Tools ran only on scratch copies.
- The GitHub REST endpoints for other repositories (`repos/...`, releases) were refused in this session. Releases and tags were read with the search API, `git ls-remote` and `git fetch`, and tools were built from source. No published release checksum could be checked.
- Not run: OpenSSF Scorecard, harden-runner, pinact, ratchet, frizbee and zizmor's online audits (they need the GitHub API, a token or CI). Also not run: external link checks, and two skill tools the auto-mode permission check blocked (`skillland-io/skill-validator`, `skill-trigger-bench`).
- Open States needs a key, and its bulk files needed a login. The legis.ga.gov JSON API returned 401. The 2026 Special Session was not fetched.
- The amended-section parser reads extracted PDF text. Strike-through and underline are lost, so a section listed as amended can be right while the agent's reading of what changed is wrong, as the HB 1185 check shows.
