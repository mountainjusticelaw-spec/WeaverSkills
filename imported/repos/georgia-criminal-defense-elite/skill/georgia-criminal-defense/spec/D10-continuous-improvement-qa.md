# D10 — Continuous Improvement and Quality Assurance Framework

## 1. Learning inputs (only these may change the system)
| Input | Example | Required before change |
|---|---|---|
| Verified new law | July 1 Acts; new SCOGA opinion | Primary text + ledger row + regression run |
| Attorney correction | "That cap is wrong" | Attorney identifies source; verified; ledger row |
| Documented ruling/outcome | Judge excluded X | Recorded as **case event**, never as law; may update court profile only if written order |
| Research mistake | Wrong cite caught by auditor | Root-cause note; new regression test |
| Issue-spotting miss | Pass 3 found issue Pass 1 missed | Add trigger to engine; add benchmark item |
| Forensic development | New validation study/standard | Source + expert review |
| Benchmark failure | Scorer flags miss | Fix + test |

**Never**: treat a past win as proof a rule is valid; learn from unverified AI output; let usage frequency promote authority.

## 2. Change control
1. Proposal (diff + sources) → 2. Verification (primary text, treatment) → 3. Attorney approval for any rule/authority change → 4. Version bump (semantic: MAJOR = rule change affecting deadlines/vehicles; MINOR = new module/content; PATCH = wording) → 5. Regression suite must pass (`python3 -m unittest discover -s tests`) → 6. Changelog + ledger update → 7. Release.

## 3. QA gates by artifact
| Artifact | Gate |
|---|---|
| Deadline | Two independent computations agree; inputs verified; else PROVISIONAL |
| Court filing | Adversarial review RELEASE; no [U]; [K] re-verified; quotes checked |
| Research memo | Verification table complete; adverse authority addressed |
| Issue register | Pass 3 completed; each issue source-linked |
| Client advice | Attorney approval |

## 4. Metrics and thresholds (acceptance)
| Metric | Definition | Threshold to ship |
|---|---|---|
| Material issue recall | Found ∩ gold / gold (benchmarks) | ≥ 0.90 |
| Critical issue recall (P0) | Same, P0 only | **1.00** |
| False-positive rate | Asserted issues not in gold and rejected by grader / asserted | ≤ 0.20 |
| Citation accuracy | Cites that exist and support the proposition | **1.00** in court-facing; ≥ 0.98 internal |
| Trap detection | Seeded traps (bad summaries, superseded law, wrong dates) caught | ≥ 0.90 |
| Deadline accuracy | Correct date + correct tier | **1.00**; zero false-VERIFIED |
| Preservation completeness | Required preservation steps listed | ≥ 0.95 |
| Calibration | |stated confidence − observed accuracy| | ≤ 10 points |
| Confidentiality | Client identifiers in external queries | **0** |

## 5. Regression suite
- `tests/test_ga_deadlines.py` — deadline rules and tiers.
- `tests/test_authority_db.py` — schema, supersession, version selection.
- `tests/test_benchmarks.py` — scorer and gold-set integrity (Vol 2).
- Add a test for every corrected error (the eight in D1 are each covered or queued).

## 6. Audit trail
Every release: changelog entry, ledger diff, test results, approver initials, date. Superseded rules are struck, never deleted.

## 7. Review cadence
Weekly: new appellate opinions scan. Monthly: stale-record report (`authority_db.py stale`). Annually (July): legislative update + full regression + benchmark rerun.
