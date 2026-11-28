# citable trial inputs (B-134)

`make_synthetic.py` writes a synthetic Georgia-style brief and three synthetic exhibits for a trial of `citable` (ccrnyc/citable v1.0.0). Every name, fact and pinpoint is invented; no client material. It needs `reportlab`.

```
python3 make_synthetic.py <empty scratch folder>
```

The brief cites, on purpose:

| Form | Example in the brief | What the trial checks |
|---|---|---|
| Ga. and S.E.2d case with pinpoint | `Doe v. State, 312 Ga. 45, 47, 879 S.E.2d 210 (2021)` | recognised; with no map entry, amber fallback to CourtListener's citation route |
| Ga. App. case | `Roe v. State, 365 Ga. App. 100, 104, 880 S.E.2d 300 (2022)` | same |
| U.S. case | `Mapp v. Ohio, 367 U.S. 643, 655 (1961)` | control |
| O.C.G.A. | `O.C.G.A. § 17-5-30(b)`, `O.C.G.A. § 24-8-801` | listed grey, or missed (reading of `build_table.py` suggests missed) |
| Uniform Superior Court Rule | `Uniform Superior Court Rule 31.1` | listed or missed |
| Exhibit page | `(Ex. A at 2.)` | green link to printed page 2 |
| Transcript page:line | `(Hr'g Tr. 12:4-9.)` with `record_terms` `"Hr'g Tr.": "B"` | green link to transcript p. 12 (PDF p. 3) |
| Bates | `(DEF-000012.)` | the Bates pattern wants capitals glued to digits or a word ending in `_` (`DEF000012`, `Hunter_000079`); whether `DEF-000012` is read is part of the trial |
| *Id.* | `Id. at 48.` after the case cites | resolution and colour |

The map for the trial: `exhibits` A, B, C to the three files; `record_terms` as above; no `authorities` (no CourtListener connector); confirmed with `build_table.py --fingerprint`.

Status 2026-11-28: generated in a scratch folder; the trial itself was not run because the session's permission checker refused to execute the repository's scripts.
