"""Bulk discounts."""

from shop.discount import apply_discount

BULK_QUANTITY = 10
BULK_PERCENT = 5


def bulk_price(total_cents, quantity):
    if quantity >= BULK_QUANTITY:
        return apply_discount(total_cents, BULK_PERCENT)
    return total_cents
