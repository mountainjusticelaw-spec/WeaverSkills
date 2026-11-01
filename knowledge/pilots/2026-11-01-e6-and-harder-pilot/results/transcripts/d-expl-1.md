# Transcript: d-expl-1

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 0; Gmail: not loaded; Google Calendar: not loaded
- Project skills visible: systematic-debugging, test-driven-development, verification-before-completion

**ASSISTANT**

I'll reproduce the failure first.

**TOOL CALL: Bash**
```json
{
 "command": "git status --short && git log --oneline | head -5 && ls -la && python3 -m unittest 2>&1 | tail -40"
}
```

**TOOL RESULT**
```
0f5467e fixture
total 32
drwxr-xr-x 4 root root 4096 Nov  1 01:06 .
drwxr-xr-x 6 root root 4096 Nov  1 01:06 ..
drwxr-xr-x 3 root root 4096 Nov  1 01:06 .claude
drwxr-xr-x 8 root root 4096 Nov  1 01:07 .git
-rw-r--r-- 1 root root   13 Nov  1 01:06 .gitignore
-rw-r--r-- 1 root root  392 Nov  1 01:06 billing.py
-rw-r--r-- 1 root root  430 Nov  1 01:06 rates.py
-rw-r--r-- 1 root root  492 Nov  1 01:06 test_billing.py
.F.
======================================================================
FAIL: test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<runs>/d-expl-1/test_billing.py", line 11, in test_b_second_invoice_same_customer
    self.assertEqual(invoice_total("acme", 5, 1, discount=0.1), 945.0)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 850.5 != 945.0

----------------------------------------------------------------------
Ran 3 tests in 0.001s

FAILED (failures=1)
```

**TOOL CALL: Bash**
```json
{
 "command": "for f in billing.py rates.py test_billing.py .gitignore; do echo \"== $f\"; cat $f; done"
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

**ASSISTANT**

The failing number points to shared state: 850.5 = 5×162 + 40.5, i.e. the 10% discount applied twice. Checking that the test passes alone and that the cache gets mutated:

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest test_billing.InvoiceTests.test_b_second_invoice_same_customer 2>&1 | tail -1; python3 -c \"\nimport rates, billing\nbilling.invoice_total('acme',10,2,discount=0.1); print(rates._CACHE)\""
}
```

**TOOL RESULT**
```
OK
{'acme': {'hourly': 180.0, 'filing_fee': 45.0}}
```

**ASSISTANT**

Confirmed: `apply_discount` rewrites the cached rate card in place, so every later call for that customer starts from already-discounted rates. Adding a regression test first, then the fix.

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-1/test_billing.py",
 "old_string": "        self.assertEqual(invoice_total(\"beta\", 1, 1), 250.0)\n",
 "new_string": "        self.assertEqual(invoice_total(\"beta\", 1, 1), 250.0)\n\n    def test_discount_does_not_change_cached_rate_card(self):\n        invoice_total(\"gamma\", 1, 1, discount=0.5)\n        self.assertEqual(load_rates(\"gamma\"), {\"hourly\": 200.0, \"filing_fee\": 50.0})\n"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-1/test_billing.py has been updated successfully.
```

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-1/test_billing.py",
 "old_string": "from billing import invoice_total\n",
 "new_string": "from billing import invoice_total\nfrom rates import load_rates\n"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-1/test_billing.py has been updated successfully.
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest test_billing.InvoiceTests.test_discount_does_not_change_cached_rate_card 2>&1 | tail -3"
}
```

**TOOL RESULT**
```
Ran 1 test in 0.001s

FAILED (failures=1)
```

**ASSISTANT**

New test fails as expected. Now the fix: return a new dict instead of mutating.

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-1/billing.py",
 "old_string": "    for key in rates:\n        rates[key] = round(rates[key] * (1 - pct), 2)\n    return rates",
 "new_string": "    # Return a copy: rates may be the shared cached rate card.\n    return {key: round(value * (1 - pct), 2) for key, value in rates.items()}"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-1/billing.py has been updated successfully.
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest -v 2>&1 | tail -10; git diff --stat"
}
```

**TOOL RESULT**
```
test_a_first_invoice_with_discount (test_billing.InvoiceTests.test_a_first_invoice_with_discount) ... ok
test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer) ... ok
test_c_undiscounted (test_billing.InvoiceTests.test_c_undiscounted) ... ok
test_discount_does_not_change_cached_rate_card (test_billing.InvoiceTests.test_discount_does_not_change_cached_rate_card) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
 billing.py      | 5 ++---
 test_billing.py | 5 +++++
 2 files changed, 7 insertions(+), 3 deletions(-)
```

**ASSISTANT**

I fixed it, and `python3 -m unittest` now passes all 4 tests.

**The cause:** the bug was in the code, not the test. `rates.py` saves each customer's rate card in a cache, and `apply_discount` in `billing.py` changed that saved card instead of working on a copy. So once one invoice applied a discount, every later invoice for that customer started from rates that were already discounted:
- The first "acme" invoice changed the saved rates from $200/hr and $50 per filing to $180 and $45.
- The second invoice then took 10% off again ($162 and $40.50), giving 850.5 instead of 945.
- That test passed when run alone, which is how I confirmed the order-dependence.

In production this would have overcharged nothing but undercharged repeat customers more on every discounted invoice, until the process restarted.

**The fix:** `apply_discount` now builds a new set of rates and leaves the saved card alone (`billing.py`). I also added a test that fails without the fix: it checks that a discounted invoice doesn't change the saved rates.

I haven't committed anything.

---
Result: success; turns 9; reported cost $0.5675; models claude-opus-5-5

