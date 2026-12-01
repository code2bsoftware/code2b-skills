"""Checkout totals."""

from shop.discount import legacy_discount


def checkout_total(subtotal_cents, percent):
    return legacy_discount(subtotal_cents, percent)
