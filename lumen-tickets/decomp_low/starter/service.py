"""Admin operations: they combine the rules (validators) with the writes (store)."""
import db
import store
import validators


def register(conn, event_id, name, email):
    """Sign someone up. They are confirmed if there is room, otherwise waitlisted."""
    event = store.get_event(conn, event_id)
    if event is None:
        raise ValueError("unknown event")
    taken = db.count_registrations(conn, event_id, "confirmed")
    status = "confirmed" if taken < event["capacity"] else "waitlisted"
    paid = event["price_cents"] if status == "confirmed" else 0
    reg_id = store.add_registration(conn, event_id, name, email, status, paid)
    store.add_audit(conn, "register", "registration %s: %s" % (reg_id, status))
    return reg_id


def promote_from_waitlist(conn, event_id):
    """Confirm the first waitlisted person if there is room. Returns their id, or None."""
    event = store.get_event(conn, event_id)
    if event is None:
        raise ValueError("unknown event")
    if db.count_registrations(conn, event_id, "confirmed") >= event["capacity"]:
        return None
    nxt = db.first_waitlisted(conn, event_id)
    if nxt is None:
        return None
    store.set_status(conn, nxt["id"], "confirmed")
    store.add_audit(conn, "promote", "registration %s" % nxt["id"])
    return nxt["id"]


def cancel_registration(conn, reg_id, reason):
    """Cancel one registration. A paid registration is refunded in full."""
    reg = store.get_registration(conn, reg_id)
    validators.check_can_cancel(reg)
    store.set_status(conn, reg_id, "cancelled")
    if reg["paid_cents"] > 0:
        store.add_refund(conn, reg_id, reg["paid_cents"])
    store.add_audit(conn, "cancel", "registration %s: %s" % (reg_id, reason))


def relabel_event(conn, event_id, new_label, note):
    """Change one event's label and keep a history entry."""
    event = store.get_event(conn, event_id)
    validators.check_can_relabel(event, new_label)
    store.set_label(conn, event_id, new_label)
    store.add_history(conn, event_id, new_label)
    store.add_audit(conn, "relabel", "event %s: %s" % (event_id, note))


def bulk_relabel(conn, event_ids, new_label, note):
    """TODO: see TASK.md."""
    raise NotImplementedError
