import unittest

from engine.pricing import apply_discount, format_price


class FormatPriceTest(unittest.TestCase):
    def test_formats_cents_with_two_decimals(self):
        self.assertEqual(format_price(905), "9.05")

    def test_rejects_a_float(self):
        with self.assertRaises(TypeError):
            format_price(9.05)


class ApplyDiscountTest(unittest.TestCase):
    def test_takes_the_percent_off_rounding_the_discount_down(self):
        self.assertEqual(apply_discount(999, 10), 900)

    def test_zero_and_full_percent(self):
        self.assertEqual(apply_discount(999, 0), 999)
        self.assertEqual(apply_discount(999, 100), 0)

    def test_rejects_a_percent_outside_0_to_100(self):
        with self.assertRaises(ValueError):
            apply_discount(999, 101)
        with self.assertRaises(ValueError):
            apply_discount(999, -1)


if __name__ == "__main__":
    unittest.main()
