import unittest

from engine.pricing import format_price


class FormatPriceTest(unittest.TestCase):
    def test_formats_cents_with_two_decimals(self):
        self.assertEqual(format_price(905), "9.05")

    def test_rejects_a_float(self):
        with self.assertRaises(TypeError):
            format_price(9.05)


if __name__ == "__main__":
    unittest.main()
