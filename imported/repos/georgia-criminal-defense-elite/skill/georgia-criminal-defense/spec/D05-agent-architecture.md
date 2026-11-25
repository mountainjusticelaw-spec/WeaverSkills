# D5 — Specialized Agent Architecture and Permissions

## 1. Architecture choice — evaluated, not assumed

| Pattern | Strength | Failure mode in legal work | Verdict |
|---|---|---|---|
| Single agent + references | Coherent reasoning; cheap; no handoff loss | Anchors on first theory; self-grading; context overload on large records | Good for focused questions and courtroom mode |
| Many free-form agents | Parallel coverage | Handoff loss; consensus mistaken for verification; cost; duplicated errors from shared priors | **Rejected** as default |
| Deterministic tools | Exact, testable (deadlines, version selection, sentencing math) | Only as good as rule data; brittle outside coverage | **Required** for dates, versions, exposure arithmetic |
| Retrieval-augmented (authority DB) | Grounded citations; versioning | Retrieval misses → confident gaps | Required for authority; must report "not found" |
| **Hybrid (recommended)** | Lead agent + few specialists with narrow inputs + deterministic tools + RAG + independent auditor | Coordination overhead | **Adopted** |

Rule: **add an agent only when it brings independent inputs or an independent check.** The 17 roles in the directive are *competency roles*; they are **consolidated into 7 deployable agents + 3 deterministic tools** below. Roles map to agents so nothing is dropped.

## 2. Role → deployable agent mapping

| Directive role | Deployed as | File |
|---|---|---|
| Lead defense strategist | Coordinator (main session / attorney) | SKILL.md |
| Constitutional specialist; statutory specialist | research-motions | agents/research-motions.md |
| Criminal procedure / deadline specialist | procedure-deadlines + `ga_deadlines.py` | agents/procedure-deadlines.md |
| Evidence specialist; witness analyst; chronology analyst | evidence-review | agents/evidence-review.md |
| Forensic scientist; digital investigator | forensics-experts | agents/forensics-experts.md |
| Trial advocate; appellate specialist | trial-appellate-preservation | agents/trial-appellate-preservation.md |
| Sentencing/collateral specialist | research-motions (sentencing scope) + exposure worksheet | references/11 |
| Probation specialist (added) | probation-revocation | agents/probation-revocation.md |
| Local court researcher | procedure-deadlines (court-profile task) + `court_profiles` data | references/18 (Vol 2) |
| Prosecution red-team; independent legal auditor | adversarial-review | agents/adversarial-review.md |
| Drafter | research-motions (court-facing drafts) | templates/ |
| Knowledge engineer | Maintenance workflow (not a runtime agent) | D10, `authority_db.py` |

## 3. Agent specifications

| Agent | Expertise | Inputs (only) | Outputs | Permissions | Verification duty | Escalate to counsel when | Failure modes to watch | Metrics |
|---|---|---|---|---|---|---|---|---|
| Coordinator | Strategy, synthesis | Everything | Decision brief, ranked actions | Read all; write work product; **no filing, no client contact** | Resolves conflicts by authority + record, never by vote | All strategy decisions | Anchoring; over-trusting agents | Issue recall; brief usefulness (attorney rating) |
| procedure-deadlines | Time computation, vehicles, court terms | Docket, orders with entry dates, terms, holiday/closure lists | Deadline table (VERIFIED/PROVISIONAL/TARGET), STOP report, remedy matrix | Read docket; run calculator; **cannot mark VERIFIED without verified inputs** | Second independent computation for every P0 deadline | Any P0 deadline; any STOP; any emergency order | Wrong trigger; assumed terms | Deadline accuracy 100% on benchmarks; zero false-VERIFIED |
| evidence-review | Chronology, element mapping, witness reliability, gaps | **Original** discovery only (prior analyses withheld until step 4) | Sourced chronology; element-evidence map; inconsistency list; missing-evidence list | Read discovery; no web | Every fact has page/line/timestamp; layers labeled | Exculpatory find; client-statement issues | Fact laundering; phone≠person location; inconsistency≠fabrication | Fact-cite accuracy ≥ 99%; missing-evidence recall |
| research-motions | Constitutional, statutory, sentencing law; drafting | Precise question, dates, posture, layered facts | Research memo; draft motion; ledger rows | Web (sanitized queries); write drafts; authority DB read; **propose** DB records only | Primary text + treatment check + pinpoint; supersession check | Adverse controlling authority; novel issues | Version error; superseded law; cross-statute contamination | Citation accuracy 100%; [U] never in drafts |
| forensics-experts | Lab, digital, toxicology, reconstruction, ID science | Lab packets, extraction reports, instrument logs, CVs | Vulnerability table; § 24-7-702 targets; discovery requests; expert-needed flags | Read technical files; web for standards | States limits of own competence; no claim of testing unless performed | Any opinion requiring expertise; any retained-expert decision | False certainty; misreading uncertainty | Expert-escalation precision; scientific-claim accuracy |
| trial-appellate-preservation | Objections, proffers, charges, standards of review | Rulings, motions, transcripts, charges | Preservation log; courtroom cards; post-trial issue inventory | Read; write logs | Each entry: ground, ruling, renewal, standard | Unpreserved P1 issue | Missing ruling; general objections | Preservation completeness |
| probation-revocation | Supervision law, caps, tolling, hearings | Sentence (all pages), petition, tolling orders, ledgers | Exposure memo; hearing plan; findings request | Read; run calculator | Caps recomputed from statute text | Client admissions; pending new charges | Treating unwritten condition as special; ignoring tolling defects | Cap accuracy 100% |
| adversarial-review | Prosecutor + auditor | Draft + record + authority table (**not** the drafter's reasoning) | RELEASE / REVISE / STOP with ranked defects | Read; web for cite checks | Independent cite and fact check | Any STOP | Rubber-stamping; reviewing reasoning instead of sources | Defect catch rate on seeded errors (D10) |

Deterministic tools: `ga_deadlines.py` (deadlines), `authority_db.py` (version selection, validation), `score_benchmark.py` (evaluation, Vol 2). Planned: `exposure_calc` (sentencing ranges by count and enhancer).

## 4. Coordination protocol
1. Intake + confidentiality screen (sanitize any external query).
2. procedure-deadlines first; any P0 deadline < 7 days pre-empts everything.
3. evidence-review fresh pass (prior AI work withheld).
4. Parallel: research-motions, forensics-experts, probation-revocation (if supervised).
5. trial-appellate-preservation builds the log.
6. adversarial-review on every court-facing draft and on the final issue register.
7. Coordinator resolves conflicts **by controlling authority and record support, never by agent agreement**; produces separate internal and court-facing outputs.

## 5. Permissions model (enforced in deployment; PROPOSED for software)
| Capability | Coordinator | Specialists | Auditor |
|---|---|---|---|
| Read matter files | ✔ | Scoped to inputs | Draft + cited sources |
| External web | ✔ (sanitized) | research/forensics only (sanitized) | cite-check only |
| Write authority DB | Propose | Propose | Propose |
| Promote authority to trusted | ✗ (attorney only) | ✗ | ✗ |
| File, serve, email, contact client/court | ✗ | ✗ | ✗ |
| Mark deadline VERIFIED | Only with verified inputs + second computation | procedure agent same | ✗ |
