import unittest
import db
import export


def make_db():
    conn = db.connect()
    conn.execute("INSERT INTO events (id, org_id, title) VALUES (1, 1, 'Spring Meetup')")
    conn.executemany(
        "INSERT INTO registrations (event_id, name, email, status) VALUES (?,?,?,?)",
        [(1, "Ada Lovelace", "ada@example.com", "confirmed"), (1, "Alan Turing", "alan@example.com", "waitlisted")],
    )
    conn.commit()
    return conn


STAFF = {"id": 7, "role": "staff", "org_id": 1}
ATTENDEE = {"id": 8, "role": "attendee", "org_id": 1}


class ExportTests(unittest.TestCase):
    def test_staff_gets_csv(self):
        out = export.export_attendees_csv(make_db(), STAFF, 1)
        self.assertEqual(out.splitlines()[0], "name,email,status")
        self.assertIn("ada@example.com", out)
        self.assertEqual(len(out.splitlines()), 3)

    def test_non_staff_rejected(self):
        with self.assertRaises(PermissionError):
            export.export_attendees_csv(make_db(), ATTENDEE, 1)

    def test_unknown_event(self):
        with self.assertRaises(ValueError):
            export.export_attendees_csv(make_db(), STAFF, 99)


if __name__ == "__main__":
    unittest.main()
