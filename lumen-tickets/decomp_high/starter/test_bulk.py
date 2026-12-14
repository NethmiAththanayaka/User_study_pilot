import unittest
import service
import store


STAFF = {"id": 7, "role": "staff", "org_id": 1}


def make_db():
    conn = store.connect()
    conn.execute("INSERT INTO events (id, org_id, title) VALUES (10, 1, 'Spring Meetup')")
    conn.executemany(
        "INSERT INTO registrations (id, event_id, email, status, paid_cents) VALUES (?,?,?,?,?)",
        [(1, 10, "a@example.com", "confirmed", 5000), (2, 10, "b@example.com", "confirmed", 5000),
         (3, 10, "c@example.com", "waitlisted", 0), (4, 10, "d@example.com", "cancelled", 0)],
    )
    conn.commit()
    return conn


class BulkCancel(unittest.TestCase):
    def test_cancels_all_and_refunds(self):
        conn = make_db()
        n = service.bulk_cancel(conn, STAFF, [1, 2, 3], "event cancelled")
        self.assertEqual(n, 3)
        statuses = [store.get_registration(conn, i)["status"] for i in (1, 2, 3)]
        self.assertEqual(statuses, ["cancelled"] * 3)
        total = conn.execute("SELECT SUM(amount_cents) FROM refunds").fetchone()[0]
        self.assertEqual(total, 10000)

    def test_empty_list(self):
        conn = make_db()
        self.assertEqual(service.bulk_cancel(conn, STAFF, [], "nothing"), 0)


if __name__ == "__main__":
    unittest.main()