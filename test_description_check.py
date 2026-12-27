import unittest

from description_check import check_description


class DescriptionCheckTests(unittest.TestCase):
    def test_clean_description_passes(self):
        text = ("How radar changed night bombing in 1940, explained simply.\n"
                "Chapters and sources are listed below for easy checking.\n"
                "#history #radar")
        result = check_description(text)
        self.assertTrue(result["ok"])
        self.assertEqual(result["score"], 100)

    def test_link_first_and_short_opening_flagged(self):
        result = check_description("https://example.com\nHi")
        self.assertFalse(result["ok"])
        self.assertTrue(any("bare link" in i for i in result["issues"]))

    def test_wall_of_text_and_hashtag_stuffing_flagged(self):
        text = "word " * 80 + " ".join(f"#tag{i}" for i in range(16))
        result = check_description(text)
        self.assertTrue(any("line breaks" in i for i in result["issues"]))
        self.assertTrue(any("hashtags" in i for i in result["issues"]))

    def test_repeated_link_and_overpromise_flagged(self):
        text = ("A full explanation of the topic for new viewers today.\n"
                "More detail is below.\nhttps://example.com https://example.com\n"
                "This is guaranteed viral")
        result = check_description(text)
        self.assertTrue(any("repeated" in i for i in result["issues"]))
        self.assertTrue(any("overpromise" in i for i in result["issues"]))

    def test_empty_flagged(self):
        self.assertFalse(check_description("  ")["ok"])


if __name__ == "__main__":
    unittest.main()
