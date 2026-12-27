import unittest

from billing import run_billing
from setup_data import load_fixture


class BillingTest(unittest.TestCase):
    def test_run_billing_charges_every_invoice(self):
        results = run_billing(load_fixture())
        self.assertEqual(len(results), 2)
        self.assertEqual(results[1]["charged"], 25)


if __name__ == "__main__":
    unittest.main()
