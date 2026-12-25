from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
PARTIALS = ROOT / "layouts/partials"


class MobileTests(unittest.TestCase):
    def test_home_actions_use_current_documents_and_hide_on_desktop(self):
        template = (PARTIALS / "blox/resume-biography-3.html").read_text()
        css = (PARTIALS / "mobile-style.html").read_text()
        desktop, mobile = css.split("@media (max-width: 767px)")
        self.assertRegex(desktop, r"\.mobile-market-actions\s*\{\s*display: none;")
        self.assertRegex(mobile, r"\.mobile-market-actions\s*\{\s*display: flex;")
        self.assertIn('media="(max-width: 767px)" type="image/webp"', template)
        actions = template.split('class="mobile-market-actions">')[1].split("</div>")[0]
        self.assertIn('"uploads/JMP.pdf" | relURL', actions)
        self.assertIn("$block.content.button", actions)
        self.assertIn("download>", actions)

    def test_mobile_fonts_are_smaller_self_hosted_woff2(self):
        fonts = ROOT / "static/fonts/source-sans-3"
        for style in ("Regular", "Semibold"):
            mobile = fonts / f"SiteSans-{style}.woff2"
            original = fonts / f"SourceSans3-{style}.ttf.woff2"
            self.assertEqual(mobile.read_bytes()[:4], b"wOF2")
            self.assertLess(mobile.stat().st_size, original.stat().st_size)

    def test_cv_preview_is_inert_until_desktop(self):
        page = (ROOT / "layouts/_default/cv.html").read_text()
        self.assertIn("matchMedia('(min-width: 768px)')", page)
        self.assertEqual(page.count("<iframe"), 1)
        self.assertRegex(page, r"<template[^>]*>\s*<iframe")
        self.assertIn("if (desktopCV.matches && !preview)", page)

    def test_events_and_document_paths_match_the_site(self):
        analytics = (PARTIALS / "blox-analytics/services/google_analytics.html").read_text()
        self.assertEqual(analytics.count("googletagmanager.com/gtag/js"), 1)
        events = re.findall(r"gtag\('event', '([^']+)'", analytics)
        self.assertCountEqual(events, ["email_click", "cv_download", "jmp_download", "abstract_open"])
        for filename in re.findall(r"link.pathname === '/uploads/([^']+)'", analytics):
            self.assertTrue((ROOT / "static/uploads" / filename).is_file())

    def test_teaching_section_has_no_competing_page(self):
        self.assertTrue((ROOT / "content/teaching/_index.md").is_file())
        self.assertFalse((ROOT / "content/teaching.md").exists())
