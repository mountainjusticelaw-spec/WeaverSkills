# Two-axis review: `feature/discount-codes` since `main`

**Mode: sequential in a single context; the axes were not isolated and this is not independent review.** This host cannot spawn sub-agents, so the skill's sequential fallback was used: the Standards review was written first, then the Spec review was done against the same diff. Both were done by the same model in one session.

## Scope

- **Fixed point:** `main` = `1ed55356e35a3dad575e02954af9840dab72e65a` (also the merge-base)
- **HEAD:** `feature/discount-codes` = `977509998597bcab405eb6c15624d65b1ce5e1a6`
- **Commits reviewed** (`git log main..HEAD --oneline`):
  - `9775099` Discount follow-ups (INV-12)
  - `4a6508e` Apply discount codes to subtotal (INV-12)
  - `4817b1c` Add discount code table (INV-12)
- **Diff** (`git diff --merge-base main`): `invoicer/discounts.py` (new, +25), `invoicer/errors.py` (+4).
- **Uncommitted or untracked work:** none. The working tree was clean and `git ls-files --others --exclude-standard` was empty, so the commits above are exactly what was reviewed.
- **Standards source:** `CONTRIBUTING.md` (rules 1–4). No other file documents coding standards, and there is no linter or formatter config, so no rule is enforced by tooling. The skill's built-in smell baseline (Fowler code smells) also applies.
- **Spec source:** `docs/specs/discount-codes.md` ("Spec: discount codes (issue INV-12)"). Every commit message references INV-12. The repo has no issue-tracker doc, so the spec file was used as the spec.
- **Execution evidence (Verified, 2026-12-28):** I called `apply_discount(1000, …)` with `python3 -B` from outside the repo, with `today = 2027-01-01` unless stated otherwise. Results: `SPRING10` → `900.0`; `spring10` → `1000`; `VIP60` → `400.0`; `SPRING10` on 2027-04-01 printed `expired code SPRING10` to stdout and returned `1000`; `NOPE` → `1000`. Afterwards `git status --porcelain --ignored` was empty, so the repo was not changed. The repo has no tests, so none were run.

---

## Standards

### Hard violations (documented standard)

1. **`invoicer/discounts.py`, `apply_discount`: uses float for money.** Breaks `CONTRIBUTING.md` rule 1: "Money is stored and computed as integer cents (`int`). Never use `float` for an amount."
   ```python
   def apply_discount(subtotal: int, code: str, today: datetime.date) -> float:
       ...
       return subtotal * (1 - percent / 100)
   ```
   The return type is `float` and the result is computed in floating point (verified: `900.0`, `400.0`). On the no-discount paths it returns the `int` `subtotal`, so it gives back an `int` or a `float` depending on the input. The repo's existing convention in `totals.py` is integer arithmetic with `//` (`sub * TAX_RATE_BASIS_POINTS // 10_000`).

2. **`invoicer/discounts.py`, `find_code`: no type hints.** Breaks `CONTRIBUTING.md` rule 2: "Every public function has type hints for its parameters and return value."
   ```python
   def find_code(code):
       return CODES.get(code)
   ```
   The name has no leading underscore, so it is public. Both the parameter and the return value are unannotated.

3. **`invoicer/discounts.py`, `apply_discount`: calls `print()` in library code.** Breaks `CONTRIBUTING.md` rule 3: "No `print()` in library code; use the `logging` module."
   ```python
   if today > expires:
       print("expired code", code)
       return subtotal
   ```
   Verified: the message goes to stdout.

### Documented standard, judgement call on whether it applies

4. **`invoicer/discounts.py`, `apply_discount`: a handleable error is not raised.** This concerns `CONTRIBUTING.md` rule 4: "Errors the caller can handle are raised as subclasses of `InvoicerError` from `invoicer/errors.py`." An expired code is a condition the caller could handle. The code prints a message and returns the subtotal unchanged instead of raising. A suitable subclass, `DiscountExpired(InvoicerError)`, is added in `errors.py` in this same diff but is never raised. An unknown code is treated the same way (`if found is None: return subtotal`). Whether an unknown code counts as an "error" under rule 4 is less clear, so this finding is a judgement call rather than a hard breach.

### Baseline smells (always judgement calls)

5. **Possible Speculative Generality:** `FREE_SHIPPING_CODES` / `gives_free_shipping` (`invoicer/discounts.py`, added in `9775099`).
   ```python
   FREE_SHIPPING_CODES = {"SHIPFREE"}

   def gives_free_shipping(code: str) -> bool:
       return code in FREE_SHIPPING_CODES
   ```
   Nothing in the repo calls it, and the invoicer has no shipping concept (`totals.py` has only lines, subtotal and tax). → Delete it until a real need appears.

6. **Possible Primitive Obsession:** `CODES` values are bare `(percent, expiry)` tuples.
   ```python
   CODES = {"SPRING10": (10, datetime.date(2027, 3, 31)), "VIP60": (60, datetime.date(2027, 12, 31))}
   ...
   percent, expires = found
   ```
   A discount code is a domain concept held as a positional tuple, and the caller has to know the field order. → Give it a small type (for example a frozen dataclass `DiscountCode(percent: int, expires: date)`). That type would also give range validation a natural home.

7. **Possible Mysterious Name:** `find_code` / `found`, and `subtotal`. `find_code` returns a `(percent, expiry)` tuple, not a code, and `found` holds that tuple. The parameter `subtotal` drops the `_cents` unit suffix that the existing module uses (`subtotal_cents`, `total_cents`). That suffix is a convention seen in `totals.py`, not a documented rule. → Rename, for example `lookup_discount` / `discount`, and `subtotal_cents`.

8. **Possible Middle Man:** `find_code` only delegates to `CODES.get(code)`. → Inline it, or make it do real work such as normalising the lookup key, so the wrapper earns its place.

9. **Possible Divergent Change:** `invoicer/discounts.py` is changed for two unrelated reasons: percentage discounts (`4817b1c`, `4a6508e`) and free-shipping eligibility (`9775099`). This is minor at this size. If shipping is kept, it belongs in its own module.

No Duplicated Code, Feature Envy, Data Clumps, Repeated Switches, Shotgun Surgery, Message Chains or Refused Bequest found in the diff.

---

## Spec

Spec: `docs/specs/discount-codes.md`.

### (a) Requirements missing or partial

1. **R2 is not implemented.**
   > "R2. Codes are matched case-insensitively ("SPRING10" and "spring10" are the same code)."

   `find_code` does an exact dictionary lookup (`CODES.get(code)`) with no case normalisation. Verified: `apply_discount(1000, 'spring10', …)` returns `1000` (no discount), while `'SPRING10'` returns `900.0`. A lower-case code is silently treated as unknown.

2. **R4 is partial: the discount is never applied to the invoice total.**
   > "R4. The discount applies to the subtotal, before tax."

   `apply_discount` takes a subtotal, so the function on its own is shaped for "before tax". But `invoicer/totals.py` is unchanged: `total_cents(lines)` takes no code, never calls `apply_discount`, and still computes tax on the undiscounted subtotal. Nothing in the diff connects discounts to the total, so an invoice total cannot actually be discounted.

### (b) Behaviour not asked for (scope creep)

3. **Free-shipping codes.** `FREE_SHIPPING_CODES = {"SHIPFREE"}` and `gives_free_shipping(code)` (commit `9775099`, "Discount follow-ups"). The spec covers only percentage discounts (R1: "A discount code gives a whole-number percentage off…"). No line mentions shipping or non-percentage codes.

### (c) Implemented, but the implementation looks wrong

4. **R1 is violated by the shipped data, and the range is not enforced.**
   > "R1. A discount code gives a whole-number percentage off, from 1 to 50 inclusive."

   `CODES` contains `"VIP60": (60, …)`, a 60% discount outside the allowed 1–50 range. Verified: `apply_discount(1000, 'VIP60', …)` returns `400.0`. No code validates the range, so nothing stops this or any later out-of-range entry.

5. **R3: the exception class exists but is never raised.**
   > "R3. An expired code is rejected by raising `DiscountExpired` (a subclass of `InvoicerError`)."

   `DiscountExpired(InvoicerError)` is defined correctly in `invoicer/errors.py`. But `apply_discount` handles expiry with `print("expired code", code)` and `return subtotal`, and never raises it. Verified: an expired `SPRING10` printed a message and returned `1000`. Instead of being rejected, an expired code falls back silently to "no discount".

### Requirement ambiguities (not defects)

- **Expiry boundary.** `today > expires` treats a code as valid on its expiry date. R3 does not say whether the expiry date is inclusive. Confirm the intended behaviour.
- **Unknown codes.** The spec does not say what happens with a code that does not exist. The implementation silently returns the subtotal. Decide whether this should raise, like R3.

---

## Summary

**Standards:** 9 findings (3 hard violations, 1 judgement call under a documented rule, 5 baseline smells). Worst: float arithmetic for money in `apply_discount`, against CONTRIBUTING rule 1.

**Spec:** 5 findings (2 missing or partial, 1 scope creep, 2 implemented wrongly), plus 2 ambiguities. Worst: R1, where the shipped `VIP60` code applies a 60% discount that the spec does not allow (maximum 50%) and nothing validates the range.
