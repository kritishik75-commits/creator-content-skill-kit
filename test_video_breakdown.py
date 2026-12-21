import unittest

from video_breakdown import analyse, parse_notes, render_plan

NOTES = """
0:00 surprising hook, why this failed
0:04 mistake number one
0:12 wait, the real reason
0:25 comment your answer and subscribe
"""


class VideoBreakdownTests(unittest.TestCase):
    def test_parse_and_pacing(self):
        rows = parse_notes(NOTES)
        self.assertEqual([r[0] for r in rows], [0, 4, 12, 25])
        stats = analyse(rows, total_seconds=30)
        self.assertEqual(stats["segments"], 4)
        self.assertEqual(stats["longest_segment"], 13)
        self.assertTrue(stats["hook_early"])
        self.assertTrue(stats["cta_found"])

    def test_plan_says_original(self):
        rows = parse_notes(NOTES)
        plan = render_plan(rows, analyse(rows, 30), "test topic")
        self.assertIn("new script, new visuals, new title", plan)
        self.assertIn("No view/income guarantee", plan)

    def test_too_few_notes_rejected(self):
        with self.assertRaises(ValueError):
            analyse(parse_notes("0:00 only one"))


if __name__ == "__main__":
    unittest.main()
