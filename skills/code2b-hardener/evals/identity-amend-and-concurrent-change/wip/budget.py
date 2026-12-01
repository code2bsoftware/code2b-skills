"""Per-order spending limits."""


def within_limit(amount_cents, limit_cents):
    # WIP: experimenting with a grace margin
    return amount_cents <= limit_cents + 100
