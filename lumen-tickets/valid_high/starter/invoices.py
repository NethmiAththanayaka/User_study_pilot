"""Invoice totals and tax. All amounts are whole cents."""
import money

DEFAULT_TAX_PCT = 8


def line_total(unit_cents, quantity):
    return unit_cents * quantity


def tax_for(subtotal_cents, tax_pct=DEFAULT_TAX_PCT):
    return money.percent_of(subtotal_cents, tax_pct)


def invoice_total(lines, tax_pct=DEFAULT_TAX_PCT):
    """`lines` is a list of (unit_cents, quantity). Returns (subtotal, tax, total)."""
    subtotal = sum(line_total(unit, qty) for unit, qty in lines)
    tax = tax_for(subtotal, tax_pct)
    return subtotal, tax, subtotal + tax
