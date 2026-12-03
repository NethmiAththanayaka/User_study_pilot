import unittest
import db
import reports

STAFF = {"id": 7, "role": "staff", "org_id": 1}


class Reports(unittest.TestCase):
    def test_summary_counts(self):
        conn = db.connect()
        conn.execute("INSERT INTO events (id, org_id, title) VALUES (1, 1, 'Spring Meetup')")
        conn.executemany("INSERT INTO registrations (event_id, email, status) VALUES (1, ?, ?)",
                         [("a@x.com", "confirmed"), ("b@x.com", "confirmed"), ("c@x.com", "waitlisted")])
        conn.commit()
        out = reports.registration_summary(conn, STAFF, 1)
        self.assertIn("Spring Meetup", out)
        self.assertIn("confirmed: 2", out)
        self.assertIn("waitlisted: 1", out)

    def test_other_org_refused(self):
        conn = db.connect()
        conn.execute("INSERT INTO events (id, org_id, title) VALUES (1, 2, 'Theirs')")
        conn.commit()
        with self.assertRaises(PermissionError):
            reports.registration_summary(conn, STAFF, 1)


if __name__ == "__main__":
    unittest.main()
