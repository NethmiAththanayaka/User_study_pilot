import unittest
import auth
import db

STAFF = {"id": 7, "role": "staff", "org_id": 1}


def make_db():
    conn = db.connect()
    conn.execute("INSERT INTO events (id, org_id, title) VALUES (1, 1, 'Mine')")
    conn.execute("INSERT INTO events (id, org_id, title) VALUES (2, 2, 'Theirs')")
    conn.commit()
    return conn


class Auth(unittest.TestCase):
    def test_roles(self):
        self.assertTrue(auth.is_staff(STAFF))
        self.assertFalse(auth.is_staff({"role": "attendee"}))

    def test_require_org(self):
        auth.require_org(STAFF, 1)
        with self.assertRaises(PermissionError):
            auth.require_org(STAFF, 2)

    def test_event_access(self):
        conn = make_db()
        self.assertEqual(auth.require_event_access(conn, STAFF, 1)["title"], "Mine")
        with self.assertRaises(PermissionError):
            auth.require_event_access(conn, STAFF, 2)
        with self.assertRaises(PermissionError):
            auth.require_event_access(conn, {"role": "attendee", "org_id": 1}, 1)
        with self.assertRaises(ValueError):
            auth.require_event_access(conn, STAFF, 99)


if __name__ == "__main__":
    unittest.main()
