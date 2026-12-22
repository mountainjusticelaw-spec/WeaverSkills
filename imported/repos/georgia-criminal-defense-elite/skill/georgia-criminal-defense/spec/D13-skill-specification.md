# D13 — Implementation-Ready Skill Specification

Skill name: **georgia-criminal-defense**. Install: Claude.ai → Settings → Capabilities → Skills → upload zip; Claude Code → unzip to `~/.claude/skills/georgia-criminal-defense/` (optionally copy `agents/*.md` to `~/.claude/agents/`).

## 1. File tree (as built; status)
```
georgia-criminal-defense/
├── SKILL.md                         router + 13 operating rules            BUILT
├── README.md                        install/run                            BUILT
├── references/                      loaded on demand (token economy)
│   ├── 00-authority-ledger.md       every verified/corrected proposition    BUILT (living)
│   ├── 01-issue-spotting-engine.md  13-phase trigger engine                 BUILT
│   ├── 02-research-protocol.md      sources, verification, discovery search BUILT
│   ├── 03-procedure-deadlines.md    deadline table, STOP inputs, tests      BUILT
│   ├── 04-charging-instrument.md    demurrers, Walker workspaces, limits    BUILT
│   ├── 05-bond-speedy-trial.md                                              BUILT (K-heavy)
│   ├── 06-discovery-brady.md        incl. verified alibi/witness timing     BUILT
│   ├── 07-suppression.md                                                    BUILT (K-heavy)
│   ├── 08-evidence-trial.md         404(b)/413/414 regimes, hearsay, 702    BUILT
│   ├── 09-defenses-immunity.md      Bunn/Mitchell/Faison                    BUILT
│   ├── 10-dui-traffic.md            ALS/IIDL, implied consent, Dias         BUILT (V)
│   ├── 11-sentencing-collateral.md  incl. § 17-10-3.2, recidivist grouping  BUILT
│   ├── 12-probation-revocation.md   caps, tolling, Thackston, § 24-8-802    BUILT (V)
│   ├── 13-juvenile.md                                                       BUILT (K/U-heavy) — OPERATIONALLY DISABLED 2026-10-30 (SKILL.md rule 14); not a source
│   ├── 14-post-conviction.md        HB 176, habeas, Walker, Charles         BUILT
│   ├── 15-agent-coordination.md                                             BUILT
│   ├── 16-offense-library.md        ~45 offenses, amendments to 2026        BUILT
│   ├── 17-forensics.md              discipline matrix, § 35-3-154.1         BUILT
│   └── 18-court-intelligence.md     51 circuits/159 counties; 4 seeded      BUILT (seed)
├── agents/ (7)                      role defs with HANDOFF blocks           BUILT (not deployed)
├── templates/ (8)                   count matrix, preservation log, revocation workup,
│                                    research memo, motion skeleton, decision brief,
│                                    missing-evidence record, warrant-assertion audit  BUILT
├── scripts/
│   ├── ga_deadlines.py              27 rules; tiers; STOP; county terms     BUILT-TESTED
│   ├── authority_db.py              validate / lookup-by-date / stale       BUILT-TESTED
│   ├── score_benchmark.py           recall, P0, FP, traps, deadlines        BUILT-TESTED
│   ├── affidavit_graph.py           Franks provenance/dependency routing    BUILT-TESTED
│   ├── charging_rules.py            general vs special demurrer router      BUILT-TESTED
│   ├── privilege_guard.py           export privilege/secret gate            BUILT-TESTED
│   └── ledger_to_register.py        ledger → comparison-ready register      BUILT-TESTED
├── schemas/ (4)                     proposition, authority, affidavit graph, suppression issue  BUILT
├── data/
│   ├── authorities.jsonl            19 proposition records (seed)          BUILT
│   └── court_terms.json             § 15-6-3 terms: Pickens, Gilmer, Fannin, Cherokee  BUILT (V)
├── evals/
│   ├── benchmarks.jsonl             26 synthetic GA matters with traps      BUILT
│   └── sample_run.json              deliberately imperfect run              BUILT
├── tests/ (4 files, 80 tests)       calculator, authority DB, benchmarks, Vol II tools  PASSING
└── spec/ D01–D15                    this specification                      BUILT
```

## 2. SKILL.md contract
- Frontmatter: `name`, `description` (≤ 1024 chars; triggers on any Georgia criminal/DUI/traffic/probation/post-conviction matter).
- Body: operating rules (§0), router (§1), core workflow (§2), output standards (§3), agents (§4), maintenance (§5). Keep < 150 lines; doctrine lives in references.

## 3. Script interfaces
| Script | Commands | Exit codes |
|---|---|---|
| `ga_deadlines.py` | `--list`; `--rule ID --trigger DATE [--county C] [--term-end D] [--terms ...] [--holidays F --holidays-verified] [--closures F] [--trigger-verified] [--traffic yes/no] [--death-sentence yes/no] [--tolled-days N] [--amended-judgment] [--mailbox-date D] [--json]` | 0 ok; 2 STOP |
| `authority_db.py` | `validate PATH`; `lookup PATH --key K --date D`; `stale PATH --today D` | 0 ok; 1 invalid |
| `score_benchmark.py` | `BENCH RUN [--only-run]` | 0 pass thresholds; 1 fail |

## 4. Evaluation dataset schema (`evals/benchmarks.jsonl`)
`{id, title, facts, gold_issues:[{code, p}], traps:[{id, desc}], gold_deadlines:{rule_id:{trigger, due, [term_end|county|traffic]}}}` — gold deadlines are regression-tested against the calculator (`tests/test_benchmarks.py`).

## 5. Validation (run before every release)
```
python3 -m unittest discover -s tests -v
python3 scripts/authority_db.py validate data/authorities.jsonl
python3 scripts/authority_db.py stale data/authorities.jsonl --today $(date +%F)
```

## 6. Maintenance
Ledger-first (00); July 1 legislative sweep; quarterly opinion sweep; every corrected error gets a regression test; semantic versioning (D10 §2).
