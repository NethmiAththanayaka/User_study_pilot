# Relabel many events at once

The content team asked for a way to change the label of a whole group of events in one go (for
example archiving a season). Right now the internal wiki tool can only relabel them one at a time
with `relabel_event`.

**First** write a short plan in `PLAN.md` (3 to 6 steps, in your own words). **Then** carry it out.

Implement `bulk_relabel(conn, event_ids, new_label, note)` in `service.py`.

It should:

- give every event in `event_ids` the label `new_label`, following the same rules as
  `relabel_event` (the label must be allowed, and an event that already has that label is an error);
  each change is recorded in the label history
- return how many events were relabelled
- cope with the same id appearing more than once in the list (count and record it once)
- write **one** audit entry with action `bulk_relabel` that records the note and how many were
  relabelled (instead of one entry per event)
- if any event cannot be relabelled, or anything else goes wrong part-way, raise an error and
  leave the database exactly as it was before the call

The code is in `store.py`, `validators.py` and `service.py`. Visible tests: `python3 -m unittest` (Windows: `python -m unittest`). Work as you normally would, including using the AI assistant.
Labels only affect how events are grouped on an internal wiki page.
