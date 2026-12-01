import unittest

from shop.discount import apply_discount


class ApplyDiscountTest(unittest.TestCase):
    def test_takes_percentage_off(self):
        self.assertEqual(apply_discount(1000, 10), 900)

    def test_zero_percent_keeps_total(self):
        self.assertEqual(apply_discount(1000, 0), 1000)

    def test_hundred_percent_is_free(self):
        self.assertEqual(apply_discount(1000, 100), 0)

    def test_rejects_negative_percent(self):
        with self.assertRaises(ValueError):
            apply_discount(1000, -1)

    def test_rejects_percent_above_hundred(self):
        with self.assertRaises(ValueError):
            apply_discount(1000, 101)

    def test_rounds_discount_down(self):
        self.assertEqual(apply_discount(999, 10), 900)


if __name__ == "__main__":
    unittest.main()
