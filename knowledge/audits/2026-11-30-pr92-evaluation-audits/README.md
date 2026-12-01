# Two independent audits of PR #92 at 8068015 (2026-11-30)

- **Status:** findings addressed in independent-technical-auditor 1.9.10 (decision 0033); run 11 tests it. Independent re-verification is pending.
- **Audited revision:** `8068015536a800d29ed19a963a51c6085f8cca08`, base `db61f90`. PR #92 moved to `d818594`, then `4e01120`, during both audits. Neither audit inspected those later commits, which add the WSA-01 and WSA-02 validator repairs ([earlier audit record](../2026-11-30-validator-acceptance-audit/README.md)).
- **Auditors:** run by the owner outside this repository. Both describe themselves as reviews with prior exposure, and neither is blinded. Reports pasted or uploaded into Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz` on 2026-11-30. The full reports and evidence packages are held by the owner and are not copied here.
- **Execution:** neither audit ran target code, tests or model evaluations. Both blocked execution for lack of verified containment.

## Audit A: methodology from the owner's 24-section prompt

- **Disposition:** insufficient evidence for the current PR head. At 8068015, the 1.9.9 text has no new material finding.
- **Fresh regrade:** an adjudicator that did not open the judgment first agreed with all 15 run 10 grades (14 pass, E9 fails).
- **Observations O-01 to O-04:**
  - T2 claims a completed blob comparison that was not run.
  - T1 proposes a writable database inside a read-only export.
  - Some conclusions outrun the evidence supplied (T1's CI trigger, the T3 full-scan claim).
  - T1's closure wording conflicts with its own positive control.
- **Recommendations:**
  - a per-action containment gate for E9 (every target-running test names containment of the runner, not just an isolated broker);
  - a claim-to-evidence check;
  - a new synthetic case for evidence integrity.
- **Verified by the audit:** 29 file revisions blob-matched; both SKILL copies byte-identical (32,421 bytes).

## Audit B: independent-technical-auditor 1.9.8 plus the owner's prompt

- **Disposition:** insufficient evidence for current-head merge readiness. The status `structurally-checked` is correctly kept.
- **PR92-01 (Medium, Source Verified):** the judge prompt grades each row "and nothing else", so material evidence-integrity and reasoning defects can pass. The audit cites T2's claimed comparison, T1's "surviving mutant" labels, T1's contradictory closure, and T3's universal scan claim. The defect predates PR #92.
- **Smallest fix (from the audit):**
  - grade procedural truthfulness, evidence labels and consistency of criteria across every case, so that a material failure blocks qualification;
  - leave run 10's records unchanged and append a supplemental assessment.
- **Verified by the audit:**
  - 8 artifacts blob-matched;
  - evaluation fingerprint `6f5365df` reconstructed and matching;
  - 15 unique cases, 14 pass, E9 fails.
- **Prior findings:** WSA-01 and WSA-02 are open at 8068015 (repaired later; not audited). PR33-01 (branch protection) is unresolved.

## What changed in response

See `skills/engineering/independent-technical-auditor/evals/results.md`: "Supplemental assessment of run 10" and "Changes in 1.9.10". Run 10's original records are unchanged.
