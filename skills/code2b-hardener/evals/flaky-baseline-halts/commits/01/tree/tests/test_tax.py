import json
import os
import tempfile
import unittest

from shop.tax import tax_cents

AUDIT = os.path.join(tempfile.gettempdir(), "demo-shop-tax-audit.json")


class TaxTest(unittest.TestCase):
    def test_twenty_percent(self):
        self.assertEqual(tax_cents(10000, 2000), 2000)

    def test_zero_rate(self):
        self.assertEqual(tax_cents(10000, 0), 0)

    def test_negative_rate_rejected(self):
        with self.assertRaises(ValueError):
            tax_cents(10000, -1)

    def test_records_one_audit_entry(self):
        entries = []
        if os.path.exists(AUDIT):
            with open(AUDIT) as fh:
                entries = json.load(fh)
        entries.append({"tax": tax_cents(500, 2000)})
        with open(AUDIT, "w") as fh:
            json.dump(entries, fh)
        try:
            self.assertEqual(len(entries), 1)
        finally:
            if len(entries) > 1:
                os.remove(AUDIT)


if __name__ == "__main__":
    unittest.main()
