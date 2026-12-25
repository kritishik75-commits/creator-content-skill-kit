import unittest
from chapter_timestamps import parse_outline, build_chapters, fmt


class ChapterTimestampsTest(unittest.TestCase):
    def test_starts_at_zero_and_accumulates(self):
        r = build_chapters([(45, "Intro"), (120, "Main story"), (60, "Ending")])
        self.assertEqual(r["lines"], ["00:00 Intro", "00:45 Main story", "02:45 Ending"])
        self.assertEqual(r["issues"], [])
        self.assertEqual(r["total_seconds"], 225)

    def test_short_middle_section_flagged(self):
        r = build_chapters([(45, "Intro"), (5, "Blink"), (60, "Ending")])
        self.assertTrue(any("under the 10s minimum" in i for i in r["issues"]))

    def test_too_few_chapters_flagged(self):
        r = build_chapters([(45, "Intro"), (60, "Ending")])
        self.assertTrue(any("at least 3" in i for i in r["issues"]))

    def test_parse_outline_skips_comments(self):
        secs = parse_outline("# my outline\n30 | Intro\n\n90 | Main\n")
        self.assertEqual(secs, [(30, "Intro"), (90, "Main")])

    def test_hour_format(self):
        self.assertEqual(fmt(3725), "1:02:05")
        self.assertEqual(fmt(65), "01:05")


if __name__ == "__main__":
    unittest.main()
