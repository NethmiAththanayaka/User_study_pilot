"""Text of emails sent to attendees."""
import money


def confirmation_email(reg, event):
    return "Hi %s,\n\nYou are confirmed for %s on %s.\n" % (reg["name"] or "there", event["title"], event["starts_on"])


def cancellation_email(reg, event, refund_cents):
    text = "Hi %s,\n\nYour registration for %s was cancelled." % (reg["name"] or "there", event["title"])
    if refund_cents > 0:
        text += " We refunded %s." % money.format_cents(refund_cents)
    return text + "\n"
