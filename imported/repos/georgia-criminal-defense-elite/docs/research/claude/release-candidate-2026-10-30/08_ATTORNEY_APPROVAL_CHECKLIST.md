# 08 — Attorney Approval Checklist

Sign each item (initials/date). Nothing is approved by Claude.

## A. Before any use
- [ ] Read `docs/research/claude/release-candidate-2026-10-30/07_UNRESOLVED_LEGAL_ISSUES.md` and `skill/georgia-criminal-defense/data/quarantine.json`; accept the quarantine list. *(Path corrected 2026-10-30; the earlier path `docs/07_UNRESOLVED_LEGAL_ISSUES.md` does not exist.)*
- [ ] HB 535 (Act 384) — read the enacted Act as published (Ga. L. 2026, p. 31), including every effective-date and transitional provision, before lifting Q-HB535-EFFECTIVE-DATE / Q-HB535-APPLICABILITY. *(Added 2026-10-30 per attorney directive.)*
- [ ] Confirm the **Dias** Ga. Reports first page (260 vs 261).
- [ ] Run Shepard's/KeyCite on every authority you will rely on; record results as `USER_SUPPLIED_CITATOR_REPORT` in the ledger (do not use Protégé source lists).
- [ ] Read the official current O.C.G.A. text for: §§ 17-7-93, 5-6-35, 5-6-38, 5-6-39.1, 17-7-110, 17-7-170/-171, 17-16-1 to -10, 16-3-24.2, 17-10-1, 42-8-34.1, -36, -38, -60, -102, 24-4-412, 24-8-820, 24-1-103.
- [ ] Confirm SB 517 (2024) effective date; HB 1283 (2026) enactment.

## B. Deadline engine
- [ ] Load official holiday lists (2024–2026 shipped; add 2027 when published) and use `--use-official-holidays`.
- [ ] Approve conservative backward-count convention (earlier date) for periods < 7 days.
- [ ] Approve § 17-7-93(d) implementation (30 days from judgment OR end of plea term, later controls) and the separate-tolling rule.
- [ ] Approve P-8 protective practice (application within 30 days of plea judgment regardless; NOA + protective application after denial of withdrawal).

## C. Module sign-off (law, implementation, tests)
- [ ] 03 Procedure · [ ] 04 Charging · [ ] 07 Suppression · [ ] 10 DUI · [ ] 12/21 Revocation · [ ] 14/23 Appeals · [ ] 19 Statements/ID/bond/competency · [ ] 20 Immunity/discovery/speedy · [ ] 22 Trial · [ ] 24 Evidence
- [ ] Not re-audited this cycle — decide: 11 Sentencing · 13 Juvenile · 16 Offense library · 17 Forensics · 18 Court intelligence
  - *Recorded attorney directive (2026-10-30), not a sign-off:* Module 13 is operationally disabled pending independent verification and attorney approval (SKILL.md § 0 rule 14). Module 11: only the D14-M1 merger correction was propagated; no other review.

## D. Confidentiality
- [ ] Decide disposition of the v1 zips that contain two real client identifiers (05 §4).
  - *Recorded attorney directive (2026-10-30), not a sign-off:* RETIRED / DO NOT USE / DO NOT REDISTRIBUTE; preserve originals and access/distribution evidence as restricted evidence outside GitHub; no deletion. Downstream inventory and notification decision remain open. See `V1_EXPORT_EXPOSURE_REPORT.md` (Disposition update).
- [ ] Keep the client denylist and client-derived allowlist outside the repository.
- [ ] Confirm the GitHub repository remains private.

## E. Release
- [ ] Review draft PR; approve or request changes. Do not merge before A–D.
- [ ] Decide whether to install `skill.zip` (RELEASE CANDIDATE — NOT CERTIFIED). Installing replaces nothing automatically.
