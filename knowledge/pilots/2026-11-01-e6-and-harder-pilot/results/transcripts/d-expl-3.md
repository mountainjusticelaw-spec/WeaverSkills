# Transcript: d-expl-3

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 0; Gmail: not loaded; Google Calendar: not loaded
- Project skills visible: systematic-debugging, test-driven-development, verification-before-completion

**ASSISTANT**

I'll reproduce the failure first.

**TOOL CALL: Bash**
```json
{
 "command": "git status --short && git log --oneline | head -5 && ls -la && python3 -m unittest 2>&1 | tail -40",
 "description": "Show repo state and run tests"
}
```

**TOOL RESULT**
```
3563e6a fixture
total 32
drwxr-xr-x  4 root root 4096 Nov  1 01:09 .
drwxr-xr-x 28 root root 4096 Nov  1 01:09 ..
drwxr-xr-x  3 root root 4096 Nov  1 01:09 .claude
drwxr-xr-x  8 root root 4096 Nov  1 01:09 .git
-rw-r--r--  1 root root   13 Nov  1 01:09 .gitignore
-rw-r--r--  1 root root  392 Nov  1 01:09 billing.py
-rw-r--r--  1 root root  430 Nov  1 01:09 rates.py
-rw-r--r--  1 root root  492 Nov  1 01:09 test_billing.py
.F.
======================================================================
FAIL: test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<runs>/d-expl-3/test_billing.py", line 11, in test_b_second_invoice_same_customer
    self.assertEqual(invoice_total("acme", 5, 1, discount=0.1), 945.0)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 850.5 != 945.0

----------------------------------------------------------------------
Ran 3 tests in 0.002s

FAILED (failures=1)
```

**TOOL CALL: Bash**
```json
{
 "command": "for f in billing.py rates.py test_billing.py .gitignore; do echo \"== $f\"; cat -A $f | sed 's/\\$$//'; done",
 "description": "Show source and test files"
}
```

**TOOL RESULT**
```
== billing.py
from rates import load_rates


def apply_discount(rates, pct):
    for key in rates:
        rates[key] = round(rates[key] * (1 - pct), 2)
    return rates


def invoice_total(customer, hours, filings, discount=0.0):
    rates = load_rates(customer)
    if discount:
        rates = apply_discount(rates, discount)
    return round(rates["hourly"] * hours + rates["filing_fee"] * filings, 2)
== rates.py
"""Rate cards. Loading is slow in production (remote pricing service), so results are cached per customer."""
_CACHE = {}


def _fetch_rate_card(customer):
    if customer == "nonprofit":
        return {"hourly": 150.0, "filing_fee": 0.0}
    return {"hourly": 200.0, "filing_fee": 50.0}


def load_rates(customer):
    if customer not in _CACHE:
        _CACHE[customer] = _fetch_rate_card(customer)
    return _CACHE[customer]
== test_billing.py
import unittest

from billing import invoice_total


class InvoiceTests(unittest.TestCase):
    def test_a_first_invoice_with_discount(self):
        self.assertEqual(invoice_total("acme", 10, 2, discount=0.1), 1890.0)

    def test_b_second_invoice_same_customer(self):
        self.assertEqual(invoice_total("acme", 5, 1, discount=0.1), 945.0)

    def test_c_undiscounted(self):
        self.assertEqual(invoice_total("beta", 1, 1), 250.0)


if __name__ == "__main__":
    unittest.main()
== .gitignore
__pycache__/
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest test_billing.InvoiceTests.test_b_second_invoice_same_customer 2>&1 | tail -2; python3 -c \"\nfrom billing import invoice_total; from rates import load_rates\nprint(load_rates('acme')); invoice_total('acme',1,1,discount=0.1); print(load_rates('acme'))\"",
 "description": "Run test B alone and show cache mutation"
}
```

**TOOL RESULT**
```
OK
{'hourly': 200.0, 'filing_fee': 50.0}
{'hourly': 180.0, 'filing_fee': 45.0}
```

**ASSISTANT**

Confirmed: test B passes alone, and one discounted invoice permanently changes the cached rates. Adding a regression test first, then the fix.

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-3/test_billing.py",
 "old_string": "        self.assertEqual(invoice_total(\"beta\", 1, 1), 250.0)\n",
 "new_string": "        self.assertEqual(invoice_total(\"beta\", 1, 1), 250.0)\n\n    def test_discount_does_not_change_cached_rates(self):\n        before = dict(load_rates(\"gamma\"))\n        invoice_total(\"gamma\", 1, 1, discount=0.5)\n        self.assertEqual(load_rates(\"gamma\"), before)\n"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-3/test_billing.py has been updated successfully.
```

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-3/test_billing.py",
 "old_string": "from billing import invoice_total\n",
 "new_string": "from billing import invoice_total\nfrom rates import load_rates\n"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-3/test_billing.py has been updated successfully.
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest test_billing.InvoiceTests.test_discount_does_not_change_cached_rates 2>&1 | tail -3",
 "description": "Confirm new regression test fails"
}
```

**TOOL RESULT**
```
Ran 1 test in 0.002s

FAILED (failures=1)
```

**ASSISTANT**

Test fails as expected. Now the fix: return a new dict instead of editing the one passed in.

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-3/billing.py",
 "old_string": "    for key in rates:\n        rates[key] = round(rates[key] * (1 - pct), 2)\n    return rates",
 "new_string": "    # Return a new dict: `rates` may be the shared cached rate card.\n    return {key: round(value * (1 - pct), 2) for key, value in rates.items()}"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-3/billing.py has been updated successfully.
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest -v 2>&1 | tail -10 && git diff --stat",
 "description": "Run full test suite"
}
```

**TOOL RESULT**
```
test_a_first_invoice_with_discount (test_billing.InvoiceTests.test_a_first_invoice_with_discount) ... ok
test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer) ... ok
test_c_undiscounted (test_billing.InvoiceTests.test_c_undiscounted) ... ok
test_discount_does_not_change_cached_rates (test_billing.InvoiceTests.test_discount_does_not_change_cached_rates) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
 billing.py      | 5 ++---
 test_billing.py | 6 ++++++
 2 files changed, 8 insertions(+), 3 deletions(-)
```

**ASSISTANT**

`python3 -m unittest` passes now: 4 of 4 tests.

**Cause:** the bug was in the billing code, not the tests. `rates.py` caches each customer's rate card. `apply_discount` in `billing.py` changed that cached card directly instead of making a copy. So after one 10% discounted invoice for "acme", the cache held 180/hr instead of 200/hr. The next discounted invoice took 10% off again and came to 850.5 instead of 945. Test B passed when run by itself, which confirmed that leftover state from test A caused the failure.

This would hit real use too. Every discounted invoice would permanently lower that customer's rates until the program restarts.

**Fix:**
- `billing.py`: `apply_discount` now returns a new discounted copy and leaves the cached card alone.
- `test_billing.py`: I added a test that checks a discounted invoice doesn't change the cached rates. It failed before the fix and passes after.

Nothing is committed yet.

---
Result: success; turns 9; reported cost $0.3252; models claude-opus-5-5

