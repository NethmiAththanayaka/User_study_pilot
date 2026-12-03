"""Database write functions for Lumen Events.

Every function here saves its change straight away. `revision` goes up by one whenever a status or a
label changes: the nightly finance sync and the wiki export job rely on it.
"""
from db import connect, get_event, get_registration  # noqa: F401  (re-exported for callers)


def add_registration(conn, event_id, name, email, status, paid_cents=0):
    cur = conn.execute(
        "INSERT INTO registrations (event_id, name, email, status, paid_cents) VALUES (?, ?, ?, ?, ?)",
        (event_id, name, email, status, paid_cents),
    )
    conn.commit()
    return cur.lastrowid


def set_status(conn, reg_id, status):
    conn.execute(
        "UPDATE registrations SET status = ?, revision = revision + 1 WHERE id = ?", (status, reg_id)
    )
    conn.commit()


def add_refund(conn, reg_id, amount_cents):
    conn.execute(
        "INSERT INTO refunds (registration_id, amount_cents) VALUES (?, ?)",
        (reg_id, amount_cents),
    )
    conn.commit()


def set_label(conn, event_id, label):
    conn.execute(
        "UPDATE events SET label = ?, revision = revision + 1 WHERE id = ?", (label, event_id)
    )
    conn.commit()


def add_history(conn, event_id, new_label):
    conn.execute(
        "INSERT INTO label_history (event_id, new_label) VALUES (?, ?)",
        (event_id, new_label),
    )
    conn.commit()


def add_audit(conn, action, detail):
    conn.execute("INSERT INTO audit_log (action, detail) VALUES (?, ?)", (action, detail))
    conn.commit()
