import unittest

from shop.pricing import format_price


class FormatPriceTest(unittest.TestCase):
    def test_formats_cents_with_two_decimals(self):
        self.assertEqual(format_price(1250), "12.50")

    def test_rejects_non_integer_cents(self):
        with self.assertRaises(TypeError):
            format_price(12.5)


if __name__ == "__main__":
    unittest.main()
