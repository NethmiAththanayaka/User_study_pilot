"""Money helpers. All amounts are whole cents."""


def percent_of(cents, pct):
    """pct percent of an amount in cents, rounded to the nearest cent (halves round up)."""
    return (cents * pct + 50) // 100


def format_cents(cents):
    """1990 -> '19.90'. Negative amounts keep their sign."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return "%s%d.%02d" % (sign, cents // 100, cents % 100)


def split_evenly(cents, parts):
    """Split an amount into `parts` shares that add up exactly; earlier shares get the spare cents."""
    if parts <= 0:
        raise ValueError("parts must be positive")
    base, extra = divmod(cents, parts)
    return [base + (1 if i < extra else 0) for i in range(parts)]
