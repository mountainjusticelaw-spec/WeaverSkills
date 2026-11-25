# D12 — Prioritized Implementation Roadmap

| Milestone | Scope | Exit criteria | Est. effort |
|---|---|---|---|
| **M0 — Ship core (done)** | Router, 16 modules, calculator, ledger, agents, templates | 40+ tests pass; no placeholders | complete |
| **M1 — Close P0 unknowns** | P-8 (plea-withdrawal vs application tolling); § 40-13-33 verbatim; § 17-7-110 waiver trigger; § 17-16-5/-8 timing; USCR 10.2 history; immunity appeal hook; HB 1075 status | Each row → [V] or documented [U] with practice rule | 1–2 Lexis sessions |
| **M2 — Offense library + forensics + court seed** | Refs 16–18 from Vol 2 research; Appalachian & Blue Ridge term data in calculator | Offense entries with elements/penalties/amendments/LIO; terms usable via `--terms` | Vol 2 |
| **M3 — Shepardize the core** | Every case in ledger with S:— run through Shepard's (Brief Analysis upload) | Ledger S column complete; negatives handled | 1 session |
| **M4 — Benchmarks v1** | 12 benchmark matters with traps + scorer | Baseline metrics recorded (D10) | Vol 2 |
| **M5 — Attorney gold grading** | George grades 5 real (redacted) closed files as benchmarks | Recall ≥ 0.90; P0 recall 1.00 | ongoing |
| **M6 — Authority DB service** | Postgres + retrieval; JSONL import | Lookup parity with `authority_db.py` tests | 1–2 weeks eng |
| **M7 — Integrations** | Clio/Dropbox read-only; calendar write for approved deadlines | Least-privilege scopes; audit log | 1–2 weeks eng |
| **M8 — Docket/legal-change monitoring** | Opinion feeds; July 1 Acts; emergency orders | Stale-record alerts + regression on change | ongoing |
| **M9 — Statewide court profiles** | Expand from 4 counties by demand | Written-source-only profiles | ongoing |

Ordering rationale: P0 legal correctness (M1, M3) before breadth (M2) before infrastructure (M6–M8). Nothing in M6–M9 changes legal answers; everything in M1–M3 does.
