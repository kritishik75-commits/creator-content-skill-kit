import unittest
from title_thumbnail_check import check_pair


class TestCheckPair(unittest.TestCase):
    def test_clean_pair_scores_high(self):
        r = check_pair("How radar changed the Battle of Britain in 1940",
                       "INVISIBLE SHIELD")
        self.assertGreaterEqual(r["score"], 90)
        self.assertEqual(r["issues"], [])

    def test_thumbnail_repeating_title_flagged(self):
        r = check_pair("Hanuman Chalisa meaning explained simply",
                       "HANUMAN CHALISA MEANING")
        self.assertTrue(any("repeats the title" in i for i in r["issues"]))

    def test_long_thumbnail_and_title_flagged(self):
        r = check_pair("x " * 45, "one two three four five six")
        self.assertTrue(any("cut off" in i for i in r["issues"]))
        self.assertTrue(any("2-4 big words" in i for i in r["issues"]))

    def test_overpromise_and_shouting_flagged(self):
        r = check_pair("GUARANTEED VIRAL VIDEO TRICK FOR EVERYONE",
                       "100% VIRAL!!")
        self.assertTrue(any("overpromise" in i for i in r["issues"]))
        self.assertTrue(any("ALL CAPS" in i for i in r["issues"]))


if __name__ == "__main__":
    unittest.main()
