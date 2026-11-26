# Weaver IT roadmap review evidence

Date: November 25, 2026. Internal attorney/technical review.

This package supports a review of the user-supplied inline strategy and builder brief. It does not audit a newly supplied software release or weaveros-c2. No source repository, infrastructure, external records, or existing release archives were changed.

## Executed

`python roadmap_probes.py` runs wholly synthetic isolated recipe probes: Unicode key ordering versus RFC 8785, default JSON decoding, frozen Pydantic nested-list mutation, noncooperative TaskGroup cancellation under a separate external watchdog, stale SQLite backup state, and statistical arithmetic. Exact runtime versions, raw observations and limits are in probe-results.json.

The watchdog intentionally terminates only the probe child process. The 1-second observation demonstrates a missed 20-millisecond cooperative timeout, not a production kill guarantee or a reproduction of a complete five-second cleanup algorithm. The backup probe is an illustrative minimal database, not the unbuilt gateway. Statistics assume common-probability independent Bernoulli trials and do not establish a real unauthorized-effect rate.

## Not executed or established

No Weaver IT replacement suite, live host hooks, OS sandbox, gateway, IAP, Cloud Run, Cloud SQL, remote effect, provider contract, production concurrency, power-loss test, four-hour endurance test, or independent human release review was performed. No authoritative new commit/tree was supplied. Full SDK-matrix equivalence, all research claims, and complete legal amendment/ethics-opinion status were not verified. Official ABA PDF access returned a maintenance page; the actual opinion text was reviewed through a mirror and page images. The official Georgia handbook page did not expose its complete operative rule text through this retrieval; current amendment adoption remains unverified.

## Finding identity

WRR-001 through WRR-014 are new roadmap-review identifiers. They do not replace WIR, WRC, V01R or ITI findings. Their severities concern consequences if unsafe proposed patterns are implemented in the stated reference/production context. Scope transfers and accepted-risk decisions are not remediation measurements.

## Files

- findings.json: complete roadmap findings with evidence, impact, remedy and priority
- probe-results.json: actual observations
- roadmap_probes.py and noncooperative_taskgroup.py: reproducible scripts
- source-register.json: reviewed primary sources and limits
- methodology-pin.json: original auditor-methodology content pins
- SHA256SUMS: all other package members
