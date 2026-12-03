# Refunds are off by a cent

The customer support team has received complaints that some attendees are receiving refunds that are one cent short. These refunds are issued directly to attendees’ payment cards.

## Reported issue

An attendee paid $19.90 and cancelled their registration 10 days before the event.

* Amount paid: 1990 cents
* Actual refund: 1691 cents
* Expected refund: 1692 cents

According to the refund policy, the attendee should receive 85% of the amount paid, rounded to the nearest cent (with halves rounded up).

Find out why this happens and fix it without changing the existing refund percentages. 

The `test_reported_case` in `test_pricing.py` currently fails and should pass when you are done. Don't change the refund percentages.

Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant. These amounts are paid back to real attendees' cards.

Click **Submit Task** when you have finished.
