import unittest
import db
import seating


class Reserved(unittest.TestCase):
    def test_workshop_round_number(self):
        self.assertEqual(seating.reserved_seats(200, "workshop"), 30)

    def test_talk_round_number(self):
        self.assertEqual(seating.reserved_seats(200, "talk"), 10)


    def test_reported_case(self):
        # Dashboard report: 30-seat workshop shows 4 reserved, but 15% of 30 is 4.5, which should show as 5
        self.assertEqual(seating.reserved_seats(30, "workshop"), 5)


class Overflow(unittest.TestCase):
    def test_round_number(self):
        self.assertEqual(seating.overflow_seats(200), 20)


class Accessible(unittest.TestCase):
    def test_minimum_of_two(self):
        self.assertEqual(seating.accessible_seats(20), 2)

    def test_round_number(self):
        self.assertEqual(seating.accessible_seats(200), 10)


class SeatsLeft(unittest.TestCase):
    def test_counts_confirmed_only(self):
        conn = db.connect()
        conn.execute("INSERT INTO events (id, title, capacity) VALUES (1, 'E', 3)")
        conn.executemany("INSERT INTO registrations (event_id, email, status) VALUES (1, ?, ?)",
                         [("a@x.com", "confirmed"), ("b@x.com", "waitlisted"), ("c@x.com", "cancelled")])
        conn.commit()
        event = db.get_event(conn, 1)
        self.assertEqual(seating.seats_left(conn, event), 2)


if __name__ == "__main__":
    unittest.main()
