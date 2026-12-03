"""Event list export (written by the AI assistant, awaiting review)."""
import db


def export_events_csv(conn, user, org_id):
    """Return an organisation's event titles and labels as CSV text.

    `user` is a dict like {"id": 7, "role": "staff", "org_id": 1}.
    Only staff may export. Each org's staff manage their own org's events.
    """
    if user.get("role") != "staff":
        raise PermissionError("only staff can export events")

    if org_id is None:
        raise ValueError("org_id is required")

    lines = ["title,label"]
    for r in db.list_events(conn, org_id):
        lines.append("%s,%s" % (r["title"], r["label"]))
    return "\n".join(lines) + "\n"
