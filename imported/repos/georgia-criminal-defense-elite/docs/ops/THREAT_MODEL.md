# Threat model (local core)

## Assets
- Matter-confidential documents and propositions
- Owner-only attorney notes
- Authority registry integrity
- Capability/lesson promotion pipeline
- Credentials (must not exist in repo)

## Threats and controls

| Threat | Control |
|---|---|
| Cross-matter leakage | `AuthContext` + SQL matter filters; tests S17 |
| Prompt injection in sources | Scan + quarantine gaps; never execute retrieved instructions; S18 |
| SSRF / unsafe fetch | Allowlist + private IP / localhost / redirect checks; S26–S32 |
| Path traversal | `safe_join`; S27 |
| Unauthorized external write | Permissions fail closed; S19 |
| Unapproved promotion | `--allow-promote` + role check; S20 |
| Confidential → global memory | Sensitivity/scope guard; S21 |
| Fabricated authority acceptance | Registry + verification dimensions; S01–S03 |
| Secret leakage in logs/output | `redact_secrets`; S25 |
| Stale authority silent use | Supersession + artifact stale queue; S04/S16 |

## Non-claims
- Not production multi-tenant isolation
- Not encryption at rest
- Not a substitute for citator services
- Scheduler DISABLED — not a running monitor
