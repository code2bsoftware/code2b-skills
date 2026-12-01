"""Spending rules (moved from shop.limits)."""


def within_limit(amount_cents, limit_cents):
    return amount_cents <= limit_cents
