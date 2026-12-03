import unittest
import catalog

E1 = {"title": "Spring Meetup", "capacity": 30, "city": "Austin", "starts_on": "2026-04-01"}
E2 = {"title": "Autumn Meetup", "capacity": 50, "city": "Boston", "starts_on": "2026-03-01"}


class Catalog(unittest.TestCase):
    def test_welcome_message(self):
        self.assertEqual(catalog.welcome_message(), "Hello, Lumen Events!")

    def test_line_shows_seats(self):
        self.assertEqual(catalog.event_line(E1), "Spring Meetup (30 seats)")

    def test_card(self):
        self.assertEqual(catalog.event_card(E1), "Spring Meetup\nWhere: Austin\nWhen: 2026-04-01")

    def test_sort_and_filter(self):
        self.assertEqual([e["title"] for e in catalog.sort_events([E1, E2])], ["Autumn Meetup", "Spring Meetup"])
        self.assertEqual(catalog.in_city([E1, E2], "austin"), [E1])


if __name__ == "__main__":
    unittest.main()
