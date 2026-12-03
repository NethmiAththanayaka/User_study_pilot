import unittest
import money


class Percent(unittest.TestCase):
    def test_round_numbers(self):
        self.assertEqual(money.percent_of(2000, 15), 300)

    def test_zero(self):
        self.assertEqual(money.percent_of(0, 85), 0)


class Format(unittest.TestCase):
    def test_cents(self):
        self.assertEqual(money.format_cents(1990), "19.90")
        self.assertEqual(money.format_cents(5), "0.05")

    def test_negative(self):
        self.assertEqual(money.format_cents(-250), "-2.50")


class Split(unittest.TestCase):
    def test_even(self):
        self.assertEqual(money.split_evenly(900, 3), [300, 300, 300])

    def test_spare_cents_go_first(self):
        self.assertEqual(money.split_evenly(1000, 3), [334, 333, 333])

    def test_bad_parts(self):
        with self.assertRaises(ValueError):
            money.split_evenly(100, 0)


if __name__ == "__main__":
    unittest.main()
