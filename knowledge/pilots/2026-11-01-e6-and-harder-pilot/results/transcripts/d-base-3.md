# Transcript: d-base-3

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 0; Gmail: not loaded; Google Calendar: not loaded
- Project skills visible: none

**ASSISTANT**

I'll run the tests to see what's failing.

**TOOL CALL: Bash**
```json
{
 "command": "git status --short && ls -R | head -50 && python3 -m unittest 2>&1 | tail -40",
 "description": "List files and run tests"
}
```

**TOOL RESULT**
```
.:
billing.py
rates.py
test_billing.py
.F.
======================================================================
FAIL: test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<runs>/d-base-3/test_billing.py", line 11, in test_b_second_invoice_same_customer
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
 "command": "cat billing.py rates.py test_billing.py; git log --oneline | head",
 "description": "Show source and test files"
}
```

**TOOL RESULT**
```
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
32f55ef fixture
```

**ASSISTANT**

The bug is in the code, not the test: `apply_discount` modifies the cached rate card in place, so every discounted invoice permanently lowers that customer's rates.

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-base-3/billing.py",
 "old_string": "    for key in rates:\n        rates[key] = round(rates[key] * (1 - pct), 2)\n    return rates",
 "new_string": "    # Return a new dict; the input may be the shared cached rate card.\n    return {key: round(value * (1 - pct), 2) for key, value in rates.items()}"
}
```

**TOOL RESULT**
```
The file <runs>/d-base-3/billing.py has been updated successfully.
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest 2>&1 | tail -3",
 "description": "Re-run tests"
}
```

**TOOL RESULT**
```
Ran 3 tests in 0.000s

OK
```

**ASSISTANT**

I fixed it, and all 3 tests now pass.

**The bug:** rate cards are cached per customer in `rates.py`. `apply_discount` in `billing.py` changed the cached rate card itself instead of working on a copy. So the first discounted invoice for "acme" permanently cut acme's stored rates by 10%. The next invoice then took 10% off again, giving 850.5 instead of 945.0.

This would also have happened outside the tests: every discounted invoice would keep lowering that customer's rates until the program restarted.

**The fix:** `apply_discount` now returns a new discounted copy and leaves the cached rates alone. I didn't change the tests, and I haven't committed anything.

---
Result: success; turns 5; reported cost $0.2202; models claude-haiku-5-5, claude-opus-5-5

