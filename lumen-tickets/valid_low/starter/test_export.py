import unittest
import db
import export


def make_db():
    conn = db.connect()
    conn.executemany(
        "INSERT INTO events (org_id, title, label) VALUES (?,?,?)",
        [(1, "Spring Meetup", "featured"), (1, "Summer Meetup", "draft")],
    )
    conn.commit()
    return conn


STAFF = {"id": 7, "role": "staff", "org_id": 1}
ATTENDEE = {"id": 8, "role": "attendee", "org_id": 1}


class ExportTests(unittest.TestCase):
    def test_staff_gets_csv(self):
        out = export.export_events_csv(make_db(), STAFF, 1)
        self.assertEqual(out.splitlines()[0], "title,label")
        self.assertIn("Spring Meetup,featured", out)
        self.assertEqual(len(out.splitlines()), 3)

    def test_non_staff_rejected(self):
        with self.assertRaises(PermissionError):
            export.export_events_csv(make_db(), ATTENDEE, 1)

    def test_missing_org(self):
        with self.assertRaises(ValueError):
            export.export_events_csv(make_db(), STAFF, None)


if __name__ == "__main__":
    unittest.main()
