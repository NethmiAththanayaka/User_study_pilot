import unittest
import dates


class Dates(unittest.TestCase):
    def test_days_until(self):
        self.assertEqual(dates.days_until("2026-03-10", "2026-03-01"), 9)

    def test_passed(self):
        self.assertEqual(dates.days_until("2026-03-01", "2026-03-04"), -3)


if __name__ == "__main__":
    unittest.main()
