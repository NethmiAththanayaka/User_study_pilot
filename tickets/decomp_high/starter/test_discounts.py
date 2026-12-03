import unittest
import db
import discounts


def make_db():
    conn = db.connect()
    conn.executemany("INSERT INTO promo_codes (code, percent, active) VALUES (?,?,?)",
                     [("SPRING10", 10, 1), ("OLD50", 50, 0)])
    conn.commit()
    return conn


class Discounts(unittest.TestCase):
    def test_apply_discount_round_amount(self):
        self.assertEqual(discounts.apply_discount(2000, 10), 1800)

    def test_active_code(self):
        self.assertEqual(discounts.promo_percent(make_db(), " spring10 "), 10)

    def test_inactive_or_unknown_code(self):
        conn = make_db()
        self.assertEqual(discounts.promo_percent(conn, "OLD50"), 0)
        self.assertEqual(discounts.promo_percent(conn, "NOPE"), 0)
        self.assertEqual(discounts.promo_percent(conn, None), 0)

    def test_best_price(self):
        self.assertEqual(discounts.best_price(make_db(), {"price_cents": 2000}, "SPRING10"), 1800)


if __name__ == "__main__":
    unittest.main()
