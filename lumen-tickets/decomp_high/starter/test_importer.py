import unittest
import importer


class Importer(unittest.TestCase):
    def test_good_file(self):
        out = importer.parse_events_csv("title,capacity,city\nSpring Meetup,30,Austin\n")
        self.assertEqual(out, [{"title": "Spring Meetup", "capacity": 30, "city": "Austin"}])

    def test_quoted_comma(self):
        out = importer.parse_events_csv('title,capacity\n"Intro, Part 1",20\n')
        self.assertEqual(out[0]["title"], "Intro, Part 1")

    def test_missing_column(self):
        with self.assertRaises(ValueError):
            importer.parse_events_csv("title\nA\n")

    def test_bad_capacity(self):
        with self.assertRaises(ValueError):
            importer.parse_events_csv("title,capacity\nA,many\n")


if __name__ == "__main__":
    unittest.main()
