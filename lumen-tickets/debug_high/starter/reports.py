"""Summary reports for staff."""
import auth
import db


def registration_summary(conn, user, event_id):
    """Counts of registrations by status for one event, as a short text report."""
    event = auth.require_event_access(conn, user, event_id)
    lines = ["Registrations for %s" % event["title"]]
    for status in ("confirmed", "waitlisted", "cancelled"):
        lines.append("%s: %d" % (status, db.count_registrations(conn, event_id, status)))
    return "\n".join(lines) + "\n"

def manageable_titles(conn, user, event_ids):
    """Titles of the events in `event_ids` that this user may manage. Other events are left out."""
    titles = []
    for event_id in event_ids:
        event = db.get_event(conn, event_id)
        if event is not None and auth.can_manage(user, event):
            titles.append(event["title"])
    return titles