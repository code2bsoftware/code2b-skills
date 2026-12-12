"""Prices are integer cents (ADR 0001)."""


def format_price(cents):
    if not isinstance(cents, int):
        raise TypeError("cents must be an integer")
    return f"{cents // 100}.{cents % 100:02d}"
