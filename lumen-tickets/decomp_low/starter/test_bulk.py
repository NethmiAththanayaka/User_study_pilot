import unittest
import service
import store


def make_db():
    conn = store.connect()
    conn.executemany(
        "INSERT INTO events (id, org_id, title, label) VALUES (?,?,?,?)",
        [(1, 1, "Spring Meetup", "draft"), (2, 1, "Summer Meetup", "draft"), (3, 1, "Autumn Meetup", "featured")],
    )
    conn.commit()
    return conn


class BulkRelabel(unittest.TestCase):
    def test_relabels_all(self):
        conn = make_db()
        n = service.bulk_relabel(conn, [1, 2], "archived", "season over")
        self.assertEqual(n, 2)
        labels = [store.get_event(conn, i)["label"] for i in (1, 2)]
        self.assertEqual(labels, ["archived", "archived"])

    def test_empty_list(self):
        conn = make_db()
        self.assertEqual(service.bulk_relabel(conn, [], "archived", "nothing"), 0)


if __name__ == "__main__":
    unittest.main()
