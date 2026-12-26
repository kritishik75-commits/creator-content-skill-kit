import unittest

from hashtag_check import check_hashtags


class HashtagCheckTests(unittest.TestCase):
    def test_clean_list_passes(self):
        result = check_hashtags("#history #radar #worldwar2")
        self.assertTrue(result["ok"])
        self.assertEqual(result["issues"], [])

    def test_too_many_flagged(self):
        text = " ".join(f"#tag{i}" for i in range(16))
        result = check_hashtags(text)
        self.assertFalse(result["ok"])
        self.assertTrue(any("over 15" in i for i in result["issues"]))

    def test_duplicate_and_generic_flagged(self):
        result = check_hashtags("#History #history #viral")
        self.assertFalse(result["ok"])
        self.assertTrue(any("duplicate" in i for i in result["issues"]))
        self.assertTrue(any("generic spam" in i for i in result["issues"]))

    def test_broken_and_missing_hash_flagged(self):
        result = check_hashtags("history #bad-tag #123")
        self.assertFalse(result["ok"])
        self.assertTrue(any("no leading" in i for i in result["issues"]))
        self.assertTrue(any("break a hashtag" in i for i in result["issues"]))
        self.assertTrue(any("numbers only" in i for i in result["issues"]))

    def test_empty_input_flagged(self):
        self.assertFalse(check_hashtags("")["ok"])


if __name__ == "__main__":
    unittest.main()
