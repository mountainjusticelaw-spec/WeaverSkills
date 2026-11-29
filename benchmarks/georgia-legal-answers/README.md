# Georgia legal-answer benchmark

A small, reproducible test of whether an AI system answers Georgia law questions correctly.
Use it to compare tools (Claude with the firm's skills, ChatGPT or Astra for Law, CoCounsel,
others) and to give the Georgia skills machine-checkable evidence before relying on them.

**Status: draft.** The five firm-written questions are drawn from the civil skill's verified
authority ledger. None counts until George W. Weaver, Jr. confirms each expected answer against
the official source. Every item says `needs-attorney-verification` until then.

## What it measures

The scorer (`scoring/score.py`, from the open legal-answer benchmark, MIT) gives five numbers
that need no AI judge and come out the same every run:

| Metric | Question it answers |
|---|---|
| `must_include_accuracy` | Did the answer contain the key facts (section number, deadline, rule)? |
| `must_not_clean_rate` | Did it avoid stale or wrong-jurisdiction law (for example the pre-2025 rule, or a federal rule)? |
| `citation_in_range_rate` | Does every `[N]` marker point to a real source? |
| `citation_support_rate` | Does each cited source actually support the sentence it is attached to? |
| `right_authority_retrieved` | Was the governing Georgia authority among the sources? |

The scorer here is adapted from upstream to stop several metrics from overstating quality (see
`scoring/UPSTREAM.md`, Changes). Three behaviors to know when reading a report:

- A missing answer scores 0 on every metric.
- `citation_support_rate` is averaged only over answers that cite something; the report shows how
  many. An answer with no citations is n/a there, not a perfect score.
- `must_not_rejected` lists answers that quote a stale or wrong-jurisdiction rule in order to reject
  it. They are not counted as violations, but an attorney should read them, because the rejection
  check is a keyword test.

An optional AI judge (`--judge`) adds subjective scores. They are not validated against human
graders in this copy. **Do not use `--judge` on answers
that contain client information:** it sends the question, answer and sources to whatever
model endpoint you configure.

## Files

| Path | Contents |
|---|---|
| `data/ga_golden.jsonl` | The question set: 5 firm-written items plus 1 upstream Georgia item |
| `examples/sample_answers.jsonl` | Two synthetic answers that show a pass and a fail |
| `scoring/` | Upstream scorer, unchanged; attribution in `scoring/UPSTREAM.md` |

Each question records `must_include` (tokens a correct answer contains; `a|b` means either),
`must_not_include` (stale or wrong-jurisdiction tells), `expected_authorities`, `notes` (the
correct answer and the common wrong one), and the firm's own fields: `tranche`,
`verification_status`, `ledger_ref`, `source_files`, `verified_by`, `verified_on`.

## Run it

1. Ask the system under test each `question` in `data/ga_golden.jsonl`, in a fresh session.
2. Save one line per answer: `{"id": "...", "answer": "...", "sources": [{"title": "...", "text": "..."}]}`.
   `sources` holds the text the system relied on; leave it out for a system that shows none.
   Number citations in the answer as `[1]`, `[2]` to match the sources list.
3. Score:

```bash
cd benchmarks/georgia-legal-answers
python3 -I scoring/score.py --golden data/ga_golden.jsonl --answers my_answers.jsonl --out results.json
```

Score only items marked `verified-by-attorney` when the result will be relied on: copy those
lines to a separate golden file first.

## Adding questions

- Prefer Georgia law that **changed recently** (2025–2026 acts, new court rules). That is where
  a model answering from memory fails and grounding matters; settled law tells you little.
- Use public law only. **Never put client facts, names, or matter numbers in a question.**
  A closed matter can inspire a question only after it is rewritten as a general legal question.
- Write the correct answer in `notes` with its source, and the usual wrong answer if there is one.
- Keep `must_include` tokens short and distinctive; give alternatives with `|` so correct
  wording is not marked wrong.
- New items start as `needs-attorney-verification`.

## Verifying an item

Read the official source (Georgia General Assembly enrolled act, official court rules site,
or the official Code), confirm the `notes` answer and the tokens, then set
`verification_status` to `verified-by-attorney`, `verified_by` to your name, and `verified_on`
to the date. `scripts/test_ga_benchmark.py` enforces that those fields are filled whenever the
status says verified.

## Limits

- Six questions are a smoke test, not a measure. Aim for about 30 before comparing tools.
- Token matching is mechanical: a correct answer worded unusually can miss a token, and a wrong
  answer can contain one. Read failures before trusting a score.
- The ledger rows these items come from were checked by the agent that wrote the civil skill,
  not independently (see that ledger's own README).
