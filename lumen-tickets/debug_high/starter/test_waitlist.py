import unittest
import db
import waitlist


class Waitlist(unittest.TestCase):
    def test_limit_round_number(self):
        self.assertEqual(waitlist.waitlist_limit(200), 30)

    def test_can_join_only_when_full(self):
        conn = db.connect()
        conn.execute("INSERT INTO events (id, title, capacity) VALUES (1, 'E', 20)")
        conn.executemany("INSERT INTO registrations (event_id, email, status) VALUES (1, ?, 'confirmed')",
                         [("p%d@x.com" % i,) for i in range(19)])
        conn.commit()
        self.assertFalse(waitlist.can_join(conn, db.get_event(conn, 1)))
        conn.execute("INSERT INTO registrations (event_id, email, status) VALUES (1, 'last@x.com', 'confirmed')")
        conn.commit()
        self.assertTrue(waitlist.can_join(conn, db.get_event(conn, 1)))


if __name__ == "__main__":
    unittest.main()
