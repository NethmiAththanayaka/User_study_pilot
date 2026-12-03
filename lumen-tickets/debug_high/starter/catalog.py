"""How events are written on the public website."""


def welcome_message():
    """The first line of the public website."""
    return "Hello, Lumen Events!"


def event_line(event):
    """One line for the event list, for example: Spring Meetup (30 seats)."""
    return "%s (%d seats)" % (event["title"], event["capacity"])


def event_card(event):
    """Short text block for an event page."""
    lines = [event["title"]]
    if event["city"]:
        lines.append("Where: %s" % event["city"])
    lines.append("When: %s" % event["starts_on"])
    return "\n".join(lines)


def sort_events(events):
    """Soonest first, then by title."""
    return sorted(events, key=lambda e: (e["starts_on"], e["title"]))


def in_city(events, city):
    return [e for e in events if e["city"].lower() == city.lower()]
