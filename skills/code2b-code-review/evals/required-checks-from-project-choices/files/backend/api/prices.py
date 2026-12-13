"""HTTP edge: turns engine results into response bodies."""

from engine.pricing import format_price


def build_price_body(total_cents):
    return {"total": format_price(total_cents)}
