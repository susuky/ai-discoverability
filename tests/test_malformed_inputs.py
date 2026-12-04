"""Regressions discovered after the independent novice run, using real HTTP."""
import unittest
from fixture_server import FixtureServer
from test_audit import audit


class MalformedInputs(unittest.TestCase):
    def test_malformed_links_and_canonicals_keep_other_page_evidence(self):
        with FixtureServer() as site:
            site.extra['/probe/'] = (200, {'Content-Type': 'text/html'},
                '<title>Readable page</title><link rel="canonical" href="http://[">'
                '<a href="http://[">Broken link</a><a href="guide.html">Guide</a>')
            site.extra['/probe/guide.html'] = (200, {'Content-Type': 'text/html'}, '<title>Guide</title>')
            report = audit.audit(site.origin + '/probe/')
        self.assertEqual(report['pages'][0]['title'], 'Readable page')
        self.assertEqual(report['pages'][0]['canonical'], [None])
        self.assertEqual({item['attribute'] for item in report['pages'][0]['invalid_urls']},
                         {'canonical href', 'a href'})
        self.assertIn('/probe/guide.html', site.requests)
        self.assertIn('invalid_document_url', {item['code'] for item in report['findings']})

    def test_valueless_attributes_preserve_visible_content_and_navigation(self):
        with FixtureServer() as site:
            site.extra['/probe/'] = (200, {'Content-Type': 'text/html'},
                '<html><head><title>Readable page</title><meta name="robots" content>'
                '<link rel="canonical" href></head><body><p aria-hidden>Visible answer</p>'
                '<a href="guide.html">Guide</a></body></html>')
            site.extra['/probe/guide.html'] = (200, {'Content-Type': 'text/html'}, '<title>Guide</title>')
            report = audit.audit(site.origin + '/probe/')
        page = report['pages'][0]
        self.assertIn('Visible answer', page['server_html_text_excerpt'])
        self.assertFalse(page['googlebot_noindex'])
        self.assertEqual(page['canonical'], [None])
        self.assertIn('/probe/guide.html', site.requests)

    def test_malformed_sitemap_loc_keeps_valid_discovery_and_reports_the_input(self):
        with FixtureServer() as site:
            site.extra['/probe/'] = (200, {'Content-Type': 'text/html'}, '<title>Entry</title>')
            site.extra['/probe/sitemap.xml'] = (200, {'Content-Type': 'application/xml'},
                '<urlset><url><loc>http://[</loc></url><url><loc>' + site.origin +
                '/probe/guide.html</loc></url></urlset>')
            site.extra['/probe/guide.html'] = (200, {'Content-Type': 'text/html'}, '<title>Guide</title>')
            report = audit.audit(site.origin + '/probe/')
        self.assertEqual(report['sitemaps'][0]['invalid_urls'], ['http://['])
        self.assertIn('/probe/guide.html', site.requests)
        self.assertIn('invalid_sitemap_url', {item['code'] for item in report['findings']})


if __name__ == '__main__':
    unittest.main()
