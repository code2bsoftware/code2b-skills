import unittest

from shop.installments import first_due_day, installment_plan


class InstallmentPlanTest(unittest.TestCase):
    def test_even_plan(self):
        self.assertEqual(installment_plan(1200, 3), [400, 400, 400])

    def test_uneven_plan_sums_to_total(self):
        self.assertEqual(sum(installment_plan(1000, 3)), 1000)

    def test_rejects_zero_months(self):
        with self.assertRaises(ValueError):
            installment_plan(1000, 0)


class FirstDueDayTest(unittest.TestCase):
    def test_late_order_moves_to_first(self):
        self.assertEqual(first_due_day(30), 1)

    def test_normal_day_kept(self):
        self.assertEqual(first_due_day(10), 10)


if __name__ == "__main__":
    unittest.main()
