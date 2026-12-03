import unittest
import pricing


class Refunds(unittest.TestCase):
    def test_full_notice(self):
        self.assertEqual(pricing.refund_amount(2000, 10), 1700)

    def test_short_notice(self):
        self.assertEqual(pricing.refund_amount(2000, 3), 1000)

    def test_no_refund_last_day(self):
        self.assertEqual(pricing.refund_amount(2000, 1), 0)


class Reported(unittest.TestCase):
    def test_reported_case(self):
        # Support ticket: 1990 paid, cancelled 10 days out, refunded 1691 but should be 1692
        self.assertEqual(pricing.refund_amount(1990, 10), 1692)


class Credit(unittest.TestCase):
    def test_bonus_round_amount(self):
        self.assertEqual(pricing.credit_bonus(2000), 300)


class Prices(unittest.TestCase):
    EVENT = {"price_cents": 4000}

    def test_standard_price(self):
        self.assertEqual(pricing.ticket_price(self.EVENT), 4000)

    def test_student_price(self):
        self.assertEqual(pricing.ticket_price(self.EVENT, student=True), 3000)

    def test_service_fee(self):
        self.assertEqual(pricing.service_fee(2000), 90)

    def test_free_ticket_has_no_fee(self):
        self.assertEqual(pricing.service_fee(0), 0)


if __name__ == "__main__":
    unittest.main()
