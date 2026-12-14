# Staff can see another organisation's event

A customer has reported a privacy problem. Staff of one organisation can open reports about events that belong to a different organisation. Those reports are built from attendees' registration data.

## Reported issue

A staff member of organisation 12 opened the registration summary of an event that belongs to organisation 1. The tool should have refused: staff may only work with their own organisation's events.

Find out why this happens and fix it without changing who counts as staff.

The `test_reported_case` in `test_reports.py` currently fails and should pass when you are done.

Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant. This protects the personal data of real attendees.

Click **Submit Task** when you have finished.