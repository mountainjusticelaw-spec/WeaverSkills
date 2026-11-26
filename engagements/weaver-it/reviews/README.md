# Weaver IT review records

Two review bundles of 2026-11-25, kept as received. Engagement record: [../README.md](../README.md).

| Folder | What it is |
|---|---|
| [2026-11-25-roadmap-review/](2026-11-25-roadmap-review/README.md) | Review of the proposed remediation roadmap: findings WRR-001 to WRR-014, synthetic probes and their results, source register |
| [2026-11-25-sequence-adjudication/](2026-11-25-sequence-adjudication/ADJUDICATION.md) | Adjudication of an independent second review: accepted step order, reissued v0.1.0 findings register, candidate kernel, probe logs |

## Omitted from the adjudication bundle

Three folders of the uploaded bundle were left out because they duplicate files already in this repository. Each was compared byte for byte on 2026-11-26 before omission (`diff -r`, `cmp`):

| Omitted folder | Identical to |
|---|---|
| `baseline/` (the whole v0.1.0 package) | [../release-v0.1.0/](../release-v0.1.0/README.md) plus `skills/engineering/weaver-it/` and its `tests/` before the one-line path change |
| `snapshot/WeaverIT/weaver-it/scripts/` | `skills/engineering/weaver-it/scripts/` |
| `compatibility/weaver-it/scripts/` and `compatibility/tests/` | `candidate/` here, and the v0.1.0 tests |

The bundle's `SHA256SUMS` still lists those paths. To verify what is kept, run `sha256sum -c --ignore-missing SHA256SUMS` in the folder. The full upload's hash is in the engagement record.

Scripts in these bundles were not run during import. They are the reviewers' probes; running them is a separate step on synthetic data.

## Rebuilding the omitted folders

Several adjudication scripts expect the omitted folders at their original paths (`baseline_controls.py`, `adjudication_checks.py` and `build_registers.py` read `baseline/`; `extra_probes.py` reads `snapshot/`). [stage-adjudication.sh](stage-adjudication.sh) rebuilds the bundle in a scratch folder outside the repository:

```
sh engagements/weaver-it/reviews/stage-adjudication.sh "$(pwd)" /path/to/empty-scratch-folder
cd /path/to/empty-scratch-folder && sha256sum -c SHA256SUMS
```

Checked on 2026-11-26: all 86 entries of the bundle's `SHA256SUMS` match after rebuilding, so the staged copy is byte-identical to the upload. Two scripts still cannot be rerun outside the reviewer's own environment, because they read absolute `/mnt/data/...` paths from it: `build_registers.py` and `finalize.py`.
