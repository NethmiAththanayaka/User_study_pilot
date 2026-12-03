"""Date helpers. Dates are written YYYY-MM-DD."""
from datetime import date


def parse(text):
    return date.fromisoformat(text)


def days_until(starts_on, today):
    """Whole days from `today` to `starts_on` (negative if the date has passed)."""
    return (parse(starts_on) - parse(today)).days
