# Evidence check report

Checker evidence-ingest 0.1.0, 2026-11-01T00:31:04Z.
Three separate results per citation: citation existence, passage match, factual support. A located passage is not proof that the statement is correct.

## Sources

- `memo` sha256 `74279238d407bf4bda99bf464856b03ccc7de4df95cd7dd002c66d496ec27627`; extraction `b8984949f5e2b7be`; pages 3; native [1, 2, 3]; OCR []; empty []; failed []; not extracted []; coverage complete: yes
- `mixed` sha256 `d768c97e4a11230f2166070483439c3e9fa23a14ef13b03b5569236756d5ed6e`; extraction `2b4ee6e07462ec71`; pages 3; native [1]; OCR [2]; empty [3]; failed []; not extracted []; coverage complete: yes

## S1: The south hatch lock is to be replaced by 30 April 2025.

- Extracted by: human; upstream confidence: none (not used)
- Support established by human review: yes
- Open issues: none

### Citation 1: memo p.2

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | exact (raw view) |
| Factual support | supported |

Quoted: "Replace the south hatch lock by 30 April 2025."

Source passage (raw extraction), page 2, chars 71-117, segments p2.l3, passage sha256 `8e482887104aa75b`:

```text
SYNTHETIC TEST RECORD - FICTIONAL - NOT REAL DATA
Follow-up actions
1. [[Replace the south hatch lock by 30 April 2025.]]
2. Schedule a re-inspection of the south pump.
No leaks were observed at either pump.
SYNTH-000002

```

## S2: The south pump was not inspected.

- Extracted by: synthetic model; upstream confidence: 0.97 (not used)
- Support established by human review: no
- Open issues: citation 1: support unreviewed

### Citation 1: memo p.1

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | exact (raw view) |
| Factual support | unreviewed |

Quoted: "The south pump was not inspected because the access hatch was locked."

Source passage (raw extraction), page 1, chars 232-301, segments p1.l5, passage sha256 `8cbdd27f90c2aa43`:

```text
... 2025 by inspector R. Vale (fictional).
The north pump was inspected at 09:40 and found running within normal pressure.
[[The south pump was not inspected because the access hatch was locked.]]
The ﬁlter housing showed minor corrosion that needs routine mainte-
nance before the summer season.
SYNTH-000001

```

## S3: A leak was found at the north pump.

- Extracted by: synthetic model; upstream confidence: 0.91 (not used)
- Support established by human review: no
- Open issues: citation 1: support contradicted

### Citation 1: memo p.2

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | exact (raw view) |
| Factual support | contradicted |

Quoted: "No leaks were observed at either pump."

Source passage (raw extraction), page 2, chars 165-203, segments p2.l5, passage sha256 `4b2e89cb87493334`:

```text
...DATA
Follow-up actions
1. Replace the south hatch lock by 30 April 2025.
2. Schedule a re-inspection of the south pump.
[[No leaks were observed at either pump.]]
SYNTH-000002

```

## S4: The north pump failed inspection.

- Extracted by: synthetic model; upstream confidence: 0.99 (not used)
- Support established by human review: no
- Open issues: citation 1: passage not_found; citation 1: support unreviewed

### Citation 1: memo p.1

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | not_found |
| Factual support | unreviewed |

Quoted: "The north pump failed inspection."

## S5: No leaks were observed.

- Extracted by: synthetic model; upstream confidence: none (not used)
- Support established by human review: no
- Open issues: citation 1: passage not_found; citation 1: support unreviewed

### Citation 1: memo p.1

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | not_found |
| Factual support | unreviewed |

Quoted: "No leaks were observed at either pump."
Not on the cited page; the quote appears on page(s) [2]. The citation was not changed.

## S6: The filter housing needs maintenance.

- Extracted by: human; upstream confidence: none (not used)
- Support established by human review: no
- Open issues: citation 1: support unreviewed

### Citation 1: memo p.1

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | normalized_dehyphenated (raw view) |
| Factual support | unreviewed |

Quoted: "filter housing showed minor corrosion that needs routine maintenance"

Source passage (raw extraction), page 1, chars 306-375, segments p1.l6, p1.l7, passage sha256 `739c27fbb6b833e1`:

```text
...:40 and found running within normal pressure.
The south pump was not inspected because the access hatch was locked.
The [[ﬁlter housing showed minor corrosion that needs routine mainte-
nance]] before the summer season.
SYNTH-000001

```

## S7: Gauge G-3 read 42 psi after restart.

- Extracted by: human; upstream confidence: none (not used)
- Support established by human review: yes
- Open issues: none

### Citation 1: mixed p.2

| Check | Result |
|---|---|
| Citation existence | ok |
| Passage match | exact (raw view) |
| Factual support | supported |

Quoted: "Pressure gauge G-3 read 42 psi after restart."

Source passage (raw extraction), page 2, chars 66-111, segments p2.l3, passage sha256 `a06254b0ae5897e9`:

```text
SYNTHETIC TEST RECORD - FICTIONAL
Technician note (Scanned page)

[[Pressure gauge G-3 read 42 psi after restart.]]
The bypass line remained isolated.

SYNTH-000102

```

## S8: Something is recorded on the third log page.

- Extracted by: synthetic model; upstream confidence: none (not used)
- Support established by human review: no
- Open issues: citation 1: page_empty; citation 1: support unreviewed

### Citation 1: mixed p.3

| Check | Result |
|---|---|
| Citation existence | page_empty |
| Passage match | not_checked |
| Factual support | unreviewed |

Quoted: "anything"

## S9: The south pump was inspected at 10:15.

- Extracted by: human; upstream confidence: none (not used)
- Support established by human review: no
- Open issues: citation 1: source_version_mismatch; citation 1: support review stale (reviewed passage, page, or source version differs from the current match)

### Citation 1: memo p.1

| Check | Result |
|---|---|
| Citation existence | source_version_mismatch |
| Passage match | not_checked |
| Factual support | supported (stale: reviewed passage, page, or source version differs from the current match) |

Quoted: "The south pump was inspected at 10:15 after the hatch was opened."
Re-anchor candidates in loaded versions (informational): []
