import unittest
from end_screen_check import check

class EndScreenCheckTest(unittest.TestCase):
    def test_good_plan_scores_100(self):
        score, issues = check(600, 585, ["video", "subscribe"],
                              "How radar changed 1940",
                              "Next, see how radar spotted the raid")
        self.assertEqual(score, 100); self.assertEqual(issues, [])

    def test_too_early_and_no_next_video(self):
        score, issues = check(600, 500, ["subscribe"], "", "Subscribe please")
        self.assertLess(score, 60)
        self.assertTrue(any("20s" in i for i in issues))
        self.assertTrue(any("no next video" in i for i in issues))

    def test_short_video_and_missing_cta(self):
        score, issues = check(20, 15, ["video"], "Next part", "")
        self.assertTrue(any("25s" in i for i in issues))
        self.assertTrue(any("call to action" in i for i in issues))

    def test_too_many_and_unknown_elements(self):
        score, issues = check(600, 590,
                              ["video", "playlist", "subscribe", "channel", "banner"],
                              "Next part", "Watch the next part")
        self.assertTrue(any("at most 4" in i for i in issues))
        self.assertTrue(any("unknown element" in i for i in issues))

    def test_overpromise_cta_rejected(self):
        score, issues = check(600, 588, ["video"], "Next part",
                              "Watch this and get rich, guaranteed")
        self.assertTrue(any("overpromise" in i for i in issues))

if __name__ == "__main__":
    unittest.main()
