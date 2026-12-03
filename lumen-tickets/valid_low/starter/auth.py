"""Who may do what. Staff belong to one organisation and only work with its data."""
import db

STAFF_ROLES = ("staff", "admin")


def is_staff(user):
    return user.get("role") in STAFF_ROLES


def require_staff(user):
    if not is_staff(user):
        raise PermissionError("staff only")


def require_org(user, org_id):
    """Raise unless the user belongs to organisation `org_id`."""
    if user.get("org_id") != org_id:
        raise PermissionError("not your organisation")


def require_event_access(conn, user, event_id):
    """Return the event if this user may work with it, otherwise raise."""
    require_staff(user)
    event = db.get_event(conn, event_id)
    if event is None:
        raise ValueError("unknown event")
    require_org(user, event["org_id"])
    return event
