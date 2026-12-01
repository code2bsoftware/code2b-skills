"""Checkout totals."""

from shop.discount import apply_discount


def checkout_total(subtotal_cents, percent):
    return apply_discount(subtotal_cents, percent)
