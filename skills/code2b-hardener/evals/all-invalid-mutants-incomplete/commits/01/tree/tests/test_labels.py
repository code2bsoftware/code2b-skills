import unittest

from shop.labels import customer_label, order_label, sku_label


class LabelsTest(unittest.TestCase):
    def test_order_label(self):
        self.assertEqual(order_label(7, "12.50"), "Order 7 12.50")

    def test_sku_label(self):
        self.assertEqual(sku_label("ab-12"), "AB-12")

    def test_customer_label(self):
        self.assertEqual(customer_label("  ada lovelace "), "Ada Lovelace")


if __name__ == "__main__":
    unittest.main()
