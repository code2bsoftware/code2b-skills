"""Installment plans. Money is integer cents."""


def installment_plan(total_cents, months):
    if months <= 0:
        raise ValueError("months must be positive")
    plan = []
    remaining = total_cents
    month = 0
    while month < months:
        share = remaining // (months - month)
        plan.append(share)
        remaining = remaining - share
        month = month + 1
    return plan


def first_due_day(order_day):
    if order_day > 28:
        return 1
    return order_day
