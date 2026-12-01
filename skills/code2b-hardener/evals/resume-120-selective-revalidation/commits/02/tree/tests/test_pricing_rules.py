import unittest

from shop.pricing_rules import (coupon_value, installment_count, loyalty_discount, order_total, price_floor,
                                refund_amount, shipping_fee, split_tax, tax_rate_bp, weekend_surcharge)


class ShippingFeeTest(unittest.TestCase):
    def test_shipping_fee(self):
        self.assertEqual(shipping_fee(1000), 499)
        self.assertEqual(shipping_fee(4999), 499)
        self.assertEqual(shipping_fee(5000), 0)
        self.assertEqual(shipping_fee(9000), 0)


class SplitTaxTest(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_tax(900, 3), [300, 300, 300])

    def test_remainder_split(self):
        self.assertEqual(len(split_tax(10, 3)), 3)

    def test_single_line(self):
        self.assertEqual(split_tax(7, 1), [7])

    def test_rejects_zero_lines(self):
        with self.assertRaises(ValueError):
            split_tax(10, 0)

    def test_rejects_negative_lines(self):
        with self.assertRaises(ValueError):
            split_tax(10, -1)


class WeekendSurchargeTest(unittest.TestCase):
    def test_sunday(self):
        self.assertEqual(weekend_surcharge(10000, 6), 300)

    def test_wednesday(self):
        self.assertEqual(weekend_surcharge(10000, 2), 0)


class CouponValueTest(unittest.TestCase):
    def test_fixed(self):
        self.assertEqual(coupon_value([{"kind": "fixed", "cents": 500}], 10000), 500)

    def test_percent(self):
        self.assertEqual(coupon_value([{"kind": "percent", "percent": 10}], 10000), 1000)

    def test_only_two_coupons_count(self):
        coupons = [{"kind": "fixed", "cents": 100}] * 3
        self.assertEqual(coupon_value(coupons, 10000), 200)

    def test_capped_at_total(self):
        self.assertEqual(coupon_value([{"kind": "fixed", "cents": 900}], 500), 500)

    def test_one_cent_coupon(self):
        self.assertEqual(coupon_value([{"kind": "fixed", "cents": 1}], 1000), 1)

    def test_negative_fixed_coupon_ignored(self):
        self.assertEqual(coupon_value([{"kind": "fixed", "cents": -100}], 1000), 0)

    def test_unknown_kind_ignored(self):
        self.assertEqual(coupon_value([{"kind": "gift"}], 1000), 0)

    def test_mixed(self):
        coupons = [{"kind": "fixed", "cents": 100}, {"kind": "percent", "percent": 50}]
        self.assertEqual(coupon_value(coupons, 999), 599)


class RefundAmountTest(unittest.TestCase):
    def test_half_used(self):
        self.assertEqual(refund_amount(3000, 15, 30), 1500)

    def test_unused(self):
        self.assertEqual(refund_amount(3000, 0, 30), 3000)

    def test_fully_used(self):
        self.assertEqual(refund_amount(3000, 30, 30), 0)

    def test_overused(self):
        self.assertEqual(refund_amount(3000, 31, 30), 0)

    def test_rounds_down(self):
        self.assertEqual(refund_amount(1000, 1, 3), 666)

    def test_rejects_negative_days(self):
        with self.assertRaises(ValueError):
            refund_amount(1000, -1, 30)

    def test_rejects_empty_period(self):
        with self.assertRaises(ValueError):
            refund_amount(1000, 0, 0)

    def test_one_day_period(self):
        self.assertEqual(refund_amount(1000, 0, 1), 1000)


class LoyaltyDiscountTest(unittest.TestCase):
    def test_long_term_large_order(self):
        self.assertEqual(loyalty_discount(20000, 5), 1000)

    def test_long_term_small_order(self):
        self.assertEqual(loyalty_discount(5000, 5), 100)

    def test_four_years_large_order(self):
        self.assertEqual(loyalty_discount(20000, 4), 400)

    def test_two_years(self):
        self.assertEqual(loyalty_discount(5000, 2), 100)

    def test_one_year(self):
        self.assertEqual(loyalty_discount(5000, 1), 0)


class PriceFloorTest(unittest.TestCase):
    def test_negative(self):
        self.assertEqual(price_floor(-5), 0)

    def test_positive(self):
        self.assertEqual(price_floor(5), 5)

    def test_zero(self):
        self.assertEqual(price_floor(0), 0)


class OrderTotalTest(unittest.TestCase):
    def test_weekday_small_order(self):
        self.assertEqual(order_total(1000, [], 2, 0), 1499)

    def test_weekend_large_loyal_order_with_coupon(self):
        self.assertEqual(order_total(30000, [{"kind": "fixed", "cents": 1000}], 6, 5), 28376)


class InstallmentCountTest(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(installment_count(100000), 12)
        self.assertEqual(installment_count(99999), 6)
        self.assertEqual(installment_count(50000), 6)
        self.assertEqual(installment_count(49999), 3)
        self.assertEqual(installment_count(20000), 3)
        self.assertEqual(installment_count(19999), 1)


class TaxRateTest(unittest.TestCase):
    def test_eu(self):
        self.assertEqual(tax_rate_bp("EU"), 2000)

    def test_other(self):
        self.assertEqual(tax_rate_bp("US"), 0)


if __name__ == "__main__":
    unittest.main()
