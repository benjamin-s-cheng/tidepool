import os
import tempfile
import unittest
from datetime import date

from tidepool.library import (
    ReadingQueue,
    clusters,
    dedupe,
    edition_for,
    normalize_title,
    render_digest,
    taste_delta,
    weighted_score,
)
from tidepool.pipeline import build, load_profile
from tidepool.stages import load_inbox
from tidepool.config import inbox_dir


class LibraryTests(unittest.TestCase):
    def test_dedupe_keeps_the_newer_title(self):
        items = load_inbox(inbox_dir())
        titles = [item["title"] for item in items]
        self.assertEqual(titles.count("Retrieval notes from the meetup"), 2)
        kept = dedupe(items)
        retrieval = [item for item in kept if normalize_title(item["title"]) == normalize_title("Retrieval notes from the meetup")]
        self.assertEqual(len(retrieval), 1)
        self.assertEqual(retrieval[0]["date"], "2026-11-18")

    def test_clusters_count_tags(self):
        grouped = clusters(load_inbox(inbox_dir()))
        by_tag = {row["tag"]: row["count"] for row in grouped}
        self.assertGreaterEqual(by_tag["retrieval"], 2)
        self.assertIn("compost", by_tag)

    def test_taste_can_add_an_interest(self):
        profile = {"interests": ["compost"], "weights": {"compost": 1.0}}
        item = {"tags": ["radio"], "date": "2026-12-03", "title": "Afternoon radio net"}
        updated = taste_delta(profile, item, direction=1)
        self.assertIn("radio", [name.lower() for name in updated["interests"]])
        self.assertGreater(updated["weights"]["radio"], 1.0)
        cooled = taste_delta(updated, item, direction=-1)
        self.assertLess(cooled["weights"]["radio"], updated["weights"]["radio"])

    def test_weighted_score_uses_the_weight(self):
        item = {"tags": ["compost"], "date": "2026-12-02", "title": "bin"}
        profile = load_profile()
        profile = dict(profile)
        profile["weights"] = {"compost": 2.0}
        scored = weighted_score(item, profile, date(2026, 12, 8))
        self.assertIn("compost", scored["matched"])
        self.assertGreater(scored["score"], 1.0)

    def test_queue_and_digest(self):
        path = os.path.join(tempfile.mkdtemp(), "queue.sqlite")
        queue = ReadingQueue(path)
        queue.add("compost.md", "Second compost bin", added_at=1)
        queue.mark("compost.md", "reading")
        self.assertEqual(queue.rows("reading")[0]["title"], "Second compost bin")
        with self.assertRaises(ValueError):
            queue.mark("compost.md", "archived")
        brief = build(today=date(2026, 12, 8))
        text = render_digest(brief, edition_for(8))
        self.assertTrue(text.startswith("# Morning pile"))
        self.assertIn("Second compost bin", text)
        queue.close()


if __name__ == "__main__":
    unittest.main()
