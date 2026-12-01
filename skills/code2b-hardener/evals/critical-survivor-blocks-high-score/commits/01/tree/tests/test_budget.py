import unittest

from shop.budget import can_checkout, clamp_quantity, loyalty_points, remaining_budget, split_evenly, tier


class RemainingBudgetTest(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(remaining_budget(300, 1000), 700)

    def test_exactly_spent(self):
        self.assertEqual(remaining_budget(1000, 1000), 0)

    def test_overspent_is_zero(self):
        self.assertEqual(remaining_budget(1200, 1000), 0)

    def test_one_below_limit(self):
        self.assertEqual(remaining_budget(999, 1000), 1)


class LoyaltyPointsTest(unittest.TestCase):
    def test_points_per_full_unit(self):
        self.assertEqual(loyalty_points(10100, 2), 202)

    def test_no_points_for_zero(self):
        self.assertEqual(loyalty_points(0, 3), 0)

    def test_no_points_for_refund(self):
        self.assertEqual(loyalty_points(-500, 3), 0)

    def test_small_amount(self):
        self.assertEqual(loyalty_points(100, 1), 1)


class ClampQuantityTest(unittest.TestCase):
    def test_negative_becomes_zero(self):
        self.assertEqual(clamp_quantity(-3), 0)

    def test_zero_stays_zero(self):
        self.assertEqual(clamp_quantity(0), 0)

    def test_positive_unchanged(self):
        self.assertEqual(clamp_quantity(5), 5)


class CanCheckoutTest(unittest.TestCase):
    def test_blocked_customer(self):
        self.assertFalse(can_checkout(100, 0, 1000, True))

    def test_under_limit(self):
        self.assertTrue(can_checkout(100, 200, 1000, False))

    def test_over_limit(self):
        self.assertFalse(can_checkout(900, 200, 1000, False))

    def test_cart_counts_against_limit(self):
        self.assertFalse(can_checkout(600, 500, 1000, False))
        self.assertTrue(can_checkout(400, 500, 1000, False))


class SplitEvenlyTest(unittest.TestCase):
    def test_even(self):
        self.assertEqual(split_evenly(900, 3), [300, 300, 300])

    def test_remainder_goes_to_first_parts(self):
        self.assertEqual(split_evenly(1000, 3), [334, 333, 333])

    def test_single_part(self):
        self.assertEqual(split_evenly(7, 1), [7])

    def test_rejects_zero_parts(self):
        with self.assertRaises(ValueError):
            split_evenly(100, 0)

    def test_rejects_negative_parts(self):
        with self.assertRaises(ValueError):
            split_evenly(100, -2)


class TierTest(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(tier(24999), "basic")

    def test_silver_threshold(self):
        self.assertEqual(tier(25000), "silver")

    def test_below_gold(self):
        self.assertEqual(tier(99999), "silver")

    def test_gold_threshold(self):
        self.assertEqual(tier(100000), "gold")


if __name__ == "__main__":
    unittest.main()
