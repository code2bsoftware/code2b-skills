"""Shipping fees in cents."""

FREE_SHIPPING_FROM_CENTS = 5000
FLAT_FEE_CENTS = 499


def shipping_cents(order_total_cents):
    if order_total_cents >= FREE_SHIPPING_FROM_CENTS:
        return 0
    return FLAT_FEE_CENTS
