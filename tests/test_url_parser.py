import unittest
from utils.url_parser import parse_github_url

class TestUrlParser(unittest.TestCase):
    def test_valid_urls(self):
        cases = [
            ("https://github.com/owner/repo", ("owner", "repo")),
            ("http://github.com/owner/repo", ("owner", "repo")),
            ("https://github.com/owner/repo/", ("owner", "repo")),
            ("git@github.com:owner/repo", ("owner", "repo")),
        ]
        for url, expected in cases:
            with self.subTest(url=url):
                self.assertEqual(parse_github_url(url), expected)

    def test_invalid_urls(self):
        cases = [
            "https://gitlab.com/owner/repo",
            "https://github.com/owner", # missing repo
            "just_a_string",
            "",
            None
        ]
        for url in cases:
            with self.subTest(url=url):
                self.assertEqual(parse_github_url(url), (None, None))

if __name__ == '__main__':
    unittest.main()
