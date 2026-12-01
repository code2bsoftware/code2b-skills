import unittest

from shop.bulk import bulk_price


class BulkPriceTest(unittest.TestCase):
    def test_ten_items_get_five_percent(self):
        self.assertEqual(bulk_price(10000, 10), 9500)

    def test_nine_items_pay_full_price(self):
        self.assertEqual(bulk_price(10000, 9), 10000)


if __name__ == "__main__":
    unittest.main()
