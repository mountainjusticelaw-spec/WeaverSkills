# 06 — Release Readiness Matrix

Legend — **Law**: share of the module's ledger rows at PRIMARY_TEXT_READ (no citator anywhere) · **Impl**: integrated into skill files · **Tests**: executed automated coverage · **Attorney**: approval status. "Ready" requires all four, plus citator review; none is ready.

| Module | Law verified | Implemented | Automated tests (executed) | Attorney approval | Status |
|---|---|---|---|---|---|
| Procedure & deadlines (ref 03, ga_deadlines.py) | Mixed — core counting/habeas/HB 176 primary; several rules ANNOTATION | Yes | Calculator, red-team, plea § 17-7-93(d) matrix, harness | Pending | RC — attorney approval required |
| Charging/demurrers (04, charging_rules.py) | Mostly A (Walker etc. adopted from Vincent; not independently read) | Yes | charging tests, harness CHG-1/2 | Pending | Verification incomplete |
| Suppression Part A (07 §8, affidavit_graph.py) | Primary (Miller, Chatrie, Tatum, Mobley/Lofton, Jones, Huertas, Dean, Petino, Lovell, Smith) | Yes | graph, classifiers, attenuation | Pending | RC |
| Statements/ID/arrest/bond/competency (19) | Mixed; AB-2 conflict; repealed § 17-4-62 handled | Yes (reference) | self_incrimination router only | Pending | Verification incomplete |
| Immunity/discovery/speedy/preservation (20; routers) | Primary for core rows; statute text from unofficial mirror | Yes | immunity, discovery, speedy, harness | Pending | RC |
| DUI (10) | Primary for core; Dias page quarantined | Yes | self-incrimination scenarios | Pending | RC |
| Probation revocation (12 + 21, revocation_rules.py) | Mostly primary (opinions); statutes from mirrors | Yes | pre-commencement router, benchmarks RV-B01..08 (not LLM-run) | Pending | RC |
| Evidence (08 + 24) | 61/63 rows primary | Yes | rape-shield rule; benchmarks EV (not LLM-run) | Pending | RC |
| Trial strategy & advocacy (22) | 40/43 rows primary | Yes (reference + templates) | benchmarks TR (not LLM-run) | Pending | RC |
| Appeals / favorable outcomes (14 + 23, appeal_routes.py) | Primary for core; Coleman order missing | Yes | appeal_routes tests, harness | Pending | RC |
| Post-conviction/habeas (14) | Primary for § 9-14-42(c); § 40-13-33 via reviewer | Yes | calculator habeas tests | Pending | RC |
| Offense library (16), sentencing (11), juvenile (13), forensics (17), court intelligence (18) | Mixed/K-heavy (not re-audited this cycle) | Yes (unchanged) | Partial | Pending | Verification incomplete |
| Privilege/export controls | n/a | Yes — fail-closed | GuardFailClosed + scans | Pending | Ready for attorney review |
| Filing hygiene (filing_lint.py) | n/a | Yes | lint tests | Pending | Ready for attorney review |

## Release gates (directive Phase V)
| Gate | Met? | Evidence |
|---|---|---|
| Every intended skill file inspected | Partially — every file was read by Claude or a Claude agent at least once; modules 11, 13, 16, 17, 18 were not re-audited this cycle | 01 inventory |
| Every implemented correction supported by authority | Yes, with status labels | 03 |
| Historical vs current law distinguished | Yes for HB 176, § 24-7-702, hearsay (Barnett), SB 517, Lombardo; not systematic across all statutes | ledger; authority_db.select |
| Material negative treatment checked | **No** — no citator access | 02 |
| Templates/workflows consistent | Yes for corrected items; filing_lint enforces court-facing hygiene | 03 |
| Deadline tests executed | Yes | 04 |
| Regression tests executed | Yes — 222/222 | 04 |
| No client-confidential material in GitHub | Yes — both branches scanned clean against client denylist before push | 05 §4 |
| Unresolved questions disclosed | Yes | 07 |
| Changes documented | Yes | 03 |
| Package validates | Yes — build steps 1–6 exit 0 | evidence/ |
| Attorney approval preserved | Yes — never set by Claude | 08 |

**Classification: IMPLEMENTED — ATTORNEY APPROVAL REQUIRED** for the integrated modules, with **verification incomplete** where marked. Not release-ready: no citator review, no attorney approval, no graded skill run.
