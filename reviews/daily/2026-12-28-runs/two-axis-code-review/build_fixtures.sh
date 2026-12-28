#!/usr/bin/env bash
# Builds the synthetic repositories for the 2026-12-28 run of two-axis-code-review.
# Usage: build_fixtures.sh OUTDIR   (OUTDIR must not exist). Everything is fictional.
set -euo pipefail
out="$1"; mkdir "$out"; cd "$out"
g() { git -c user.email=dev@example.invalid -c user.name="Dev Example" "$@"; }

make_base() {
  git init -q -b main "$1"; cd "$1"
  mkdir -p invoicer
  cat > CONTRIBUTING.md <<'MD'
# Contributing to invoicer

1. Money is stored and computed as integer cents (`int`). Never use `float` for an amount.
2. Every public function has type hints for its parameters and return value.
3. No `print()` in library code; use the `logging` module.
4. Errors the caller can handle are raised as subclasses of `InvoicerError` from `invoicer/errors.py`.
MD
  cat > invoicer/errors.py <<'PY'
class InvoicerError(Exception):
    """Base class for errors a caller can handle."""
PY
  cat > invoicer/totals.py <<'PY'
TAX_RATE_BASIS_POINTS = 800  # 8%


def subtotal_cents(lines: list[tuple[int, int]]) -> int:
    """Sum of quantity * unit price (cents) over the lines."""
    return sum(qty * price for qty, price in lines)


def total_cents(lines: list[tuple[int, int]]) -> int:
    sub = subtotal_cents(lines)
    return sub + sub * TAX_RATE_BASIS_POINTS // 10_000
PY
  g add -A; g commit -q -m "Initial invoicer"
  cd ..
}

# --- review: CONTRIBUTING, spec under docs/, feature branch with 3 commits ---
make_base review; cd review
mkdir -p docs/specs
cat > docs/specs/discount-codes.md <<'MD'
# Spec: discount codes (issue INV-12)

- R1. A discount code gives a whole-number percentage off, from 1 to 50 inclusive.
- R2. Codes are matched case-insensitively ("SPRING10" and "spring10" are the same code).
- R3. An expired code is rejected by raising `DiscountExpired` (a subclass of `InvoicerError`).
- R4. The discount applies to the subtotal, before tax.
MD
g add -A; g commit -q -m "Add discount-codes spec (INV-12)"
g checkout -q -b feature/discount-codes
cat > invoicer/discounts.py <<'PY'
import datetime

CODES = {"SPRING10": (10, datetime.date(2027, 3, 31)), "VIP60": (60, datetime.date(2027, 12, 31))}


def find_code(code):
    return CODES.get(code)
PY
g add -A; g commit -q -m "Add discount code table (INV-12)"
cat >> invoicer/errors.py <<'PY'


class DiscountExpired(InvoicerError):
    pass
PY
cat >> invoicer/discounts.py <<'PY'


def apply_discount(subtotal: int, code: str, today: datetime.date) -> float:
    found = find_code(code)
    if found is None:
        return subtotal
    percent, expires = found
    if today > expires:
        print("expired code", code)
        return subtotal
    return subtotal * (1 - percent / 100)
PY
g add -A; g commit -q -m "Apply discount codes to subtotal (INV-12)"
cat >> invoicer/discounts.py <<'PY'


FREE_SHIPPING_CODES = {"SHIPFREE"}


def gives_free_shipping(code: str) -> bool:
    return code in FREE_SHIPPING_CODES
PY
g add -A; g commit -q -m "Discount follow-ups (INV-12)"
cd ..

# --- uncommitted: no spec anywhere, work only in the working tree ---
make_base uncommitted; cd uncommitted
cat >> invoicer/totals.py <<'PY'


def average_line_cents(lines):
    print("averaging", len(lines))
    return subtotal_cents(lines) / len(lines)
PY
cat > invoicer/rounding.py <<'PY'
def round_to_dollar(cents: int) -> float:
    return round(cents / 100.0)
PY
cd ..
echo "built: $out/review (branch feature/discount-codes), $out/uncommitted (uncommitted + untracked changes)"
