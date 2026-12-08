import os
import tempfile
import unittest
from datetime import date

from tidepool.config import inbox_dir
from tidepool.edition import top_titles, write_edition
from tidepool.feeds import load_json_inbox, merge_inboxes
from tidepool.stages import load_inbox


class EditionTests(unittest.TestCase):
    def test_edition_file_drops_duplicate_titles(self):
        dest = os.path.join(tempfile.mkdtemp(), "morning.md")
        written = write_edition(inbox_dir(), dest, date(2026, 12, 8), hour=8)
        self.assertEqual(written["edition"], "morning")
        with open(dest, encoding="utf-8") as handle:
            text = handle.read().lower()
        self.assertEqual(text.count("retrieval notes from the meetup"), 1)
        self.assertTrue(top_titles(dest, limit=1))

    def test_json_feed_merges(self):
        extra = load_json_inbox(inbox_dir())
        self.assertTrue(any(item["title"] == "Shop hours scrap" for item in extra))
        merged = merge_inboxes(load_inbox(inbox_dir()), extra)
        self.assertGreater(len(merged), len(load_inbox(inbox_dir())))


if __name__ == "__main__":
    unittest.main()
