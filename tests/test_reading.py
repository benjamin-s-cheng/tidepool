import os
import tempfile
import unittest

from tidepool.config import inbox_dir
from tidepool.reading import EditionShelf, annotate_times, group_series, minutes
from tidepool.stages import load_inbox


class ReadingTests(unittest.TestCase):
    def test_minutes_round_up_a_short_note(self):
        self.assertEqual(minutes("one two three"), 1)
        self.assertEqual(minutes(""), 0)
        annotated = annotate_times([{"title": "A", "body": "word " * 400}])
        self.assertEqual(annotated[0]["minutes"], 2)

    def test_duplicate_titles_form_a_series(self):
        groups = group_series(load_inbox(inbox_dir()))
        keys = [row["key"] for row in groups]
        self.assertIn("retrieval notes from", keys)

    def test_shelf_keeps_the_latest_morning(self):
        shelf = EditionShelf(os.path.join(tempfile.mkdtemp(), "editions.sqlite"))
        shelf.save("2026-12-07", "morning", "old", created_at=1)
        shelf.save("2026-12-08", "morning", "new", created_at=2)
        shelf.save("2026-12-08", "evening", "later", created_at=3)
        self.assertEqual(shelf.latest("morning")["body"], "new")
        self.assertEqual(shelf.latest()["edition"], "evening")
        shelf.close()


if __name__ == "__main__":
    unittest.main()
