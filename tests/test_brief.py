import unittest
from datetime import date

from tidepool.pipeline import ask, build
from tidepool.stages import summarize


class BuildTests(unittest.TestCase):
    def test_compost_beats_a_newer_football_clip(self):
        brief = build(today=date(2026, 5, 20))
        titles = [item["title"] for item in brief]
        self.assertLess(titles.index("Second compost bin"), titles.index("Sunday league scores"))
        compost = next(item for item in brief if item["title"] == "Second compost bin")
        self.assertIn("matched compost", compost["why"])
        self.assertIn("shade", compost["summary"])

    def test_why_and_skip(self):
        brief = build(today=date(2026, 5, 20))
        why = ask("why that one", brief)
        self.assertIn(brief[0]["title"], why["answer"])
        skip = ask("what should I skip", brief)
        self.assertIn(brief[-1]["title"], skip["answer"])


class SummaryTests(unittest.TestCase):
    def test_keeps_two_sentences(self):
        text = "One. Two. Three."
        self.assertEqual(summarize(text), "One. Two.")


if __name__ == "__main__":
    unittest.main()
