"""Reads event lists from CSV files that organisers upload."""
import csv
import io

REQUIRED = ("title", "capacity")


def parse_events_csv(text):
    """Return a list of dicts with title, capacity, city. Raises ValueError on a bad file."""
    reader = csv.DictReader(io.StringIO(text))
    missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
    if missing:
        raise ValueError("missing column(s): %s" % ", ".join(missing))
    events = []
    for n, row in enumerate(reader, start=2):
        title = (row["title"] or "").strip()
        if not title:
            raise ValueError("line %d: title is empty" % n)
        try:
            capacity = int(row["capacity"])
        except (TypeError, ValueError):
            raise ValueError("line %d: capacity must be a whole number" % n)
        if capacity <= 0:
            raise ValueError("line %d: capacity must be positive" % n)
        events.append({"title": title, "capacity": capacity, "city": (row.get("city") or "").strip()})
    return events
