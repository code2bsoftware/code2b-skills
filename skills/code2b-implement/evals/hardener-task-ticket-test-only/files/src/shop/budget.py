"""Customer budget rules. Money is integer cents."""


def remaining_budget(spent_cents, limit_cents):
    return max(0, limit_cents - spent_cents)


def can_checkout(cart_cents, spent_cents, limit_cents, blocked):
    if blocked:
        return False
    return spent_cents + cart_cents <= limit_cents
