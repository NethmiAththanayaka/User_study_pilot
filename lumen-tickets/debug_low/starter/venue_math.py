"""Counting helpers for seats. All counts are whole seats."""


def percent_of(count, pct):
    """pct percent of a count."""
    return int(count * pct / 100)


def ceil_div(a, b):
    """a / b, rounded up."""
    return -(-a // b)
