"""Source contracts for the public recruiter profile, not a rendered DOM audit."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]

def source(path):
    return (ROOT / path).read_text(encoding="utf-8")

class ProfessionalProfileTests(unittest.TestCase):
    def setUp(self):
        self.profile = source("src/pages/professional-profile.astro")

    def test_profile_navigation(self):
        about = source("src/pages/about.astro")
        self.assertIn('href="/professional-profile/"', about)
        self.assertEqual(len(re.findall(r"<h1(?:\s|>)", self.profile)), 1)
        for route in ("/projects/ecommerce-technical-evidence/",
                      "/projects/csv-data-quality-audit/",
                      "/tools/sql/", "/projects/insurance-claims-evidence/",
                      "/projects/ai-search-competitive-intelligence/",
                      "/research/", "/articles/", "/about/"):
            with self.subTest(route=route):
                self.assertIn(f'href="{route}"', self.profile)

    def test_scope_and_evidence_are_explicit(self):
        for phrase in ("15 of 28 original SQL models", "synthetic fixtures",
                       "19 Python regression tests", "controlled fictional inputs",
                       "35-prompt", "AI response observations remain pending",
                       "not client engagements"):
            self.assertIn(phrase, self.profile)
        ecommerce = source("src/pages/projects/ecommerce-technical-evidence.astro")
        csv = source("src/pages/projects/csv-data-quality-audit.astro")
        self.assertIn("15 of the original 28 dbt models", ecommerce)
        self.assertIn("19 Python regression tests", csv)
        self.assertIn("byte-identical JSON reports", csv)

    def test_public_contacts_only(self):
        self.assertIn("https://www.linkedin.com/in/federica-iengo", self.profile)
        self.assertIn("https://github.com/federicaiengo", self.profile)
        self.assertNotRegex(self.profile, r"mailto:|tel:|[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}")
        for forbidden in ("Gossmere", "private-checkpoints", "/mnt/data/"):
            self.assertNotIn(forbidden, self.profile)

    def test_capability_map_links_to_evidence(self):
        for phrase in ("Data engineering &amp; modeling", "Python &amp; data quality",
                       "Analytics &amp; business intelligence", "Snowflake execution is historical"):
            self.assertIn(phrase, self.profile)
        self.assertIn('href="/projects/hr-attrition-evidence/"', self.profile)
        self.assertIn('href="/projects/ecommerce-technical-evidence/"', self.profile)
        self.assertIn('href="/projects/csv-data-quality-audit/"', self.profile)

    def test_hr_scope_matches_documented_evidence(self):
        hr = source("src/pages/projects/hr-attrition-evidence.astro")
        self.assertIn("32/32 Python tests", hr)
        self.assertIn("38411506600", hr)
        self.assertIn("24 cleaning and aggregation tests plus eight workbook parity tests (32 total)", self.profile)
        self.assertIn("28 aggregate groups", self.profile)
        self.assertIn("desktop Excel compatibility and automated XLSX regeneration remain pending", self.profile)
        self.assertIn("38411506600", self.profile)

    def test_independent_grain_example_keeps_evidence_scopes_separate(self):
        page = source("src/pages/projects/ecommerce-technical-evidence.astro")
        self.assertIn("order_grain_check.py", page)
        self.assertIn("eight regression methods", page)
        self.assertIn("not another execution of the original warehouse models", page)
        self.assertIn("47652240883", page)
        self.assertIn("15 original SQL models through both facts", page)

if __name__ == "__main__":
    unittest.main()
