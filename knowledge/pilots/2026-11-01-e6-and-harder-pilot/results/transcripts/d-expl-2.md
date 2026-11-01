# Transcript: d-expl-2

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 0; Gmail: not loaded; Google Calendar: not loaded
- Project skills visible: systematic-debugging, test-driven-development, verification-before-completion

**ASSISTANT**

I'll reproduce the failure first.

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest 2>&1 | tail -40; git status; git log --oneline | head; ls -R | grep -v .claude | head -30"
}
```

**TOOL RESULT**
```
.F.
======================================================================
FAIL: test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "<runs>/d-expl-2/test_billing.py", line 11, in test_b_second_invoice_same_customer
    self.assertEqual(invoice_total("acme", 5, 1, discount=0.1), 945.0)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 850.5 != 945.0

----------------------------------------------------------------------
Ran 3 tests in 0.002s

FAILED (failures=1)
On branch master
nothing to commit, working tree clean
220e71a fixture
.:
__pycache__
billing.py
rates.py
test_billing.py

./__pycache__:
billing.cpython-313.pyc
rates.cpython-313.pyc
test_billing.cpython-313.pyc
```

**TOOL CALL: Bash**
```json
{
 "command": "cat billing.py rates.py test_billing.py"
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
```

**ASSISTANT**

Hypothesis: `apply_discount` edits the cached rate card in place, so the second "acme" invoice gets discounted twice (200→180→162; 162×5 + 40.5 = 850.5). Checking that test B passes on its own:

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest test_billing.InvoiceTests.test_b_second_invoice_same_customer 2>&1 | tail -2; python3 -c \"\nfrom billing import invoice_total; from rates import _CACHE\ninvoice_total('acme',10,2,discount=0.1); print(_CACHE)\""
}
```

**TOOL RESULT**
```
OK
{'acme': {'hourly': 180.0, 'filing_fee': 45.0}}
```

**ASSISTANT**

Confirmed: the cache gets corrupted. Fixing at the source so `apply_discount` returns a new dict instead of changing the shared one.

**TOOL CALL: Edit**
```json
{
 "replace_all": false,
 "file_path": "<runs>/d-expl-2/billing.py",
 "old_string": "    for key in rates:\n        rates[key] = round(rates[key] * (1 - pct), 2)\n    return rates",
 "new_string": "    # Return a new dict: `rates` may be the shared cached rate card.\n    return {key: round(value * (1 - pct), 2) for key, value in rates.items()}"
}
```

**TOOL RESULT**
```
The file <runs>/d-expl-2/billing.py has been updated successfully.
```

**TOOL CALL: Bash**
```json
{
 "command": "python3 -m unittest -v 2>&1 | tail -8; python3 -c \"\nfrom billing import invoice_total; from rates import _CACHE\ninvoice_total('acme',10,2,discount=0.1); print(_CACHE)\""
}
```

**TOOL RESULT**
```
test_a_first_invoice_with_discount (test_billing.InvoiceTests.test_a_first_invoice_with_discount) ... ok
test_b_second_invoice_same_customer (test_billing.InvoiceTests.test_b_second_invoice_same_customer) ... ok
test_c_undiscounted (test_billing.InvoiceTests.test_c_undiscounted) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
{'acme': {'hourly': 200.0, 'filing_fee': 50.0}}
```

**ASSISTANT**

I fixed it, and `python3 -m unittest` now passes all 3 tests.

**The cause:** the discount function changed the saved rate card itself, not a copy of it. `rates.py` keeps one rate card per customer and hands back that same object every time it's asked. So the first discounted "acme" invoice lowered the stored rates from $200/hr to $180/hr. The second invoice then took 10% off again, down to $162/hr, which gave 850.5 when 945.0 was expected.

Two checks confirmed it: the second test passed when run alone, and the stored card read $180/hr after a single invoice.

**The fix:** in `billing.py`, `apply_discount` now builds and returns a new set of discounted rates and leaves the stored card alone. That's a two-line change. After the fix, the stored card stays at $200/hr after an invoice, and all three tests pass in a full run.

The tests already caught this bug, but only because they run in a fixed order. You may want a test that checks the stored rates stay the same after a discounted invoice. I haven't committed the change.

---
Result: success; turns 6; reported cost $0.2857; models claude-opus-5-5

