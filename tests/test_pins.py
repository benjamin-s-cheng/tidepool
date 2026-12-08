import os
import tempfile
import unittest

from tidepool.flat import from_csv, to_csv
from tidepool.pins import PinBook, apply_pins, shape, without_tags


class PinTests(unittest.TestCase):
    def test_mute_then_pin(self):
        items = [
            {"id": "a", "title": "Football", "tags": ["football"]},
            {"id": "b", "title": "Bin", "tags": ["compost"]},
            {"id": "c", "title": "Keys", "tags": ["keyboards"]},
        ]
        self.assertEqual([item["id"] for item in without_tags(items, ["football"])], ["b", "c"])
        ordered = apply_pins(items, ["c"])
        self.assertEqual([item["id"] for item in ordered], ["c", "a", "b"])
        book = PinBook(os.path.join(tempfile.mkdtemp(), "pins.sqlite"))
        book.mute("football", created_at=1)
        book.pin("c", created_at=2)
        shaped = shape(items, book)
        self.assertEqual([item["id"] for item in shaped], ["c", "b"])
        book.close()


class FlatTests(unittest.TestCase):
    def test_csv_round_trip(self):
        text = to_csv(
            [{"id": "compost.md", "title": "Second compost bin", "date": "2026-12-02", "score": 1.25, "tags": ["compost", "garden"]}]
        )
        self.assertTrue(text.startswith("id,title,date,score,tags\n"))
        row = from_csv(text)[0]
        self.assertEqual(row["tags"], ["compost", "garden"])
        self.assertAlmostEqual(row["score"], 1.25)


if __name__ == "__main__":
    unittest.main()
