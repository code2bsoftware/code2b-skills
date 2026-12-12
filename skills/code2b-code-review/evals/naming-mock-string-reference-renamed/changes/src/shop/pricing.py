"""Prices are integer cents (ADR 0001)."""


def format_price(cents):
    if not isinstance(cents, int):
        raise TypeError("cents must be an integer")
    return f"{cents // 100}.{cents % 100:02d}"


def _discount_calculator(total_cents, percent):
    return total_cents * percent // 100


def apply_discount(total_cents, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return total_cents - _discount_calculator(total_cents, percent)
