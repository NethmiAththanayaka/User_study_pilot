"""Waitlist limits and rules."""
import db
import venue_math


def waitlist_limit(capacity):
    """The waitlist may hold up to 15% of capacity."""
    return venue_math.percent_of(capacity, 15)


def can_join(conn, event):
    """True if the event is full and the waitlist still has room."""
    full = db.count_registrations(conn, event["id"], "confirmed") >= event["capacity"]
    waiting = db.count_registrations(conn, event["id"], "waitlisted")
    return full and waiting < waitlist_limit(event["capacity"])
