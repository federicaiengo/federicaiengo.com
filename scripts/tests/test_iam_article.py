"""Source contracts for the public IAM article; not a security or browser test."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class IamArticleTests(unittest.TestCase):
    def setUp(self):
        self.page = (ROOT / "src/pages/articles/authentication-is-not-authorization.astro").read_text(encoding="utf-8")
        self.index = (ROOT / "src/pages/articles/index.astro").read_text(encoding="utf-8")
    def test_article_navigation_preserves_archive(self):
        self.assertIn('href="/articles/authentication-is-not-authorization/"', self.index)
        for route in ("what-is-duckdb", "reliable-data-pipelines"):
            self.assertIn(f'href="/articles/{route}/"', self.index)
        case = (ROOT / "src/pages/projects/cyber-risk-assessment.astro").read_text(encoding="utf-8")
        self.assertIn('href="/articles/authentication-is-not-authorization/"', case)
    def test_scope_and_sources(self):
        for phrase in ("58 Python unittest methods", "24 simulated IAM decisions", "41565390636", "fictional decision model", "The registry is simulated", "No real supplier", "NOT ASSESSED", "Authorization_Cheat_Sheet.html", "csrc.nist.gov"):
            self.assertIn(phrase, self.page)
    def test_identity_and_privacy(self):
        self.assertIn("'@type': 'Article'", self.page)
        self.assertIn("https://federicaiengo.com/#person", self.page)
        self.assertIn('src="/fi-mark.svg"', self.page)
        for forbidden in ("Gossmere", "private-checkpoints", "/mnt/data/", "mailto:", "tel:"):
            self.assertNotIn(forbidden, self.page)

if __name__ == "__main__":
    unittest.main()
