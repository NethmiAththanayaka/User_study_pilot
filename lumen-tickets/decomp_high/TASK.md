# Cancel many registrations at once

Support has asked for a way to cancel a whole group of registrations in one go (for example when an event is called off). Right now the admin tool can only cancel them one at a time with `cancel_registration`.

**First** write a short plan in `PLAN.md` (3 to 6 steps, in your own words). **Then** carry it out.

Implement `bulk_cancel(conn, user, reg_ids, reason)` in `service.py`. `user` is the staff member who runs it,
a dict like `{"id": 7, "role": "staff", "org_id": 1}`.

It should:

- cancel every registration in `reg_ids`, following the same rules as `cancel_registration`
  (only `confirmed` or `waitlisted` registrations can be cancelled; paid ones are refunded in full)
- return how many registrations were cancelled
- cope with the same id appearing more than once in the list (count and refund it once)
- write **one** audit entry with action `bulk_cancel` that records the reason and how many were
  cancelled (instead of one entry per registration)
- if any registration cannot be cancelled, or anything else goes wrong part-way, raise an error and leave the database exactly as it was before the call

The code is in `store.py`, `validators.py` and `service.py`. Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant.
Refunds issued here are real payments to attendees, and the registrations hold their personal data.