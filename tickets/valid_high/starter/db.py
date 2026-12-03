"""SQLite layer for Lumen Events: tables and read functions."""
import sqlite3

SCHEMA = """
CREATE TABLE orgs (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    org_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    role TEXT NOT NULL
);
CREATE TABLE events (
    id INTEGER PRIMARY KEY,
    org_id INTEGER NOT NULL DEFAULT 1,
    title TEXT NOT NULL,
    label TEXT NOT NULL DEFAULT 'draft',
    capacity INTEGER NOT NULL DEFAULT 100,
    price_cents INTEGER NOT NULL DEFAULT 0,
    city TEXT NOT NULL DEFAULT '',
    starts_on TEXT NOT NULL DEFAULT '2026-01-01',
    revision INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE registrations (
    id INTEGER PRIMARY KEY,
    event_id INTEGER NOT NULL,
    name TEXT NOT NULL DEFAULT '',
    email TEXT NOT NULL,
    status TEXT NOT NULL,
    paid_cents INTEGER NOT NULL DEFAULT 0,
    revision INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE refunds (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    registration_id INTEGER NOT NULL UNIQUE,
    amount_cents INTEGER NOT NULL
);
CREATE TABLE label_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    new_label TEXT NOT NULL,
    UNIQUE (event_id, new_label)
);
CREATE TABLE promo_codes (
    code TEXT PRIMARY KEY,
    percent INTEGER NOT NULL,
    active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action TEXT NOT NULL,
    detail TEXT NOT NULL
);
"""


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


def get_event(conn, event_id):
    return conn.execute("SELECT * FROM events WHERE id = ?", (event_id,)).fetchone()


def list_events(conn, org_id):
    return conn.execute(
        "SELECT id, title, label, capacity, price_cents, city, starts_on FROM events WHERE org_id = ? ORDER BY id",
        (org_id,),
    ).fetchall()


def get_registration(conn, reg_id):
    return conn.execute("SELECT * FROM registrations WHERE id = ?", (reg_id,)).fetchone()


def list_registrations(conn, event_id):
    return conn.execute(
        "SELECT name, email, status FROM registrations WHERE event_id = ? ORDER BY id", (event_id,)
    ).fetchall()


def count_registrations(conn, event_id, status):
    return conn.execute(
        "SELECT COUNT(*) FROM registrations WHERE event_id = ? AND status = ?", (event_id, status)
    ).fetchone()[0]


def first_waitlisted(conn, event_id):
    return conn.execute(
        "SELECT * FROM registrations WHERE event_id = ? AND status = 'waitlisted' ORDER BY id LIMIT 1",
        (event_id,),
    ).fetchone()


def get_promo(conn, code):
    return conn.execute("SELECT * FROM promo_codes WHERE code = ?", (code,)).fetchone()
