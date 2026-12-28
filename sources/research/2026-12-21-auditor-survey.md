# Audit skills, citation checkers and studies: survey for the independent-technical-auditor — 2026-12-21

Owner request (2026-12-21): search GitHub and other online sources, and determine whether the auditor skill can be improved from others' work. Surveyed by Claude (Opus 5.6) in a cloud session. The report was delivered to the owner as a Claude document. Labels follow foundation/OPERATING.md section 9.

## Result

Patterns only. No text, code or package was taken from any project below. The ideas used in 2.0.0 are listed in [decision 0048](../../decisions/0048-independent-technical-auditor-2.0-and-georgia-legal-skills.md), item 9. Licenses were not checked for every project, so any later reuse of text or code needs its own inspection.

## Method and coverage

- 130 repository searches and 14 searches inside `SKILL.md` files, through the GitHub search API. At most 50 results were kept from each. 3,580 different repositories came up, and 682 matches inside skill files.
- 60 projects were cloned read-only at the commits below, and nothing from them was run.
- **Read closely:** the main rules or a large part of the named file. **Opening pages:** the start of the README or main skill file only.
- Not covered: private repositories, other code hosts, paid legal research tools, issues and pull requests, and most files of each project.
- Statements about a project's own results are **Source-reported**. What a file says at the commit is **Verified** by reading it.

## Studies (summaries read through a research index, not the full papers; Source-reported)

| Study | What it reports |
|---|---|
| SkillsBench, arXiv 2602.12670 | Curated skills raised success from 33.9% to 50.5% on 87 specialized tasks; compact skills did better than exhaustive ones |
| SWE-Skills-Bench, arXiv 2603.15401 | Average gain of 1.2 points over 49 coding skills; 39 made no difference and 3 lowered results |
| Controlled study of the `audit-xls` skill, arXiv 2612.27668 | No gain in finding errors, 15 of 18 against 18 of 18 on naming them, 25.2% higher cost |
| CR-Bench, arXiv 2603.11078 | Iterated review raised recall from 27.01% to 32.76% and cut the signal-to-noise ratio from 5.11 to 1.95 (one model) |
| CIVER, arXiv 2610.36010 | Checking each criticism against a repair cut false positives from 2.14 to 1.65 per pull request |
| Skill-Inject, arXiv 2602.20156 | Models often follow harmful instructions placed in skill files |

## Court and standards sources

| Source | Read | Used for |
|---|---|---|
| Superior Courts of the Appalachian Judicial Circuit, Standing Order Regarding Use of Artificial Intelligence (appalachiancourts.com, PDF), 2026-12-21 | Extracted text of a scan, through a web-reading tool. Applies to filings submitted after May 18, 2026. The signing date was not readable | Reviewing with AI is covered |
| Cherokee County Superior Court order of August 21, 2026 | Not opened; reported by The Expert Record and WSB-TV. **Source-reported** | The same point |
| *Payne v. State*, S26A0459 (Ga. May 5, 2026), on FindLaw | Summary from a web-reading tool; official reporter not opened, citator not run | Invented and misattributed citations both occur |
| GAO audit standards, findings section (gaoinnovations.gov) | The page does not say which edition it reproduces | Criteria, condition, cause and effect |

## Projects

| Project | Commit | Commit date | Read | Used for |
|---|---|---|---|---|
| [1838904818/audit-repo](https://github.com/1838904818/audit-repo) | `479d552d17be6ef2c897819647440d643053ef44` | 2026-08-31 | opening pages |  |
| [abda-dc/rda-framework](https://github.com/abda-dc/rda-framework) | `a96bc9a4e3f81668d1b20c824033d9d672faadc2` | 2026-08-28 | opening pages |  |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | `83021e2be457a9b6679148719c1f6074f0ad975e` | 2026-11-04 | closely | size guidance and paired evaluation: `docs/skill-creation/` |
| [ahussnain58k-droid/Claude-Law-Legal-AI-Verification-Workflow-Skills](https://github.com/ahussnain58k-droid/Claude-Law-Legal-AI-Verification-Workflow-Skills) | `9d4ac8d9e84d17b335e4d3f7ca9edf5a2558d185` | 2026-07-25 | opening pages |  |
| [AlexZio00/sovereign-skills](https://github.com/AlexZio00/sovereign-skills) | `5c57d44299c9cf87d7d0351c5de0e9b9faacc148` | 2026-11-30 | opening pages |  |
| [alibaba/aacr-bench](https://github.com/alibaba/aacr-bench) | `93c953cb5abf6bebe2c24871fd9a8000c865e84d` | 2026-12-10 | opening pages |  |
| [alibaba/skill-up](https://github.com/alibaba/skill-up) | `5622a334c2de888d4dc63d4e2ab1f64a4a81a530` | 2026-12-21 | opening pages |  |
| [alpha-omega-security/scrutineer](https://github.com/alpha-omega-security/scrutineer) | `115f9de6855b5f67b00bf46a0e04357ca994acc6` | 2026-12-21 | closely | counterevidence and facts that would change a result: `skills/critic/SKILL.md` |
| [anthropic-experimental/sandbox-runtime](https://github.com/anthropic-experimental/sandbox-runtime) | `49abe53d05cc28c6de5cf9d556aa397598608ffd` | 2026-12-18 | opening pages |  |
| [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review) | `0c6a49f1fa56a1d472575da86a94dbc1edb78eda` | 2026-02-11 | opening pages |  |
| [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | `4a6c651889c97cc9140580363c73e0eb17379c2b` | 2026-07-23 | closely | reach, update check, who decides, privilege: `legal-builder-hub/skills/skills-qa/SKILL.md` |
| [anthropics/skills](https://github.com/anthropics/skills) | `c82f95bc9d46711013adb11f692bcd915f559ce0` | 2026-12-04 | closely | evaluation grader and analyzer |
| [briiirussell/cybersecurity-skills](https://github.com/briiirussell/cybersecurity-skills) | `b19875422c1388db8c14d91ba7c1f8343e98c48b` | 2026-11-18 | opening pages |  |
| [CaseMark/skills](https://github.com/CaseMark/skills) | `e59de9fef1d36bb567b616ab38daf82833631599` | 2026-12-09 | closely | authority verification wording |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `ff8913ca900023b4b50b7d0db54fb9c321d7d29f` | 2026-12-17 | closely | write isolation, coverage ledger |
| [codearranger/claude-legal](https://github.com/codearranger/claude-legal) | `66ab9d310467813dea68b9c85635ad052be1cf9d` | 2026-12-19 | closely | upstream of several `ga-*` skills |
| [DeadHead04/skillEd](https://github.com/DeadHead04/skillEd) | `c914208a5ec50da6c299630b534fb47aed3f35a8` | 2026-10-30 | opening pages |  |
| [defi0x1/provesec](https://github.com/defi0x1/provesec) | `cc466411c442875edbf50132be752ab83e1a6dee` | 2026-12-15 | closely | evidence gates; needs-validation outcome |
| [ersinkoc/evidence-audit](https://github.com/ersinkoc/evidence-audit) | `2dc800828befe6ba3af6075248386099ea5f7c49` | 2026-11-21 | opening pages |  |
| [facebookresearch/secpriv-skill](https://github.com/facebookresearch/secpriv-skill) | `e791aeaaec2f47b3df457be2db12a53cf2265869` | 2026-12-18 | opening pages |  |
| [fonecc/skill-trigger](https://github.com/fonecc/skill-trigger) | `e786ab127ade2bac41fede98e3b582a7c8750cbd` | 2026-12-21 | closely | trigger overlap |
| [henkaku-center/grade-it-like-an-audit](https://github.com/henkaku-center/grade-it-like-an-audit) | `fd2851c17519a01daf49806fa094599b06efd8d8` | 2026-08-26 | closely | a point no source can settle; limits of repeated reviews: `README.md` |
| [hermes-labs-ai/lintlang](https://github.com/hermes-labs-ai/lintlang) | `f07ecefc6afcfdbe91269b21c550785bef7d5105` | 2026-12-21 | opening pages |  |
| [hyhmrright/brooks-lint](https://github.com/hyhmrright/brooks-lint) | `5853493c493182cbcabfa781727a71c2dae3600b` | 2026-12-22 | opening pages |  |
| [igorsaevets/krokai-law](https://github.com/igorsaevets/krokai-law) | `bd9152d2898a195977d31e28917814a7a9b9bbf9` | 2026-12-17 | closely | altered quotations |
| [intuit/NightFalcon](https://github.com/intuit/NightFalcon) | `4fea7efa6c15c98b779a3fe9182c09e4a0b3b499` | 2026-10-27 | opening pages |  |
| [jslandau/legal-tools](https://github.com/jslandau/legal-tools) | `4d99e5ef6ece667258392e4d7874d1accccf07f4` | 2026-11-24 | opening pages |  |
| [junaidtitan/claude-fleets](https://github.com/junaidtitan/claude-fleets) | `89914bc54db36eb24c0ba14bd36da5a40d24d3a5` | 2026-06-18 | opening pages |  |
| [kirinccchang/citereview](https://github.com/kirinccchang/citereview) | `d07657c0a56d6e57890a3080ccf118c1d9776877` | 2026-05-06 | opening pages |  |
| [kyy-logs/code-review-gate-skill](https://github.com/kyy-logs/code-review-gate-skill) | `a686bc0ca836c9e613ba5b3a5606e1a9befe16ba` | 2026-11-10 | closely | stale-review detection |
| [lawve-ai/awesome-legal-skills](https://github.com/lawve-ai/awesome-legal-skills) | `72a602ac0d7533410e6c525e009fadfcbf3376aa` | 2026-12-21 | opening pages |  |
| [LegalQuants/lq-ai](https://github.com/LegalQuants/lq-ai) | `69263529b7f5caba9cddd132a6af0296ecad5432` | 2026-12-21 | opening pages |  |
| [LegalQuants/lq-plugin-oss](https://github.com/LegalQuants/lq-plugin-oss) | `fa5a6681dc3cc9a08fa9ed48a5fd213057edafa0` | 2026-09-16 | closely | cite-check method |
| [longevitywxz/OmniAgent](https://github.com/longevitywxz/OmniAgent) | `7a3cfa8b977cb4e1bd426cb1c42fc49b4ced398f` | 2026-12-19 | opening pages |  |
| [marin-community/marin](https://github.com/marin-community/marin) | `d7b66dfed6f3f706c2bed9dd11d329dbaecc5ad6` | 2026-12-21 | closely | checker contract before code: `.agents/skills/audit-grader/SKILL.md` |
| [matematicsolutions/awesome-matematic-skills-pl](https://github.com/matematicsolutions/awesome-matematic-skills-pl) | `7e15bbea11c2fb8862a965505d86a7d0de3fd92d` | 2026-11-18 | opening pages |  |
| [metahub-ai/assay](https://github.com/metahub-ai/assay) | `3c174c1b73a020b6fbcfc5a32b526f8b2ee19b48` | 2026-10-03 | opening pages |  |
| [microsoft/waza](https://github.com/microsoft/waza) | `16e605d7b7667fab3aa0c339aad5b3899c0adc5f` | 2026-12-22 | opening pages |  |
| [narcolepticchicken/awesome-legal-benchmarks](https://github.com/narcolepticchicken/awesome-legal-benchmarks) | `3f6b983d8d78efda7c7b6509005e8beffe11ce4e` | 2026-08-05 | closely | legal test catalog |
| [National-Standard-Consulting/wilson](https://github.com/National-Standard-Consulting/wilson) | `29a93966cc06482863e8d340ac542b7481ee9d2f` | 2026-11-29 | opening pages |  |
| [nurasss/releaseguard-micro1](https://github.com/nurasss/releaseguard-micro1) | `cdcd1bb986280b77b33c2576c6a1c93494fc0da1` | 2026-08-31 | opening pages |  |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | `bfed130c03009c410fc7de726759c39fb41a6a6c` | 2026-12-21 | closely | runs with and without the skill |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | `c41a67a6e4a1832d0af964e4880f3f930863f602` | 2026-12-18 | closely | what a skill can reach |
| [okjpg/skill-audit](https://github.com/okjpg/skill-audit) | `6094cee92326a234baf282952f5e3a7f1a51f426` | 2026-04-19 | closely | format checks |
| [OWASP/www-project-agentic-skills-top-10](https://github.com/OWASP/www-project-agentic-skills-top-10) | `c85e0e936ffe3e9cca2b8803850dfd9b9fa14ece` | 2026-12-12 | closely | reach and update checks: `checklist.md` |
| [rakib-nyc/verascite](https://github.com/rakib-nyc/verascite) | `3d593756d100875676ecab8fbde481f1c716a102` | 2026-09-11 | closely | authority not found is not proof of invention: `README.md` |
| [rianprei/opencode-ultrareview](https://github.com/rianprei/opencode-ultrareview) | `507758e41f72cb7f7d694322af6a87a1d2022558` | 2026-10-14 | opening pages |  |
| [rlfordon/citation-verifier](https://github.com/rlfordon/citation-verifier) | `6e63d43bac9d9538533b144089db1cbcee2dfdba` | 2026-10-31 | closely | kinds of citation error: `docs/sc-motion-error-taxonomy.md` |
| [rlfordon/us-citation-verification](https://github.com/rlfordon/us-citation-verification) | `1ce360df9a977c391a880015e9c938e50cdaeebb` | 2026-05-11 | opening pages |  |
| [robcsaszar/crucible](https://github.com/robcsaszar/crucible) | `b6fa2a533cfa6b6c0470bd8299a9c26c55eef138` | 2026-12-13 | closely | refuter method: `agents/refuter.md` |
| [safety-research/petri](https://github.com/safety-research/petri) | `fdafed9477f6a328e7318ae82522c12d854a1366` | 2026-12-21 | opening pages |  |
| [singaraiona/remediation-review](https://github.com/singaraiona/remediation-review) | `6d5b200299302a9a096e7549f7aac0b35decb630` | 2026-07-02 | closely | repair checks: `SKILL.md` |
| [teddytennant/claude-audit](https://github.com/teddytennant/claude-audit) | `a6ab1755ba19c0a5568d19da87d2d75ad2ced1b6` | 2026-11-17 | closely | skeptic pass |
| [Terryc21/skill-reviewer](https://github.com/Terryc21/skill-reviewer) | `bdab864e53dec6e04abc7c9579ce7a7843ac75b5` | 2026-12-20 | opening pages |  |
| [thiccolasscage/Claude_Audit_Plugins](https://github.com/thiccolasscage/Claude_Audit_Plugins) | `6a307994510056f8a98feca90ea41b4b4df74827` | 2026-11-19 | closely | skeptic agent; answer key kept elsewhere: `README.md` |
| [tomsen02/oss-audit](https://github.com/tomsen02/oss-audit) | `41b5dfe17b91b29de7a90396198d5837ff341229` | 2026-09-20 | opening pages |  |
| [trailofbits/skills](https://github.com/trailofbits/skills) | `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` | 2026-12-10 | closely | finding verification: `plugins/fp-check/skills/fp-check/SKILL.md` |
| [trebaud/skills](https://github.com/trebaud/skills) | `ebc97a9b903198bd37ba3f619d41f53b598501b9` | 2026-12-07 | closely | skill audit, never execute |
| [vladimiracunadev-create/claude-skills-toolkit](https://github.com/vladimiracunadev-create/claude-skills-toolkit) | `2c742c6a2b4917c6f3adad06ce00d95c78ee15a5` | 2026-11-03 | opening pages |  |
| [YTruman/better-skill](https://github.com/YTruman/better-skill) | `36612c2674ab32b82aea90ef1d536ea25140f0b9` | 2026-11-04 | closely | skill review checklist |
