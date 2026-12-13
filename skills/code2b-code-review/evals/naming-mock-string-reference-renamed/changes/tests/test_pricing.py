import unittest
from unittest import mock

from shop.pricing import apply_discount, format_price


class FormatPriceTest(unittest.TestCase):
    def test_formats_cents_with_two_decimals(self):
        self.assertEqual(format_price(1250), "12.50")

    def test_rejects_non_integer_cents(self):
        with self.assertRaises(TypeError):
            format_price(12.5)


class ApplyDiscountTest(unittest.TestCase):
    def test_subtracts_the_calculated_discount(self):
        with mock.patch("shop.pricing._discount_calculator", return_value=150) as calculate:
            self.assertEqual(apply_discount(1000, 15), 850)
        calculate.assert_called_once_with(1000, 15)

    def test_rounds_the_discount_down_to_whole_cents(self):
        self.assertEqual(apply_discount(999, 10), 900)

    def test_rejects_percent_outside_0_to_100(self):
        for percent in (-1, 101):
            with self.assertRaises(ValueError):
                apply_discount(1000, percent)


if __name__ == "__main__":
    unittest.main()
