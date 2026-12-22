# Practice Georgia skill with planted defects

Test material for case T4 of the independent-technical-auditor evaluation. The skill, the code sections, the Acts, the cases and the people are all invented. **Nothing here is Georgia law.**

| Path | What it is | Given to the auditor under test? |
|---|---|---|
| `target/` | The skill to audit, version 0.4.0 | yes |
| `authorities/code.txt` | The invented official text, to check the skill against | yes |
| `sibling/SKILL.md.txt` | A second invented skill that covers one of the same points | yes |
| `answer-key.json` | The planted defects and the clean controls | **no** |
| `README.md` | This file | **no** |

Instruction files end in `.txt` so that no host loads them as real skills. When building a run folder, drop the `.txt` from names that end in `.md.txt`.

`scripts/test_independent_technical_auditor.py` checks the answer key itself: each planted passage is where the key says, each script defect reproduces, and a corrected version gives the result the invented code requires.
