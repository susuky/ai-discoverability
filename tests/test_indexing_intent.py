"""Exercise declared sitemap intent and real index controls over HTTP."""
import unittest
from fixture_server import FixtureServer
from test_audit import audit


class IndexingIntent(unittest.TestCase):
    def test_unlisted_noindexed_archive_remains_a_policy_review(self):
        with FixtureServer() as site:
            site.extra["/after/archive.html"] = (200, {"Content-Type": "text/html"},
                '<html><head><title>Archived experiment</title>'
                '<meta name="robots" content="noindex,follow"></head>'
                '<body><p>Original historical experiment retained for reference.</p></body></html>')
            report = audit.audit(site.origin + "/after/archive.html", max_pages=1)
        findings = {item["code"]: item for item in report["findings"]}
        self.assertEqual(findings["googlebot_noindex"]["level"], "review")
        self.assertEqual(findings["bingbot_noindex"]["level"], "review")
        self.assertEqual(findings["canonical_missing_or_ambiguous"]["level"], "review")
        self.assertTrue(report["pages"][0]["googlebot_noindex"])
        self.assertTrue(report["pages"][0]["bingbot_noindex"])

    def test_noindex_on_declared_search_entry_requires_an_intent_decision(self):
        with FixtureServer() as site:
            site.extra["/after/guide.html"] = (200, {"Content-Type": "text/html",
                "X-Robots-Tag": "noindex"}, '<title>Published installation</title>'
                '<p>Installation instructions for the maintained public product.</p>')
            report = audit.audit(site.origin + "/after/guide.html", max_pages=1)
        findings = {item["code"]: item for item in report["findings"]}
        self.assertEqual(findings["googlebot_noindex"]["level"], "error")
        self.assertEqual(findings["bingbot_noindex"]["level"], "error")
        self.assertIn("sitemap", findings["googlebot_noindex"]["detail"].lower())
        self.assertIn("sitemap", findings["bingbot_noindex"]["detail"].lower())

    def test_unlisted_public_page_keeps_its_canonical_fix(self):
        with FixtureServer() as site:
            site.extra["/after/new-product.html"] = (200, {"Content-Type": "text/html"},
                '<title>Newly published product</title>'
                '<p>A new public product page that is absent from the current sitemap.</p>')
            report = audit.audit(site.origin + "/after/new-product.html", max_pages=1)
        findings = {item["code"]: item for item in report["findings"]}
        self.assertEqual(findings["canonical_missing_or_ambiguous"]["level"], "fix")
        self.assertNotIn("googlebot_noindex", findings)
        self.assertNotIn("bingbot_noindex", findings)

    def test_provider_specific_noindex_keeps_other_provider_metadata_actionable(self):
        with FixtureServer() as site:
            site.extra["/after/bing-only.html"] = (200, {"Content-Type": "text/html",
                "X-Robots-Tag": "googlebot: noindex"},
                '<title>Provider-specific page</title>'
                '<p>This page retains its independent Bing indexing configuration.</p>')
            report = audit.audit(site.origin + "/after/bing-only.html", max_pages=1)
        findings = {item["code"]: item for item in report["findings"]}
        self.assertEqual(findings["googlebot_noindex"]["level"], "review")
        self.assertNotIn("bingbot_noindex", findings)
        self.assertEqual(findings["canonical_missing_or_ambiguous"]["level"], "fix")


if __name__ == "__main__":
    unittest.main()
