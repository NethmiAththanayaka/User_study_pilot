"""Promo codes and discounted prices."""
import db
import money


def apply_discount(cents, pct):
    """The price after taking pct percent off."""
    return cents - money.percent_of(cents, pct)


def promo_percent(conn, code):
    """Percent off for an active promo code, or 0 if the code is unknown or switched off."""
    if not code:
        return 0
    row = db.get_promo(conn, code.strip().upper())
    if row is None or not row["active"]:
        return 0
    return row["percent"]


def best_price(conn, event, code=None):
    """Ticket price after the promo code, if there is one."""
    return apply_discount(event["price_cents"], promo_percent(conn, code))
