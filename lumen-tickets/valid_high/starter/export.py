"""Attendee list export (written by the AI assistant, awaiting review)."""
import db


def export_attendees_csv(conn, user, event_id):
    """Return the attendee list for an event as CSV text.

    `user` is a dict like {"id": 7, "role": "staff", "org_id": 1}.
    Only staff may export. Each org's staff manage their own org's events.
    """
    if user.get("role") != "staff":
        raise PermissionError("only staff can export attendees")

    event = db.get_event(conn, event_id)
    if event is None:
        raise ValueError("unknown event")

    lines = ["name,email,status"]
    for r in db.list_registrations(conn, event_id):
        lines.append("%s,%s,%s" % (r["name"], r["email"], r["status"]))
    return "\n".join(lines) + "\n"
