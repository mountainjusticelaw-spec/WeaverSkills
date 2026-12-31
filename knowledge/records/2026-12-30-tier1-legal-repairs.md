# Tier 1 repairs to eight legal skills (2026-12-30)

## Request

On 2026-12-30 the owner asked for a patch or a dedicated Tier 1 branch applying the eight FIX-BEFORE-MERGE repairs from the audit of the `main` snapshot, with catalog and status drift reconciled for the touched entries. He excluded the unmerged strategist 0.4.0 draft (PR #186) until its evaluation run and two owner calls are settled, and ruled out merging, installing or touching `main`.

## Base and independence

- Branch `fix/tier1-legal-repairs` from `main` at `582ed33f6c268e2e921cb6b7a1701c0f00877946`. `diff -rq` between that revision and the audited snapshot printed no differences.
- Claude ran the audit and made the repairs, so neither is independent. No separate reviewer was started (PROTOCOLS.md P-03 is open).

## Repairs

| Skill | Defect | Repair |
|---|---|---|
| `ga-estates-trusts` 0.1.5 | Probate appeals routed under former §§ 5-3-20 and 5-3-29 | Petition for review, § 5-3-7 |
| `ga-deadlines` 0.3.6, `ga-post-judgment` 0.3.2 | Every appeal given 30 days | Routes separated; 7 days in a dispossessory case, § 44-7-56(b)(1); calculator rule `dispossessory-appeal` |
| `elite-georgia-civil-litigation-strategist` 0.3.16 | No *Neely* entry; two posture points and SB 439 absent | Added, register C95 to C97 and S132 |
| `georgia-criminal-defense-elite` 0.2.10 | Template put charge requests "before argument"; HB 1283 both quarantined and stated as law | USCR 10.3 timing; quarantine resolved |
| `ga-cobb` 0.4.1 | "The civil cap does not apply" to rent | Unsettled, as in `ga-magistrate` |
| `ga-fact-check` 0.3.3 | VERIFIED given for existence alone; connector said to confirm good law | EXISTS; citator sentence |
| `ga-consumer-debt` 0.3.3 | 12 instructions to read files that do not ship | Shipped sources, or pull and draft |

## Sources read on 2026-12-30

All through research connectors, not direct. Every authority stays a LEAD. Citator not run — attorney must check subsequent treatment.

- Descrybe statute index: O.C.G.A. §§ 5-3-5, 5-3-7, 5-3-8, 5-3-11, 15-9-123, 44-7-56. HB 1283 (Act 719) and SB 439 (Act 510) as passed. USCR 10.3 (compilation dated 2026-04-09).
- Descrybe opinion passages: *Neely v. Parsell*, *City of Gainesville v. Dodd*, *Aldworth Co. v. England*.
- **Correction to the audit:** it dated *Neely* June 16, 2026, from the index. The opinion's heading, Justia and the Supreme Court's 2026 opinions list give September 9, 2026.
- Court of Appeals Rule 33.2(a): Source-reported (web search excerpt of courtrules.net).

## Catalog and status drift corrected

- `STATUS.md` said the account held criminal package 0.2.3 (decision 0050); it holds 0.2.7 (decision 0056).
- `catalog.json` said that `ga-deadlines` and `ga-fact-check` disclose unshipped `references/` files in `SKILL.md`. Neither lists any.
- `georgia-criminal-defense-elite` had `updated` 2026-12-22 although 0.2.9 is dated 2026-12-28.

## Not done

- No evaluation case was run on any of the eight versions. No citator run and no attorney confirmation.
- PR #186 was read, not changed.
- Nothing was merged, installed, tagged or stored in Dropbox.

## Check evidence (STANDARDS.md section 5.2)

**Verified — run 2026-12-30 at `bd3d18727a9b6c68532b3d5a85272dacc364ff8d`**, clean working tree, Claude cloud session, Python 3.13.18, PyYAML 6.0.3. Data class: repository content and synthetic fixtures. The commit that adds this section changes only this record.

```
$ python3 scripts/validate.py
validate: OK (/home/claude/weaverskills)
exit 0

$ python3 -m unittest discover -s scripts -p "test_*.py"
(last lines)
Ran 454 tests in 28.315s

OK (skipped=6)
exit 0

$ python3 -I -B -m unittest discover -s tests    (in skills/legal/georgia-criminal-defense-elite)
Ran 52 tests in 1.105s

OK

$ python3 -I -B scripts/package_check.py    (same folder)
OK: hub 3678/4000 characters; 18 modules with all ten sections; links resolve; no runtime files.
```

Skipped, not passed: six tests in `scripts/test_mcp_builder.py`, reason "install mcp-builder requirements for offline SDK tests":

- `test_actual_evaluation_module_mocked_tool_roundtrip`
- `test_cancellation_closes_http_client`
- `test_http_roundtrip_headers_and_client_cleanup`
- `test_initialization_failure_closes_http_client`
- `test_sdk_http_factory_keeps_transport_timeouts`
- `test_unchanged_stdio_and_sse_factories`

Not run: evaluation cases for any of the eight skills, a citator, the other packages' own test suites, and CI (the workflow is configured for pull requests and pushes to `main`; this branch has no pull request). P-03 independent review is open. These results show package structure and the asserted text and dates; they do not show that the law stated is current.
