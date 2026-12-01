"""Customer pricing rules. Money is integer cents; percentages are integers 0..100."""

FREE_SHIPPING_FROM = 5000
SHIPPING_FEE = 499
WEEKEND_SURCHARGE_PERCENT = 3
MAX_COUPONS = 2
MAX_INSTALLMENTS = 12


def shipping_fee(total_cents):
    if total_cents >= FREE_SHIPPING_FROM:
        return 0
    return SHIPPING_FEE


def split_tax(tax_cents, lines):
    if lines <= 0:
        raise ValueError("lines must be positive")
    base = tax_cents // lines
    extra = tax_cents % lines
    return [base + 1 if i < extra else base for i in range(lines)]


def weekend_surcharge(total_cents, weekday):
    if weekday >= 5:
        return total_cents * WEEKEND_SURCHARGE_PERCENT // 100
    return 0


def coupon_value(coupons, total_cents):
    usable = coupons[:MAX_COUPONS]
    value = 0
    for c in usable:
        if c["kind"] == "fixed" and c["cents"] >= 1:
            value = value + c["cents"]
        elif c["kind"] == "percent":
            value = value + total_cents * c["percent"] // 100
    return min(value, total_cents)


def refund_amount(paid_cents, used_days, period_days):
    if used_days < 0 or period_days <= 0:
        raise ValueError("invalid period")
    remaining = max(period_days - used_days, 0)
    return paid_cents * remaining // period_days


def loyalty_discount(total_cents, years):
    if years >= 5 and total_cents > 10000:
        return total_cents * 5 // 100
    if years >= 2:
        return total_cents * 2 // 100
    return 0


def price_floor(amount_cents):
    if amount_cents < 0:
        return 0
    return amount_cents


def order_total(subtotal_cents, coupons, weekday, years):
    discounted = subtotal_cents - coupon_value(coupons, subtotal_cents)
    discounted = discounted - loyalty_discount(discounted, years)
    surcharge = weekend_surcharge(discounted, weekday)
    return price_floor(discounted + surcharge) + shipping_fee(discounted)


def installment_count(total_cents):
    if total_cents >= 100000:
        return MAX_INSTALLMENTS
    if total_cents >= 50000:
        return 6
    if total_cents >= 20000:
        return 3
    return 1


def tax_rate_bp(region):
    if region == "EU":
        return 2000
    return 0
