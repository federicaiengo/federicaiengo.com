"""Shared entry spacing source guard; not rendered layout measurement."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class EntrySpacingTests(unittest.TestCase):
    def test_desktop_and_mobile_entry_spacing(self):
        base = (ROOT / "src/layouts/Base.astro").read_text(encoding="utf-8")
        self.assertIn("main.home-main{padding-top:clamp(24px,3vw,36px)}", base)
        self.assertRegex(base, r"main:not\(\.home-main\)\{[^}]*padding-top:clamp\(24px,3vw,36px\)")
        self.assertIn("main:not(.home-main){padding-top:24px}", base)
        self.assertIn("main.home-main{padding-top:24px}", base)
        self.assertNotIn("padding-top:clamp(48px,6.5vw,94px)", base)
    def test_hero_copy_top_alignment_without_image_changes(self):
        base = (ROOT / "src/layouts/Base.astro").read_text(encoding="utf-8")
        self.assertIn("main.home-main > .hero{padding-top:0}", base)
        self.assertIn("main.home-main > .hero > div:first-child{align-self:start;min-width:0}", base)
        self.assertIn("main:not(.home-main) .fi-profile-hero > div:first-child{align-self:start;min-width:0}", base)
        about = (ROOT / "src/pages/about.astro").read_text(encoding="utf-8")
        self.assertNotIn(":global(main.about-main", about)
        self.assertIn('class="fi-portrait"', about)

if __name__ == "__main__":
    unittest.main()
