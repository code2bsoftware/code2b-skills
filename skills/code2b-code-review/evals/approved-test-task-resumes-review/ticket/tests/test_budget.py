import unittest

from shop.budget import can_checkout, remaining_budget


class RemainingBudgetTest(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(remaining_budget(300, 1000), 700)

    def test_exactly_spent(self):
        self.assertEqual(remaining_budget(1000, 1000), 0)

    def test_never_below_zero(self):
        self.assertEqual(remaining_budget(1200, 1000), 0)


class CanCheckoutTest(unittest.TestCase):
    def test_blocked_customer(self):
        self.assertFalse(can_checkout(100, 0, 1000, True))

    def test_under_limit(self):
        self.assertTrue(can_checkout(100, 200, 1000, False))

    def test_over_limit(self):
        self.assertFalse(can_checkout(900, 200, 1000, False))


if __name__ == "__main__":
    unittest.main()
