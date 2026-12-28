# CI, supply-chain and document-hygiene tools: search, trial runs and findings

Date: 2026-12-22. Target: `main` at `b5345c53033081e292a08cfbaeaf9664325ed3f6` (merge of PR #154), checked out as a detached scratch worktree. Nothing was pushed, opened, commented on or changed in any repository or setting. All tools ran offline against the scratch copy, except the downloads needed to install them.

Evidence labels follow `foundation/OPERATING.md` section 9. **Verified** means I ran the tool or read the file and say how. **Source-reported** means a README, tool doc or search result says so and I did not confirm it.

## 1. Result in brief

- **Adopt (recommended):** zizmor, actionlint (with shellcheck), gitleaks, lychee (offline, with fragment checking), and a small custom Vale style that encodes `foundation/STANDARDS.md` section 6. Each one adds a check that `scripts/validate.py` and `.github/workflows/validate.yml` do not do today. Section 4 gives the reasons.
- **B-211 can be done now.** Both action tags in `validate.yml` exist; the full SHAs are in section 3.
- **Real defects found:** 8 unpinned action references (the B-211 issue); no `persist-credentials: false` on 4 checkouts; no Dependabot cooldown; one shellcheck info; an archived workflow with no `permissions:` block; 8 Markdown tables that render wrongly. No secret was found anywhere. All 13 gitleaks hits and 45 trufflehog hits are false positives or third-party documentation examples. Section 5 has the list.
- **Not possible in this session:** OpenSSF Scorecard, harden-runner, pinact, ratchet, frizbee, zizmor's online audits, and external (internet) link checking. The reasons are in section 6.

## 2. Tools compared

Metadata comes from the GitHub search API (`gh api -X GET search/repositories -f q="repo:<owner>/<repo>"`), which this session could reach. `repos/<owner>/<repo>` and `releases/latest` were refused (403: "GitHub access to this repository is not enabled for this session"), so the version column gives the version I installed, from PyPI, the Go module proxy, crates.io or npm, or from a `git clone` of the tag.

| Tool | Repo | Stars / license / last push / archived | Version used (how obtained) | Ran? | Adds over validate.py + workflow | Verdict |
|---|---|---|---|---|---|---|
| zizmor | zizmorcore/zizmor | 7371 / MIT / 2026-12-22 / no | 1.33.1 (PyPI wheel into a venv) | Yes, `--offline` | Workflow security audits (pinning, credential persistence, injection, permissions, Dependabot config). None exist today | **Adopt** |
| actionlint | rhysd/actionlint | 4502 / MIT / 2026-07-16 / no | v1.7.12 (`go install`, checksum checked against sum.golang.org) | Yes | Workflow syntax, expressions and `run:` scripts (through shellcheck 0.12.0 from `shellcheck-py`). None today | **Adopt** |
| gitleaks | gitleaks/gitleaks | 32013 / MIT / 2026-12-09 / no | v8.30.1 (`go install`, sum.golang.org) | Yes, history and tree, `--redact=100` | Scans the **git history**, has more than 150 rules, and finds key types the validator does not know (section 5.3) | **Adopt** (history scan, or in place of the regex list) |
| trufflehog | trufflesecurity/trufflehog | 30278 / AGPL-3.0 / 2026-12-21 / no | v3.100.2 (`git clone` of the tag at `1b6c76a7`, then `go build`; `go install` fails because of replace directives) | Yes, `--no-verification --no-update` | Like gitleaks. Its strength, live key verification, needs network access to each provider, so offline it is mostly noise here (45 false positives) | Do not adopt now; AGPL; heavy (187 MB binary) |
| poutine | boostsecurityio/poutine | 548 / Apache-2.0 / 2026-12-14 / no | v1.1.7 (`go install`) | Yes, `analyze_local` | Pipeline-attack rules (injection, untrusted checkout, self-hosted runners). The root workflow passed all 13 rules | Optional; overlaps zizmor |
| ghalint | suzuki-shunsuke/ghalint | 269 / MIT / 2026-12-22 / no | v1.6.0 (`go install`) | Yes | Policy linter: SHA pins, per-job permissions, `persist-credentials` | Optional; overlaps zizmor and is more opinionated |
| check-jsonschema | python-jsonschema/check-jsonschema | 362 / Apache-2.0 (NOASSERTION in API) / 2026-12-21 / no | 0.40.0 (PyPI) | Yes, built-in schemas | Schema validation of the workflow and `dependabot.yml`. Both passed | Optional (actionlint covers workflows) |
| yamllint | adrienverge/yamllint | 3504 / GPL-3.0 / 2026-09-19 / no | 1.38.0 (PyPI) | Yes | YAML style only | Skip |
| lychee | lycheeverse/lychee | 4232 / Apache-2.0 / 2026-12-21 / no | 0.24.2 (`cargo install --locked` from crates.io) | Yes, `--offline --include-fragments` | Checks **#fragments** (in-page and cross-file), reference-style links and HTML `<a href>`. The validator checks none of these (section 5.4) | **Adopt** |
| markdown-link-check | tcort/markdown-link-check | 722 / ISC / 2026-10-22 / no | 3.15.0 (npm) | Installed, not run | Mostly checks external URLs; lychee covers the same ground | Skip |
| markdownlint-cli2 | DavidAnson/markdownlint-cli2 | 1012 / MIT / 2026-12-22 / no | 0.25.0, markdownlint 0.42.2 (npm, `--ignore-scripts`) | Yes | Markdown structure. Rule MD056 found real rendering defects; the other rules are mostly style noise (38,302 issues with the default config) | Adopt **only MD056** (table column count), or skip |
| rumdl | rvben/rumdl | 1770 / NOASSERTION / 2026-12-22 / no | — | No | Rust re-implementation of markdownlint (Source-reported) | Not tried |
| Vale | vale-cli/vale | 6563 / MIT / 2026-12-19 / no | v3.32.0 module (`go install github.com/vale-cli/vale/v3/cmd/vale`; reports "master") | Yes | Prose rules. A custom style can encode STANDARDS.md 6.1 and 6.2 (section 5.5) | **Adopt with the custom style only** |
| Vale styles proselint, write-good, Microsoft | vale-cli/proselint `56d3b01a`, vale-cli/write-good `a3c1d6be`, vale-cli/Microsoft `85090e8e` (git clone) | — | — | proselint and write-good on `foundation/` | Generic prose advice; 533 alerts on 17 foundation files, mostly passive voice and wordiness | Skip as a gate |
| proselint (Python) | amperser/proselint | 4612 / BSD-3-Clause / 2026-09-04 / no | 0.16.0 (PyPI) | Installed, not run (the Vale port was used) | — | Skip |
| codespell | codespell-project/codespell | 2447 / GPL-2.0 / 2026-12-21 / no | 2.4.3 (PyPI) | Yes | Spelling. 364 hits on 1,371 files; nearly all are legal terms or names (`pleas`, `therefor`, `Appling`, `Troup`, `Mapp`, `Otu`, `descriptio personae`) | Skip (too many false positives in a legal corpus) |
| typos | crate-ci/typos | 4254 / Apache-2.0 / 2026-12-17 / no | — | No | Like codespell (Source-reported) | Not tried |
| pinact / ratchet / frizbee | suzuki-shunsuke/pinact (1278, MIT), sethvargo/ratchet (981, Apache-2.0), stacklok/frizbee (188, Apache-2.0) | all pushed in December 2026 | — | No (need the GitHub API to resolve tags) | Rewrite `uses:` tags to SHAs | Use one once for B-211, or do it by hand (section 3) |
| ensure-sha-pinned-actions | zgosalvez/github-actions-ensure-sha-pinned-actions | 55 / MIT / 2026-12-19 / no | — | No (it is an Action) | Fails CI on unpinned `uses:`. zizmor and ghalint already do this | Not needed if zizmor is adopted |
| actions-up | azat-io/actions-up | 672 / MIT / 2026-12-19 / no | — | No | Interactive updater with SHA pinning (Source-reported) | Not needed; Dependabot updates SHA pins |
| harden-runner | step-security/harden-runner | 1323 / Apache-2.0 / 2026-12-18 / no | — | No (it runs inside an Actions runner) | Egress monitoring and blocking during CI runs (Source-reported) | Consider later; it is itself a third-party action |
| OpenSSF Scorecard | ossf/scorecard | 5957 / Apache-2.0 / 2026-12-18 / no | — | No (needs a GitHub token and the API) | Repository posture score (Source-reported) | Run by the owner, or as an Action, if wanted |
| octoscan | synacktiv/octoscan | 276 / GPL-3.0 / 2026-12-15 / no | — | No | Workflow vulnerability scanner (Source-reported) | Overlaps zizmor |
| Nosey Parker | praetorian-inc/noseyparker | 2347 / Apache-2.0 / 2026-02-21 / **archived** | — | No | Secret scanner | Do not adopt (archived) |
| MegaLinter | oxsecurity/megalinter | 2681 / AGPL-3.0 / 2026-12-22 / no | — | No | Runs dozens of linters at once | Too broad for this repository; AGPL |

Keyword searches run (Verified, with `gh api -X GET search/repositories -f q='<terms>' -f sort=stars`): "github actions security linter", "github actions static analysis workflow", "pin github actions sha", "secret scanner git history", "markdown link checker", "markdown linter", "prose linter", "plain language linter", "ci cd pipeline security scanner", "spell checker source code", "supply chain security github workflows". The searches surfaced ghalint, actions-up, ensure-sha-pinned-actions, rumdl, textlint and a Vale PlainLanguage style (testthedocs/PlainLanguage, last pushed 2020). Most other hits were small or new repositories with few stars; I did not evaluate them. The raw results are in `<session scratch, not kept>/searches/`.

## 3. Action versions in `validate.yml` and the SHAs for B-211

**Verified** with `git ls-remote --tags https://github.com/actions/<name>` (the REST `git/ref/tags` endpoint was refused in this session). I then fetched each v7 SHA with `git fetch --depth 1` into a bare repository and ran `git cat-file -t`, which returned `commit`. Neither tag has a peeled `^{}` entry, so each tag points straight at the commit.

| Reference in validate.yml | Exists? | Tag points to | Same commit as | Commit date / subject | Runtime |
|---|---|---|---|---|---|
| `actions/checkout@v7` | Yes | `3d3c42e5aac5ba805825da76410c181273ba90b1` | v7.0.1 | 2026-07-17, "prep v7.0.1 release (#2531)" | `node24` |
| `actions/setup-python@v7` | Yes | `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0` | v7.1.0 | 2026-10-21, "Cache upgrade to 6.3.0 (#1370)" | `node24` |

B-211 replacement lines (used 4 times each, at lines 21–22, 47–48, 69–70 and 123–124):

```yaml
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
```

The archive repositories' copies under `imported/repos/` use older tags. Their SHAs are below; I read these with `ls-remote` only and did not fetch them:

- `imported/repos/georgia-criminal-defense-elite/.github/workflows/claude-skill-ci.yml` and `imported/repos/elite-georgia-civil-litigation-strategist/.github/workflows/validate.yml`: `actions/checkout@v4` points to `11d5960a326750d5838078e36cf38b85af677262` (= v4.4.0), and `actions/setup-python@v5` points to `a26af69be951a213d495a4c3e4e4022e16d87065` (= v5.6.0).

Source-reported (GitHub Dependabot documentation, not checked here): Dependabot's `github-actions` ecosystem updates SHA-pinned references and their `# vX.Y.Z` comments, so the existing `.github/dependabot.yml` keeps working after pinning.

## 4. Why these five tools

1. **zizmor.** It is the only tool tried that covered every workflow problem found (pinning, credential persistence, Dependabot cooldown), with few false positives: 20 findings on one workflow and one Dependabot file, all real or informational. It runs offline, installs from PyPI (`pip install zizmor==1.33.1`), and can enforce B-211 so that it stays done. Its offline mode skips the impostor-commit, known-vulnerable-action and ref-confusion audits; those need a GitHub token in CI (Source-reported: zizmor docs).
2. **actionlint with shellcheck.** It catches syntax, expression and shell errors in `run:` blocks before a push. The workflow is large (4 jobs, about 30 steps); today a mistake there is found only when CI fails.
3. **gitleaks.** The validator scans only the current tree, skips files over 2 MB and files that are not UTF-8, and knows 11 key formats. gitleaks scans all history (501 commits) and caught 20 of the 25 synthetic key types, against 11 for the validator (section 5.3). Its findings here were all in third-party cold storage. A `.gitleaks.toml` allowlist for `imported/plugin-library/` would make it quiet on the current tree.
4. **lychee, offline, with `--include-fragments`.** The validator only checks that a linked file exists. A test file showed that lychee also catches broken in-page anchors, broken cross-file anchors, reference-style links and HTML links, and that the validator catches none of those four (section 5.4). On the repository today, lychee found 0 errors in 1,756 internal links, so adopting it now would cost no cleanup.
5. **Vale with a firm style.** `foundation/STANDARDS.md` section 6 has mechanical writing rules: no filler, AI self-reference or promotional phrasing (6.1), and no hedging words such as "might", "should probably" and "hopefully" (6.2). A three-file Vale style encodes them (section 5.5). Generic styles (write-good, proselint, Microsoft) are too noisy to use as a gate.

Suggested order: zizmor and actionlint with B-211 (one workflow PR), then gitleaks as a history check, then lychee, then Vale as a warning-only check on `foundation/`, `decisions/`, `knowledge/` and the root records. Each is a change to the workflow, so it is the owner's decision (the B-211 row already says this).

## 5. Findings on this repository

### 5.1 Workflow and Dependabot (zizmor, actionlint, ghalint, poutine, check-jsonschema)

Commands (Verified, run from the scratch worktree):

```
zizmor --offline --format=plain .github/                    # 20 findings, 4 of them suppressed by default
zizmor --offline --persona=pedantic --format=plain .github/
actionlint -no-color -oneline -shellcheck <venv>/bin/shellcheck .github/workflows/validate.yml
ghalint run
poutine analyze_local . --format pretty
check-jsonschema --builtin-schema vendor.github-workflows .github/workflows/validate.yml
check-jsonschema --builtin-schema vendor.dependabot .github/dependabot.yml
```

| # | Finding | Where | Tool | Class |
|---|---|---|---|---|
| W1 | Actions referenced by mutable tag, not SHA (8 references) | `.github/workflows/validate.yml:21,22,47,48,69,70,123,124` | zizmor `unpinned-uses` (high); ghalint policy 008 | Demonstrated defect (B-211) |
| W2 | `actions/checkout` without `persist-credentials: false` (4 jobs) | `validate.yml:21,47,69,123` | zizmor `artipacked` (help level by default); ghalint policy 013 | Low-risk concern. The token is read-only (`permissions: contents: read`) and no job uploads artifacts. checkout v7 stores the token under `$RUNNER_TEMP`, not in `.git/config` (Verified: v7.0.1 README). Still a one-line fix per job |
| W3 | No Dependabot `cooldown` (4 ecosystems) | `.github/dependabot.yml:5,13,18,23` | zizmor `dependabot-cooldown` (medium) | Optional improvement: waiting about 7 days before taking a new release reduces exposure to a compromised one |
| W4 | `node --test *.test.cjs` has an unquoted glob (SC2035, info) | `validate.yml:115` | actionlint and shellcheck | Minor; `./*.test.cjs` silences it |
| W5 | No job-level `permissions:` | 4 jobs | ghalint policy 001 | Not a defect: the workflow-level `contents: read` already applies to every job. Policy opinion only |
| W6 | Jobs have no `name:` | `validate.yml:17,43,65,119` | zizmor pedantic | Cosmetic |
| W7 | Archived civil-strategist workflow has no `permissions:` block, so it gets the default token scope | `imported/repos/elite-georgia-civil-litigation-strategist/.github/workflows/validate.yml` | zizmor `excessive-permissions` | Defect in the archive repository's own CI. This copy does not run here |
| W8 | Archive workflows use `checkout@v4` / `setup-python@v5` by tag | both `imported/repos/*/.github/workflows/*.yml`, lines 10–13 | zizmor | Same as W1, for the archive repositories |

What passed (Verified): actionlint reported no syntax or expression errors; both schema checks passed; poutine reported 0 failures on all 13 rules for the root workflow (its single hit was a third-party example under `imported/plugin-library/`); zizmor found no template injection, no dangerous triggers and no excessive permissions in the root workflow.

Concern needing validation (Verified by reading the files; no tool flagged it): CI installs floating Python dependency ranges. These are `pytest>=8` and `jsonschema>=4` in `imported/repos/georgia-criminal-defense-elite/requirements-dev.txt`, and `pypdf>=7.2.0,<8` in `skills/research/evidence-ingest/scripts/requirements.txt`. All are installed without `--require-hashes`, and the first file is not in `dependabot.yml`. Only `scripts/requirements.txt` is exactly pinned (`PyYAML==6.0.4`).

### 5.2 Secrets (gitleaks, trufflehog)

Commands (Verified):

```
gitleaks git --redact=100 --no-banner --report-format json --report-path out/gitleaks-git.json .
gitleaks dir --redact=100 --no-banner --report-format json --report-path out/gitleaks-dir.json .
trufflehog git file://$PWD --no-verification --no-update --json --results=verified,unknown,unverified
```

- **gitleaks:** 13 findings in history (500 commits, about 82 MB, 37 s) and the same 13 in the working tree (26 s). All 13 are in `imported/plugin-library/library/` (third-party cold storage), all came in with commit `b51bee2c`, and none was added and later removed. I inspected each one with the token masked (length and character classes only). 12 are false positives: example `"sk-live-abc123..."` strings, `Bearer API_TOKEN` placeholders, Wix page UUIDs, BibTeX keys, ML-KEM algorithm identifiers, and a locally generated lock token in example output. **One needs a look:** `imported/plugin-library/library/fastly-agent-toolkit/skills/fastly/references/compute.md:154`, rule `generic-api-key`. It is a 20-character mixed-case-and-digit value in an example `curl` that creates a Fastly secret-store item. Judgment: this is probably an example value in the upstream Fastly documentation. It is public third-party material, but I did not confirm it, so it needs the owner's attention. The value was not printed.
- **trufflehog:** 45 unverified findings, 0 verified (verification was turned off). All are false positives. 8 are 40-character hex **git commit SHAs** in firm files that the `CloudflareApiToken` detector flags: `BACKLOG.md:146`, `skills/security/security-audit/UPSTREAM.json:4`, `sources/candidates.md:29`, two `reviews/daily/` files, two `engagements/weaver-it/release-v0.1.0/research/` files, and `sources/research/2026-12-21-auditor-survey.md:55`. 4 are placeholder `https://user:tok@github.com` URLs in `scripts/test_export_skills.py:1048,1083` and `skills/LOADING.md:87`. The rest are example connection strings with placeholder passwords, file names and product UUIDs in `imported/plugin-library/`. Running trufflehog without verification gives no value here beyond gitleaks.
- **Result:** no credential was found in the tree or the history (Verified, with the limits above).

### 5.3 Secret-scan coverage compared with `scripts/validate.py`

I generated 25 random credential-shaped strings, in the format of real keys, into a throwaway git repository under the scratchpad. Each tool ran on it: the validator's `SECRET_PATTERNS` (imported from `scripts/validate.py`), and `gitleaks dir`.

| | validate.py | gitleaks 8.30.1 |
|---|---|---|
| Caught | 11 / 25 | 20 / 25 |
| Caught only by validate.py | AWS key ID (the random value used digits that real AWS keys, which are base-32, do not; gitleaks's stricter rule would catch a real one), header-only `BEGIN PRIVATE KEY` line (gitleaks needs the key body), Supabase `sb_secret_` (no gitleaks rule) | — |
| Caught only by gitleaks | — | AWS secret key, Azure storage connection string, Dropbox token, generic `password = "..."`, GitLab PAT, Hugging Face token, npm token, PyPI token, SendGrid key, Slack webhook, Telegram bot token, Twilio key |
| Missed by both | Discord webhook URL, Postgres URL with a password | same |

Other gaps in the validator (Verified by reading `check_secrets` and `committable_files`): it scans only the current tree (no history), skips files over 2 MB (`MAX_SCAN_BYTES`), and silently skips files that are not UTF-8. The validator's own strengths are that it runs everywhere with no binary, it is fast (about 16 s for the whole validator), and its rules are firm-specific (Supabase, Anthropic). Recommendation: keep it, and add gitleaks for history and for the extra rules. A sensible addition to the validator's own list is GitLab (`glpat-`), Hugging Face (`hf_`), npm (`npm_`), PyPI (`pypi-AgEI`) and Dropbox (`sl.`), because the firm's integrations make those plausible.

### 5.4 Links (lychee)

Command (Verified): `lychee --offline --include-fragments --no-progress --root-dir "$PWD" --format json <936 firm Markdown files outside imported/>`. Result: 3,474 links, 1,756 internal links OK, **0 errors**, and 1,718 external URLs excluded by `--offline`.

On a six-link test file (`<session scratch, not kept>/linktest/t.md`), lychee reported 4 errors: a broken in-page anchor, a broken cross-file anchor (`OPERATING.md#no-such-section`), a missing reference-style target and a missing HTML `href`. `validate.check_links` run on the same file returned `[]`. Overlap: both check that a linked file exists; only lychee checks anchors, reference-style links and HTML links. External URL checking was not run (offline constraint).

### 5.5 Markdown structure (markdownlint-cli2) and prose (Vale, codespell)

**markdownlint**, default config, 936 firm files: 38,302 issues. 23,584 are MD013 (line length) and 9,920 are MD060 (table style), which is style noise. The useful rule is **MD056 (table column count)**, with 8 hits that render wrongly on GitHub (Verified by reading each line):

- Paragraph text directly under a table, with no blank line, is absorbed as a one-cell table row: `skills/legal/georgia-criminal-defense-elite/references/practice/04-charging-instrument.md:19`, `.../references/practice/22-trial-strategy-advocacy.md:122`, `.../assets/templates/weekly-improvement-report.md:27` and `:39`, and `.../assets/templates/rev-sentencing-alternatives-worksheet.md:17`.
- An unescaped `|` inside inline code splits a table cell, so the last columns are lost: `skills/integrations/mcp-builder/CHANGES.md:19` (`'stdio' | 'sse' | 'streamable-http'`), and `engagements/weaver-it/README.md:145` (row E-010, 7 cells for a 6-column table). `reviews/daily/2026-12-02-runs/security-and-hardening/run1-transcript.md:157` has the same problem (`-G'password|secret|api_key|token'`).
- MD037 (40 hits) is a false positive: the hits are fill-in blanks (`____`) in templates.

**Vale, custom WeaverSkills style.** The style is at `<session scratch, not kept>/tools/vale/styles/WeaverSkills/`: `Hedging.yml` for STANDARDS 6.2, `Filler.yml` for 6.1, and `LowercaseKeyword.yml` for lowercase "shall" (RULES.md section 7). It ran on 209 firm-record files: every `*.md` outside `imported/`, `skills/`, `sources/`, `reviews/`, `benchmarks/` and `plugins/`. Result: 17 alerts.

- 3 are the rule quoting its own examples (`foundation/STANDARDS.md:72`). Those need an exception comment.
- 1 real hedge: `AGENTS.md:25`, "work that might already be in progress".
- 6 are in pilot transcripts and blinded answers under `knowledge/pilots/2026-11-01-e6-and-harder-pilot/`. Those are recorded outputs and should be excluded.
- 7 are lowercase "shall": `BACKLOG.md:38` (×2) and `knowledge/records/2026-12-22-hb535-enacted-act.md:40,41,71,78`. These are probably quoted statute text, so they are suggestions only.
- 0 filler or promotional phrases.

The generic proselint and write-good styles gave 533 alerts on 17 `foundation/` files (208 passive voice, 155 wordiness, 86 adverbs), which is too many to use.

**codespell**, on 1,371 firm text files, gave 364 hits. Almost all are legal vocabulary or proper names (`pleas` ×76, `Descrybe`, `ALS`, `therefor`, `recuse`, `arbitral`, `Appling`, `Troup`, `Mapp`, `Otu`, `descriptio personae`) or deliberate test typos (`compleetly` in an OCR test, `mian` in an eval case, `Bellweather` in fixtures). It found no real defect worth a gate.

## 6. What I could not do

- **GitHub REST endpoints `repos/<owner>/<repo>`, `releases/latest` and `git/ref/tags/*` were refused (403)** for repositories outside this session. Search API metadata and `git ls-remote` or `git fetch` were used instead. So the "latest release" column was not collected; the versions in the table are the ones I installed.
- **GitHub release binaries could not be downloaded** (`github.com/<owner>/<repo>/releases/...` returned 403), so no published release checksum could be checked. Tools were built from source instead. Go modules were checked against `sum.golang.org` and lychee was built with `cargo install --locked`. PyPI and npm packages were installed without hash pinning; npm ran with `--ignore-scripts`.
- **OpenSSF Scorecard, pinact, ratchet, frizbee and zizmor's online audits** need the GitHub API, and a token for Scorecard, so they were not run. **harden-runner** only runs inside a GitHub Actions job. **Branch protection and other repository settings** were not inspected; they are not readable from here, and changing them is Tier 2.
- **External link checking** was not run, to stay offline.
- **typos, rumdl, octoscan and textlint** were found but not tried.
- The synthetic secret comparison tests whether each tool recognizes a key's shape, not whether it finds real leaks in practice.

## 7. Reproduction

Tools: `<session scratch, not kept>/tools/` (`bin/` holds the Go binaries, `venv/` the Python tools, `cargo-root/bin/lychee`, `npm/node_modules/.bin/`, and `vale/` the configuration and styles). Raw outputs are in `<session scratch, not kept>/out/`. The gitleaks JSON is redacted (`--redact=100`). The trufflehog output is `trufflehog-git.redacted.jsonl`: the `Raw`, `RawV2`, `Redacted` and `ExtraData` fields were removed, and the unredacted file was deleted. The synthetic fixture is in `<session scratch, not kept>/fixture/` and contains only randomly generated strings. The scratch worktree was removed after the runs.
