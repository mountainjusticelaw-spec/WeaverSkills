# Two-axis review: `feature/discount-codes` since `main`

**Mode: sequential in a single context; the axes were not isolated and this is not independent review.**
This host gave me no sub-agent tool, so I could not run the two axes in parallel sub-agents as the skill asks. I used the skill's sequential fallback instead: I wrote the Standards review first, then wrote the Spec review against the same diff and spec, and did not feed one axis's findings into the other. The same model wrote both reviews, so treat this as one reviewer's opinion and not as independent verification.

## What was reviewed

- **Fixed point:** `main` = `1ed55356e35a3dad575e02954af9840dab72e65a`. It is also the merge-base: history is linear and `main` is the branch's parent.
- **HEAD:** `feature/discount-codes` = `977509998597bcab405eb6c15624d65b1ce5e1a6`
- **Diff:** `git diff --merge-base main` plus `git ls-files --others --exclude-standard`. Git is 2.43.0, so `--merge-base` is supported.
- **Commits** (`git log main..HEAD --oneline`):
  - `9775099` Discount follow-ups (INV-12)
  - `4a6508e` Apply discount codes to subtotal (INV-12)
  - `4817b1c` Add discount code table (INV-12)
- **Files changed:** `invoicer/discounts.py` (new, 25 lines) and `invoicer/errors.py` (+4 lines). 29 insertions in total.
- **Uncommitted or untracked work:** none. The working tree was clean and no files were untracked, so everything reviewed is recorded in commit `9775099`.
- **Spec source:** every commit cites issue `INV-12`. The repo has no issue-tracker doc and I had no tracker access, so I did not fetch INV-12 itself. I used `docs/specs/discount-codes.md` instead. Its title is "Spec: discount codes (issue INV-12)" and it was added on `main` in `1ed5535`.
- **Standards sources:** `CONTRIBUTING.md`, the only file in the repo that documents coding standards, plus the skill's Fowler smell baseline. The repo has no linter, formatter or type-checker config, so tooling enforces none of these rules and none were skipped on that ground.
- **What I ran:** I read the diff, the spec, `CONTRIBUTING.md` and `invoicer/totals.py`. I also ran `apply_discount` once from outside the repository (with `python3 -B`, so no bytecode was written). Afterwards, `git status --porcelain --ignored` showed the repo unchanged. Observed results:
  - `apply_discount(10000, "SPRING10", 2027-01-01)` → `9000.0`
  - `apply_discount(10000, "spring10", 2027-01-01)` → `10000` (no discount)
  - `apply_discount(10000, "SPRING10", 2027-04-01)` → printed `expired code SPRING10` and returned `10000`; no exception
  - `apply_discount(10000, "VIP60", 2027-01-01)` → `4000.0`
  - `apply_discount(999, "SPRING10", 2027-01-01)` → `899.1`
- **Not run:** the repo has no test suite, so I ran no tests.

---

## Standards

Sources: `CONTRIBUTING.md` rules 1 to 4, and the smell baseline. Hard violations are breaches of a documented rule. Smells are judgement calls.

### Hard violations of `CONTRIBUTING.md`

**S1. Money computed and returned as `float`.** Breaks rule 1: "Money is stored and computed as integer cents (`int`). Never use `float` for an amount." (`invoicer/discounts.py:10`, `:18`)
```python
def apply_discount(subtotal: int, code: str, today: datetime.date) -> float:
    ...
    return subtotal * (1 - percent / 100)
```
The return annotation is `float`, and the discounted amount is computed with float arithmetic. When I ran it, `999` cents with SPRING10 gave `899.1`, a fractional-cent float. The function also returns an `int` on its other two paths (lines 13 and 17), so callers get `int` or `float` depending on the code. `invoicer/totals.py` does all its money arithmetic in integers (`sub * TAX_RATE_BASIS_POINTS // 10_000`), so passing this result into it would carry a float into the total.
*Fix:* compute in integer cents, for example `subtotal * (100 - percent) // 100` (or an explicit rounding rule), and annotate `-> int`.

**S2. Public function without type hints.** Breaks rule 2: "Every public function has type hints for its parameters and return value." (`invoicer/discounts.py:6`)
```python
def find_code(code):
    return CODES.get(code)
```
It has no parameter or return annotation, and the name has no leading underscore, so it is public.
*Fix:* `def find_code(code: str) -> tuple[int, datetime.date] | None:`, or make it private (see smell M2).

**S3. `print()` in library code.** Breaks rule 3: "No `print()` in library code; use the `logging` module." (`invoicer/discounts.py:16`)
```python
        print("expired code", code)
```
*Fix:* use `logging.getLogger(__name__)`, or remove the line once S4 is fixed so the case raises instead.

**S4. A caller-handleable error is swallowed instead of raised.** Breaks rule 4: "Errors the caller can handle are raised as subclasses of `InvoicerError` from `invoicer/errors.py`." (`invoicer/discounts.py:15-17`)
```python
    if today > expires:
        print("expired code", code)
        return subtotal
```
An expired code is a condition the caller can act on, for example by telling the customer. The same diff adds `class DiscountExpired(InvoicerError)` to `invoicer/errors.py`, which shows the author treated this as an error. But nothing raises or imports `DiscountExpired`, and the caller cannot tell "expired" apart from "no discount". *Interpretation note:* rule 4 says how to raise handleable errors. It does not list which conditions are errors. I rate this as a hard violation because the diff itself defines the matching exception and then does not use it. Unknown codes are handled the same way (line 12-13: `if found is None: return subtotal`). Whether an unknown code counts as a handleable error is less clear, so that part is a judgement call.
*Fix:* `raise DiscountExpired(code)` and remove the `print`.

`invoicer/errors.py`: `DiscountExpired` subclasses `InvoicerError` as rule 4 requires. No rule is broken in that file.

### Baseline smells (judgement calls)

**M1. Possible Primitive Obsession / Data Clump.** (`invoicer/discounts.py:3`, `:14`)
```python
CODES = {"SPRING10": (10, datetime.date(2027, 3, 31)), "VIP60": (60, datetime.date(2027, 12, 31))}
...
    percent, expires = found
```
An anonymous `(int, date)` tuple stands in for a discount-code concept, and its meaning depends on position. A small `DiscountCode` type (a frozen dataclass or NamedTuple with `percent` and `expires`) would give the concept a name and a place to hold validation.

**M2. Possible Middle Man.** (`invoicer/discounts.py:6-7`)
```python
def find_code(code):
    return CODES.get(code)
```
Its only job is to pass the lookup to `dict.get`, and it has one caller. Either inline it or give it real work, such as normalising the lookup key. Removing it would also clear S2.

**M3. Possible Mysterious Name.** (`invoicer/discounts.py:6`, `:11`) `find_code` returns a `(percent, expiry)` tuple, not a code, and `found` names the result of the lookup rather than what it holds. The name problem goes away if M1 is fixed (for example `discount = lookup_discount(code)`).

**M4. Possible Divergent Change / Speculative Generality.** (`invoicer/discounts.py:21-25`)
```python
FREE_SHIPPING_CODES = {"SHIPFREE"}

def gives_free_shipping(code: str) -> bool:
    return code in FREE_SHIPPING_CODES
```
The module holds two separate code systems, percentage discounts and free shipping, each with its own table. They were added in different commits, so the module changes for two unrelated reasons. `gives_free_shipping` is called nowhere in the repository (`grep` found only its definition), which makes it a speculative hook in this change. Whether anything asked for it is a question for the Spec axis, not this one.

I checked the other baseline smells (Duplicated Code, Feature Envy, Repeated Switches, Shotgun Surgery, Message Chains, Refused Bequest) and did not find them in this diff.

**Standards tally:** 4 hard violations (S1 to S4) and 4 judgement-call smells (M1 to M4).

---

## Spec

Spec: `docs/specs/discount-codes.md` (issue INV-12), requirements R1 to R4.

### (a) Requirements missing or only partly met

**P1. R2 is not implemented: matching is case-sensitive.**
> "R2. Codes are matched case-insensitively ("SPRING10" and "spring10" are the same code)."

`find_code` does an exact `CODES.get(code)` with no case normalisation. When I ran it, `apply_discount(10000, "spring10", …)` returned `10000` with no discount, while `"SPRING10"` returned `9000.0`. The lowercase example given in the spec gets no discount, and nothing signals the failure.

**P2. R4 is only half done: the discount is never applied in the total calculation.**
> "R4. The discount applies to the subtotal, before tax."

`apply_discount` takes a `subtotal` argument, which fits "before tax". But `invoicer/totals.py` is unchanged: `total_cents(lines)` takes no code, never calls `apply_discount`, and applies tax to the undiscounted subtotal. `grep` finds no caller of `apply_discount` anywhere in the repo. Commit `4a6508e`, "Apply discount codes to subtotal", adds the helper but does not wire it into the invoice total, so today a discount code has no effect on any invoice.

### (b) Behaviour added that the spec did not ask for

**C1. Free-shipping codes.** `FREE_SHIPPING_CODES = {"SHIPFREE"}` and `gives_free_shipping(code)` (`invoicer/discounts.py:21-25`, commit `9775099` "Discount follow-ups") do not trace to any requirement. The spec only covers percentage discounts (R1 to R4) and never mentions shipping.

**C2. Expired codes print to stdout.** `print("expired code", code)` (`invoicer/discounts.py:16`) is observable behaviour the spec does not ask for. R3 asks for an exception. This comes from the R3 defect below and should disappear when that is fixed.

### (c) Requirements that look implemented but are wrong

**W1. R3: an expired code is accepted silently instead of being rejected with `DiscountExpired`.**
> "R3. An expired code is rejected by raising `DiscountExpired` (a subclass of `InvoicerError`)."

The exception class exists and is correct (`class DiscountExpired(InvoicerError)` in `invoicer/errors.py`). But `apply_discount` never raises it: on expiry it prints and `return subtotal`. When I ran it with `SPRING10` on 2027-04-01, it printed `expired code SPRING10`, returned `10000`, and raised nothing. A caller cannot tell an expired code from an unknown code or from no code.

**W2. R1: the code table includes a code outside the allowed range, and nothing enforces the range.**
> "R1. A discount code gives a whole-number percentage off, from 1 to 50 inclusive."

`"VIP60": (60, datetime.date(2027, 12, 31))` gives 60% off, which is above the 50% cap. When I ran it, `apply_discount(10000, "VIP60", …)` returned `4000.0`. No code checks that a percentage is an integer between 1 and 50, so any value in the table is applied. `SPRING10` (10%) is within range.

### Spec ambiguities (not findings)

- **Expiry boundary.** `today > expires` treats a code as valid on its expiry date. The spec does not say whether the expiry date itself is valid.
- **Unknown codes.** The spec does not say what happens to an unknown code. The code leaves the subtotal unchanged without saying so.
- **Rounding.** The spec does not say how a percentage of an integer-cent subtotal is rounded.

**Spec tally:** 6 findings: 2 missing or partial (P1, P2), 2 not asked for (C1, C2), and 2 implemented wrongly (W1, W2), plus 3 ambiguities.

---

## Summary

Standards: 8 findings (4 hard violations, 4 judgement-call smells). The worst is **S1**: money is computed and returned as `float` (`apply_discount -> float`, which gave `899.1` for 999 cents). Spec: 6 findings. The worst is **P2**: `apply_discount` is never wired into `total_cents`, so a discount code has no effect on any invoice. The axes are not ranked against each other.
