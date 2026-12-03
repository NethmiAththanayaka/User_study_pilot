"""Seat planning for the internal events dashboard. All counts are whole seats."""
import db
import venue_math


def reserved_seats(capacity, event_type):
    """Seats held back for speakers and staff."""
    if event_type == "workshop":
        return venue_math.percent_of(capacity, 15)
    return venue_math.percent_of(capacity, 5)


def overflow_seats(capacity):
    """Extra standing places the venue allows (10% of capacity)."""
    return venue_math.percent_of(capacity, 10)


def accessible_seats(capacity):
    """Seats set aside for wheelchair users: 5% of capacity, but never fewer than 2."""
    return max(2, venue_math.percent_of(capacity, 5))


def seats_left(conn, event):
    """Seats still open for sign-up."""
    return max(0, event["capacity"] - db.count_registrations(conn, event["id"], "confirmed"))
