# Export & Privilege Policy

1. Repository must be **private**; confirm before every push.
2. Contents: public law, sanitized engineering assets, synthetic benchmarks only. No client names, matter numbers, discovery, internal case strategy, credentials.
3. Gate: `python3 scripts/privilege_guard.py . --denylist <LOCAL denylist>` must exit 0. The denylist (client names, matter numbers, opposing parties) lives outside the repo (e.g., `~/.gcde/denylist.txt`) and is never committed.
4. Allowlist (`docs/governance/privilege-allowlist.txt`) may contain only strings from **public appellate opinions**.
5. Benchmarks are synthetic; any resemblance to a real matter is a defect — rewrite.
6. Pushes are made only to dedicated `claude/*` branches after the privilege gate passes; never to `main`; never merged by Claude.
