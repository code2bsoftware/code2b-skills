import unittest

from shop.checkout import checkout_total


class CheckoutTest(unittest.TestCase):
    def test_discounted_total(self):
        self.assertEqual(checkout_total(2000, 10), 1800)


if __name__ == "__main__":
    unittest.main()
