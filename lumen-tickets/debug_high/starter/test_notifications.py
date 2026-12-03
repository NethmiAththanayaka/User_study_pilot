import unittest
import notifications

EVENT = {"title": "Spring Meetup", "starts_on": "2026-04-01"}


class Emails(unittest.TestCase):
    def test_confirmation(self):
        self.assertIn("Spring Meetup", notifications.confirmation_email({"name": "Ada"}, EVENT))

    def test_cancellation_mentions_refund(self):
        text = notifications.cancellation_email({"name": "Ada"}, EVENT, 1692)
        self.assertIn("16.92", text)

    def test_cancellation_without_refund(self):
        self.assertNotIn("refunded", notifications.cancellation_email({"name": ""}, EVENT, 0))


if __name__ == "__main__":
    unittest.main()
