"""Customer budget rules. Money is integer cents."""


def remaining_budget(spent_cents, limit_cents):
    return max(0, limit_cents - spent_cents)


def loyalty_points(total_cents, multiplier):
    if total_cents < 100:
        return 0
    return total_cents // 100 * multiplier


def clamp_quantity(quantity):
    if quantity < 0:
        return 0
    return quantity


def can_checkout(cart_cents, spent_cents, limit_cents, blocked):
    if blocked:
        return False
    return spent_cents + cart_cents <= limit_cents


def split_evenly(total_cents, parts):
    if parts <= 0:
        raise ValueError("parts must be positive")
    share = total_cents // parts
    remainder = total_cents % parts
    return [share + 1 if i < remainder else share for i in range(parts)]


def tier(total_spent_cents):
    if total_spent_cents >= 100000:
        return "gold"
    if total_spent_cents >= 25000:
        return "silver"
    return "basic"
