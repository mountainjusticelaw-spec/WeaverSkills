# D11 — Capability Gap Analysis Against Existing Systems

Compared: (a) general-purpose chat models; (b) legal research AI with citator (e.g., Lexis Protégé, as observed in this build); (c) the user's prior Georgia skills (`ga-criminal-defense-apex`, `elite-georgia-criminal-trial-strategist`, `ga-404b-evidence-analyzer`, etc. — inspected only by name/structure in the synced skill cache, not audited line by line); (d) this package.

| Capability | (a) General model | (b) Citator AI (observed) | (c) Prior GA skills | (d) This package | Remaining gap |
|---|---|---|---|---|---|
| Current Georgia statute text | Unreliable, version-blind | Strong when asked one precise question; batched questions failed | Varies; no ledger | Ledger + version selection | Offense library breadth (Vol 2) |
| Citator / negative treatment | None | **Yes (Shepard's)** | None | Manual via attorney | No API; batch Shepardizing |
| Statutory supersession of cases | Poor | **Missed** (cited Barnett/Goodson as current) | Unknown | Supersession field + rule | Systematic sweep of pre-2013 evidence cases |
| Deadline computation | Silent guessing | Not provided | Narrative only | Deterministic, tiered, tested | County term data |
| Post-judgment vehicles (2025 HB 176) | Outdated | Strong on statute text | Pre-2025 | Built + tested | P-8 open question |
| Issue spotting from raw record | Shallow | Not designed for it | Checklists | 13-phase engine + 3-pass protocol | Benchmark-measured recall (Vol 2) |
| Forensic reasoning | Overconfident | Limited | Partial (FST, vehicle data) | Spec in progress | Ref 17 (Vol 2); expert gates |
| Court-specific intelligence | Fabricates | None | None | Schema + seed (Vol 2) | 159 counties unpopulated |
| Multi-agent with independent audit | N/A | N/A | Coordinator skill exists | 7 agents + auditor | Real deployment + metrics |
| Evaluation / regression | None | None | Weekly improvement protocol (apex) | Tests + benchmark scorer | Attorney-graded gold sets |
| Confidentiality controls | Depends on user | Enterprise | Unknown | Rules + sanitization | Automated pre-query scrubber |

**Integration recommendation:** keep `georgia-criminal-defense` as the router of record; fold in proven content from the prior specialist skills (FST evaluator, accident reconstruction, 404(b) analyzer) only after their propositions pass the D8 research standard and receive ledger rows. Retire duplicate routers to avoid conflicting instructions.
