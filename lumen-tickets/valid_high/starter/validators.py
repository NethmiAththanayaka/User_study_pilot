"""Business rules for registrations and event labels."""

CANCELLABLE = ("confirmed", "waitlisted")
ALLOWED_LABELS = ("draft", "featured", "archived")


def check_can_cancel(reg):
    if reg is None:
        raise ValueError("unknown registration")
    if reg["status"] not in CANCELLABLE:
        raise ValueError("registration %s is %s and cannot be cancelled" % (reg["id"], reg["status"]))


def check_can_relabel(event, new_label):
    if event is None:
        raise ValueError("unknown event")
    if new_label not in ALLOWED_LABELS:
        raise ValueError("label %r is not allowed" % new_label)
    if event["label"] == new_label:
        raise ValueError("event %s already has label %s" % (event["id"], new_label))
