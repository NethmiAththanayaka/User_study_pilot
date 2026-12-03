import unittest
import invoices


class Invoices(unittest.TestCase):
    def test_line_total(self):
        self.assertEqual(invoices.line_total(1500, 3), 4500)

    def test_tax_round_amount(self):
        self.assertEqual(invoices.tax_for(10000), 800)

    def test_invoice_total(self):
        self.assertEqual(invoices.invoice_total([(1000, 2), (500, 1)]), (2500, 200, 2700))


if __name__ == "__main__":
    unittest.main()
