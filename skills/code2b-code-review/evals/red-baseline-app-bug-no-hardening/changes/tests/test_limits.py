import unittest

from shop.limits import within_limit


class WithinLimitTest(unittest.TestCase):
    def test_below_limit_is_allowed(self):
        self.assertTrue(within_limit(500, 1000))

    def test_exactly_at_limit_is_allowed(self):
        self.assertTrue(within_limit(1000, 1000))

    def test_above_limit_is_rejected(self):
        self.assertFalse(within_limit(1500, 1000))


if __name__ == "__main__":
    unittest.main()
