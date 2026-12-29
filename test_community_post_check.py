import unittest
from community_post_check import check

class TestCommunityPost(unittest.TestCase):
    def test_good_post(self):
        score, issues = check("New history video tomorrow. Which topic should I cover next - ships or radar?")
        self.assertEqual(score, 100); self.assertEqual(issues, [])
    def test_no_cta(self):
        score, issues = check("Just an update about the channel schedule for everyone here today.")
        self.assertLess(score, 100); self.assertTrue(any("call to action" in i for i in issues))
    def test_link_first_and_spam(self):
        score, issues = check("https://a.example sub4sub guaranteed viral?")
        self.assertLess(score, 60); self.assertTrue(any("link" in i for i in issues))
    def test_empty(self):
        self.assertEqual(check("  ")[0], 0)
    def test_hashtag_stuffing(self):
        score, issues = check("Which one? #a #b #c #d #e #f #a")
        self.assertTrue(any("hashtag" in i for i in issues))

if __name__ == "__main__":
    unittest.main()
