"""Prices, service fees, refunds and store credit. All amounts are whole cents."""
import money

STUDENT_DISCOUNT_PCT = 25


def ticket_price(event, student=False):
    """Price of one ticket for an event."""
    price = event["price_cents"]
    if student:
        return price - money.percent_of(price, STUDENT_DISCOUNT_PCT)
    return price


def service_fee(price_cents):
    """Our fee on one ticket: 3% plus 30 cents. Free tickets have no fee."""
    if price_cents <= 0:
        return 0
    return money.percent_of(price_cents, 3) + 30


def refund_amount(paid_cents, days_before_event):
    """What an attendee gets back when they cancel."""
    if days_before_event >= 7:
        return money.percent_of(paid_cents, 85)
    if days_before_event >= 2:
        return money.percent_of(paid_cents, 50)
    return 0


def credit_bonus(paid_cents):
    """Extra store credit (15%) we add when an attendee takes credit instead of a refund."""
    return money.percent_of(paid_cents, 15)
