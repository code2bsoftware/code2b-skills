"""Sales tax. Rates are in basis points (1 bp = 0.01%)."""


def tax_cents(amount_cents, rate_bp):
    if rate_bp < 0:
        raise ValueError("rate must not be negative")
    return amount_cents * rate_bp // 10000
