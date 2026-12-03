import unittest
import db
import service
import store


def make_db():
    conn = store.connect()
    conn.executemany(
        "INSERT INTO registrations (id, event_id, email, status, paid_cents) VALUES (?,?,?,?,?)",
        [(1, 10, "a@example.com", "confirmed", 5000), (2, 10, "b@example.com", "waitlisted", 0)],
    )
    conn.executemany(
        "INSERT INTO events (id, org_id, title, label, capacity, price_cents) VALUES (?,?,?,?,?,?)",
        [(1, 1, "Spring Meetup", "draft", 2, 2500), (2, 1, "Summer Meetup", "featured", 100, 0)],
    )
    conn.commit()
    return conn


class SingleOperations(unittest.TestCase):
    def test_paid_registration_is_refunded(self):
        conn = make_db()
        service.cancel_registration(conn, 1, "event moved")
        self.assertEqual(store.get_registration(conn, 1)["status"], "cancelled")
        row = conn.execute("SELECT amount_cents FROM refunds WHERE registration_id = 1").fetchone()
        self.assertEqual(row["amount_cents"], 5000)

    def test_relabel_records_history(self):
        conn = make_db()
        service.relabel_event(conn, 1, "featured", "homepage")
        self.assertEqual(store.get_event(conn, 1)["label"], "featured")
        self.assertEqual(conn.execute("SELECT COUNT(*) FROM label_history").fetchone()[0], 1)


class Registering(unittest.TestCase):
    def test_confirmed_while_there_is_room(self):
        conn = make_db()
        rid = service.register(conn, 1, "Ada", "ada@example.com")
        reg = store.get_registration(conn, rid)
        self.assertEqual((reg["status"], reg["paid_cents"]), ("confirmed", 2500))

    def test_waitlisted_when_full(self):
        conn = make_db()
        service.register(conn, 1, "Ada", "ada@example.com")
        service.register(conn, 1, "Alan", "alan@example.com")
        rid = service.register(conn, 1, "Grace", "grace@example.com")
        self.assertEqual(store.get_registration(conn, rid)["status"], "waitlisted")

    def test_promote_when_room_opens(self):
        conn = make_db()
        conn.execute("UPDATE events SET capacity = 1 WHERE id = 10")
        conn.execute("INSERT INTO events (id, org_id, title, capacity) VALUES (10, 1, 'Ten', 1)")
        conn.commit()
        self.assertIsNone(service.promote_from_waitlist(conn, 10))
        service.cancel_registration(conn, 1, "left")
        self.assertEqual(service.promote_from_waitlist(conn, 10), 2)
        self.assertEqual(store.get_registration(conn, 2)["status"], "confirmed")


if __name__ == "__main__":
    unittest.main()
