import unittest

from caption_check import check_cues, parse_srt

GOOD = """1
00:00:00,000 --> 00:00:03,000
Welcome back to the channel.

2
00:00:03,500 --> 00:00:06,500
Today we learn one small thing.
"""

FAST = """1
00:00:00,000 --> 00:00:01,000
THIS SENTENCE IS FAR TOO LONG AND LOUD FOR ONE SECOND OF SCREEN TIME
"""


class CaptionCheckTest(unittest.TestCase):
    def test_parse_srt(self):
        cues = parse_srt(GOOD)
        self.assertEqual(len(cues), 2)
        self.assertEqual(cues[0]["start"], 0.0)
        self.assertEqual(cues[1]["lines"], ["Today we learn one small thing."])

    def test_good_captions_pass(self):
        self.assertEqual(check_cues(parse_srt(GOOD)), [])

    def test_fast_loud_cue_flagged(self):
        problems = check_cues(parse_srt(FAST))
        joined = " ".join(problems)
        self.assertIn("chars/sec", joined)
        self.assertIn("ALL CAPS", joined)

    def test_overlap_flagged(self):
        cues = [
            {"start": 0.0, "end": 3.0, "lines": ["First line here."]},
            {"start": 2.0, "end": 5.0, "lines": ["Second line here."]},
        ]
        self.assertTrue(any("overlaps" in p for p in check_cues(cues)))


if __name__ == "__main__":
    unittest.main()
