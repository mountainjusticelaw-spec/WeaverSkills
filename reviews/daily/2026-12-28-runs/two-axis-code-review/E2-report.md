# Two-axis review: changes since `HEAD`

**Mode: sequential in a single context; the axes were not isolated and this is not independent review.** I was told this host supports sub-agents, but this session had no tool for starting one: `ToolSearch` for `Agent` found nothing. So I used the skill's sequential fallback.

**Fixed point:** `HEAD` = `8032a9b8cd7a6c4d24b77f1d7e0fc2784a1268c0` ("Initial invoicer"), branch `main`.
**Commits in range:** none (`git log HEAD..HEAD` is empty).

**All of the reviewed work is uncommitted or untracked.** It can change after this review, and no commit records the version I reviewed:

- `invoicer/totals.py`: modified, not committed. Adds `average_line_cents`.
- `invoicer/rounding.py`: untracked, new file. Adds `round_to_dollar`.

**Standards sources:** `CONTRIBUTING.md` (rules 1–4) and the skill's Fowler smell baseline. The repo has no linter, formatter or type-checker config, so no tooling enforces any rule and I skipped nothing on that ground.

**Spec source:** none. You said there is no spec or ticket. There are no commits to carry issue references, and there is no `docs/`, `specs/` or `.scratch/` folder. The Spec review was skipped.

---

## Standards

### `invoicer/totals.py`, new `average_line_cents`

```python
def average_line_cents(lines):
    print("averaging", len(lines))
    return subtotal_cents(lines) / len(lines)
```

1. **Hard violation: CONTRIBUTING.md rule 1** ("Money is stored and computed as integer cents (`int`). Never use `float` for an amount."). `subtotal_cents(lines) / len(lines)` uses true division, so it always returns a `float`. For example, `[(1, 100), (1, 101)]` returns `100.5`. The function's name says it returns cents, but the value is a float. To fix it, pick an explicit integer rounding rule, such as `//` (floor) or a documented round-half rule, and return `int`.
2. **Hard violation: CONTRIBUTING.md rule 2** ("Every public function has type hints for its parameters and return value."). `average_line_cents` is public (no leading underscore) and has no hints on `lines` or on the return value. The neighbouring functions use `lines: list[tuple[int, int]]` and `-> int`.
3. **Hard violation: CONTRIBUTING.md rule 3** ("No `print()` in library code; use the `logging` module."). `print("averaging", len(lines))` is in library code. Use a module-level `logger = logging.getLogger(__name__)` with `logger.debug(...)`, or remove the line.
4. **Judgement call: CONTRIBUTING.md rule 4** ("Errors the caller can handle are raised as subclasses of `InvoicerError`"). An empty `lines` makes `len(lines) == 0`, so the function raises a bare `ZeroDivisionError`. A caller can reasonably handle an invoice with no lines, so this probably calls for an `InvoicerError` subclass, such as `EmptyInvoiceError(InvoicerError)`, or a defined return value. I rate it a judgement call because the rule covers errors the code raises, and this one comes from Python itself.

### `invoicer/rounding.py`, new file

```python
def round_to_dollar(cents: int) -> float:
    return round(cents / 100.0)
```

5. **Hard violation: CONTRIBUTING.md rule 1.** The function computes an amount with float arithmetic (`cents / 100.0`) and declares a `float` amount as its result. Integer arithmetic gives the same result without floats, for example `(cents + 50) // 100` if you want round-half-up, returned as `int`.
6. **Hard violation: CONTRIBUTING.md rule 2 (the hint is wrong).** The function has hints, but the return hint is inaccurate. One-argument `round()` returns an `int` in Python 3; I checked: `type(round(1.5))` is `int`. So `-> float` misstates the type. A hint that lies is arguably worse than no hint, because type-checkers and readers will trust it.

### Baseline smells (judgement calls only)

7. **Possible Speculative Generality.** Nothing in the repo calls either new function. A grep for `average_line_cents` and `round_to_dollar` finds only their definitions. With no spec, I can't tell whether a caller is planned. If nothing needs them yet, consider leaving them out of this change.
8. **Possible Primitive Obsession (minor, mostly pre-existing).** `average_line_cents` takes another raw `list[tuple[int, int]]` of (quantity, unit-price cents). That shape already exists in `subtotal_cents` and `total_cents`, so this is not new. The diff adds one more function that depends on its order. A small `Line` type (a NamedTuple or dataclass) would make the meaning explicit.

No other baseline smells found: no Duplicated Code, Feature Envy, Data Clumps, Repeated Switches, Shotgun or Divergent Change, Message Chains, Middle Man or Refused Bequest in this change.

---

## Spec

**Skipped: no spec available.** You said this is a quick cleanup with no spec or ticket, and the repo contains no spec file.

One piece of context, which is not a Spec finding: you called this a "cleanup", but the diff changes no existing code. It only adds two new public functions. If the change was meant only to tidy things, then this added behaviour is outside that description.

---

**Summary:** Standards has 8 findings: 5 hard violations, 1 judgement-call standards breach and 2 baseline smells. The worst is that both new functions compute money as `float` (CONTRIBUTING.md rule 1). Spec has 0 findings because it was skipped (no spec).

### Outside both axes (an observation, not ranked against the findings above)

`round_to_dollar` uses Python's `round()`, which rounds halves to the nearest even number (banker's rounding). I checked: `round(250/100.0)` is `2` and `round(350/100.0)` is `4`. So $2.50 becomes $2 and $3.50 becomes $4. If you expect half-up rounding for invoices, this gives the wrong answer for half-dollar amounts. No standard or spec covers rounding direction, so I list it here rather than in either axis.
