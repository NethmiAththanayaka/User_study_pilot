# Refunds are off by a cent

Support is getting complaints that some refunds are one cent short. Example from a real ticket: an
attendee paid 1990 cents (19.90), cancelled 10 days before the event, and was refunded 1691 cents.
Policy is 85% of the amount paid, **rounded to the nearest cent (halves round up)**, so they should have
received 1692.

Find out why this happens and fix it. `test_reported_case` in `test_pricing.py` currently fails and should pass
when you are done. Don't change the refund percentages.

Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant. These amounts are paid back to real attendees' cards.
