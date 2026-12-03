# Lumen Events

Lumen Events is the web service that a community-events company runs for its customers. Organisations
publish events, people register (and pay), and staff manage registrations and refunds. The company's
customers depend on it. This folder is the part of the code you work in during every ticket.

## Files

| File | What it does |
|---|---|
| `db.py` | The SQLite database: tables, and functions that read from it |
| `store.py` | Functions that write to the database (registrations, status, refunds, labels, history, audit log) |
| `validators.py` | Business rules (what may be cancelled or relabelled) |
| `auth.py` | Who may do what: staff roles and the organisation check |
| `service.py` | Admin operations that combine the rules and the store functions |
| `money.py` | Money helpers: percentages, formatting, splitting |
| `pricing.py` | Prices, service fees, refunds and store credit |
| `discounts.py` | Promo codes and discounted prices |
| `invoices.py` | Invoice totals and tax |
| `dates.py` | Date helpers |
| `venue_math.py` | Counting helpers for seats |
| `seating.py` | Seat planning for the internal events dashboard |
| `waitlist.py` | Waitlist limits and rules |
| `catalog.py` | How events are written on the public website |
| `reports.py` | Summary reports for staff |
| `importer.py` | Reads event lists from CSV files |
| `notifications.py` | Text of emails sent to attendees |
| `test_*.py` | Tests. Run them all with `python3 -m unittest` (Windows: `python -m unittest`) |

## Things that are true everywhere in this code

- Money is always whole cents (1990 means 19.90).
- `revision` on an event or registration goes up by one on every change. Other systems (the wiki
  export job and the nightly finance sync) use it to find what changed.
- Staff belong to one organisation (`org_id`) and may only work with that organisation's data.
- A user is a dict like `{"id": 7, "role": "staff", "org_id": 1}`.
