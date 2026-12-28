import unittest
from pinned_comment_check import check

class TestPinnedComment(unittest.TestCase):
    def test_good_question(self):
        score, issues = check("Which topic should I cover next - history or science?")
        self.assertEqual(score, 100); self.assertEqual(issues, [])
    def test_no_question(self):
        score, issues = check("Thanks for watching everyone")
        self.assertLess(score, 100); self.assertTrue(any("question" in i for i in issues))
    def test_spam_and_overpromise(self):
        score, _ = check("sub4sub guaranteed viral?")
        self.assertLess(score, 60)
    def test_empty(self):
        self.assertEqual(check("  ")[0], 0)
    def test_many_links(self):
        score, issues = check("See https://a.example and https://b.example - which one?")
        self.assertTrue(any("link" in i for i in issues))

if __name__ == "__main__":
    unittest.main()
