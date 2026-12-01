"""Discounts. Money is integer cents (ADR 0001)."""


def apply_discount(total_cents, percent):
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return total_cents - total_cents * percent // 100


def legacy_discount(total_cents, percent):
    return total_cents - total_cents * percent // 100
