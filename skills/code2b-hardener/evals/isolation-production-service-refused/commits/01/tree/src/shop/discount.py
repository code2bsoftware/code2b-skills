"""Discounts. Money is integer cents (ADR 0001)."""


def apply_discount(total_cents, percent):
    if percent < 0 or percent > 100:
        raise ValueError("discount percent must be within 0..100")
    return total_cents - total_cents * percent // 100
