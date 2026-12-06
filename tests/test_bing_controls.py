"""Exercise Bing-specific controls through actual HTTP responses."""
import unittest
from fixture_server import FixtureServer
from test_audit import audit


class BingControls(unittest.TestCase):
    def test_bing_header_noindex_and_snippet_are_reported_separately(self):
        with FixtureServer() as site:
            site.extra["/page"] = (200, {"Content-Type": "text/html",
                "X-Robots-Tag": ["bingbot: noindex", "max-snippet: 0"]},
                "<title>Public guide</title><p>A public installation guide.</p>")
            report = audit.audit(site.origin + "/page", max_pages=1)
        page = report["pages"][0]
        self.assertFalse(page["googlebot_noindex"])
        self.assertTrue(page["bingbot_noindex"])
        self.assertTrue(page["googlebot_nosnippet"])
        self.assertTrue(page["bingbot_nosnippet"])
        self.assertEqual(page["bingbot_directives"], ["max-snippet: 0", "noindex"])
        codes = {item["code"] for item in report["findings"]}
        self.assertIn("bingbot_noindex", codes)
        self.assertIn("bingbot_snippet_restricted", codes)
        self.assertNotIn("googlebot_noindex", codes)

    def test_generic_and_bing_meta_preserve_each_provider_scope(self):
        with FixtureServer() as site:
            site.extra["/page"] = (200, {"Content-Type": "text/html"},
                '<title>Public guide</title><meta name="robots" content="noindex">'
                '<meta name="bingbot" content="nosnippet, noarchive">'
                '<p>A public installation guide.</p>')
            report = audit.audit(site.origin + "/page", max_pages=1)
        page = report["pages"][0]
        self.assertTrue(page["googlebot_noindex"])
        self.assertTrue(page["bingbot_noindex"])
        self.assertFalse(page["googlebot_nosnippet"])
        self.assertTrue(page["bingbot_nosnippet"])
        self.assertEqual(page["bingbot_directives"], ["noarchive", "noindex", "nosnippet"])
        self.assertEqual(page["googlebot_directives"], ["noindex"])

    def test_bing_parameterized_ai_headers_remain_in_their_bot_scope(self):
        with FixtureServer() as site:
            site.extra["/page"] = (200, {"Content-Type": "text/html",
                "X-Robots-Tag": [
                    "Bingbot: ai-training:disallow, ai-grounding:disallowextended",
                    "googlebot: nosnippet"]},
                "<title>Public guide</title><p>A public installation guide.</p>")
            report = audit.audit(site.origin + "/page", max_pages=1)
        page = report["pages"][0]
        self.assertEqual(page["bingbot_directives"],
                         ["ai-grounding:disallowextended", "ai-training:disallow"])
        self.assertEqual(page["googlebot_directives"], ["nosnippet"])
        self.assertFalse(page["bingbot_noindex"])
        self.assertFalse(page["bingbot_nosnippet"])
        self.assertTrue(page["googlebot_nosnippet"])
        self.assertFalse(any(item["code"].startswith("bingbot_")
                             for item in report["findings"]))


if __name__ == "__main__":
    unittest.main()
