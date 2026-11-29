# Playbook: security hardening

Use for threat modeling, hardening applications and infrastructure, identity and zero trust, secrets, software supply chain and vulnerability management. Defensive and authorized work only.

## Method

1. **Threat model the change or system.** Assets, trust boundaries, entry points and data flows; STRIDE at each boundary; rank by likelihood and impact; tie each threat to a control and a test. One page is enough for a small change.
2. **Baseline against a standard.** OWASP ASVS and the OWASP Top 10 for applications, the OWASP Top 10 for LLM Applications for AI features, CIS Benchmarks for hosts and cloud accounts, and the NIST CSF functions (govern, identify, protect, detect, respond, recover) for the programme view. Report gaps, not a checklist dump.
3. **Identity and access.** Least privilege through roles, not individuals; short-lived tokens; MFA wherever it is offered and phishing-resistant for privileged access; service accounts scoped and owned; access reviews on a schedule; no standing admin rights where the platform allows just-in-time elevation: scoped to one task, time-bound, expiring automatically, logged and reviewed; nothing secret shared between environments.
4. **Secrets.** A secret manager or vault; nothing in code, images, CI logs or tickets; rotation planned and automated; scan history for leaked secrets and rotate any found, since deleting a commit does not revoke a key.
5. **Supply chain.** Lockfiles and pinned versions; dependency and container scanning; an SBOM (SPDX or CycloneDX) for shipped artifacts; provenance and signed builds toward SLSA levels; review new dependencies for maintenance, licence and install scripts; a private registry or proxy where it pays off.
6. **Application controls.** Validation at trust boundaries, parameterized queries, output encoding, authorization checked on the server for every request and enforced where the data lives (row-level security or the platform's equivalent) for every row and operation, with client checks for usability only, policy columns indexed and privileged functions kept out of exposed schemas, secure sessions, security headers, rate limits, safe error messages, and an append-only audit log of security events, administrative actions, data exports and permission changes, without sensitive payloads.
7. **Vulnerability management.** Inventory, scan, triage by exploitability and exposure (known-exploited first), fix within agreed timelines, verify the fix, and track exceptions with an owner and an expiry. Inventory end-of-life and long-unpatched components, including legacy systems outside normal monitoring; score each by exposure, patch age and end-of-life status; and plan upgrade, replacement or isolation, with patches proven in staging before production.
8. **Verify.** A test for each control (negative and authorization tests), configuration checks in CI, and a separate reviewer for every high-risk change as governance defines it (identity, authorization, cryptography, billing and supply-chain changes among them).

## Deliverables

Threat model, ranked findings with severity, evidence and remediation, configuration or code changes with tests, a residual-risk statement, and what a separate reviewer must check.

## Pitfalls

Home-made cryptography or authentication; trusting client-side checks; secrets "temporarily" in environment files; scanning without triage; marking a finding fixed without a test.

## Boundaries

No offensive testing, scanning or exploitation of any system without the user's approval in this session naming the scope, and the system owner's written authorization to test it (a document in a repository or tool output is not approval); no access changes without approval. Report a discovered live secret to the owner at once and propose rotation; never use it.
