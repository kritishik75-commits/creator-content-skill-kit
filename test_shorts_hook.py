import unittest
from shorts_hook import hooks, score

class TestShortsHook(unittest.TestCase):
    def test_five_angles(self):
        self.assertEqual(len(hooks("morning aarti")), 5)

    def test_topic_in_every_hook(self):
        self.assertTrue(all("morning aarti" in h for _, h, _ in hooks("morning aarti")))

    def test_overpromise_scores_lower(self):
        self.assertLess(score("Guaranteed viral overnight rich secret trick now"),
                        score("Why does this work?"))

if __name__ == "__main__":
    unittest.main()
