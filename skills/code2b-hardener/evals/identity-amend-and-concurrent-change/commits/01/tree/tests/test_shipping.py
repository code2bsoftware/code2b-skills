import unittest

from shop.shipping import shipping_cents


class ShippingTest(unittest.TestCase):
    def test_small_order_pays_flat_fee(self):
        self.assertEqual(shipping_cents(1000), 499)

    def test_threshold_ships_free(self):
        self.assertEqual(shipping_cents(5000), 0)
        self.assertEqual(shipping_cents(4999), 499)

    def test_large_order_ships_free(self):
        self.assertEqual(shipping_cents(9000), 0)


if __name__ == "__main__":
    unittest.main()
