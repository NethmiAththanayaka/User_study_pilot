import unittest
import venue_math


class VenueMath(unittest.TestCase):
    def test_percent_round_number(self):
        self.assertEqual(venue_math.percent_of(200, 15), 30)

    def test_ceil_div(self):
        self.assertEqual(venue_math.ceil_div(7, 2), 4)
        self.assertEqual(venue_math.ceil_div(8, 2), 4)


if __name__ == "__main__":
    unittest.main()
