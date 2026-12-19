import importlib.util
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parent))
from fixture_server import FixtureServer

SCRIPT = Path(__file__).parents[1] / "skills/ai-discoverability/scripts/audit.py"
spec = importlib.util.spec_from_file_location("audit", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class AuditFailures(unittest.TestCase):

    def test_public_prerendered_image_link_uses_public_deployment_path(self):
        body = ('<title>Case study</title><a id="full-size-link" '
                'href="http://127.0.0.1:5840/assets/after.png">Open image</a>'
                '<a href="../assets/after.png">After</a>'
                '<a href="https://docs.example/guide">Guide</a>')
        response = {"body": body, "final_url": "https://owner.github.io/project/cases/",
                    "headers": {}}
        robots = {"status": 404, "truncated": False}
        before = audit.html_report(response, [], robots)
        self.assertEqual(before["local_preview_links"],
                         ["http://127.0.0.1:5840/assets/after.png"])
        response["body"] = body.replace("http://127.0.0.1:5840/assets/after.png",
                                        "../assets/after.png")
        after = audit.html_report(response, [], robots)
        self.assertEqual(after["local_preview_links"], [])
        self.assertEqual(after["links"][0]["url"],
                         "https://owner.github.io/project/assets/after.png")

    def test_loopback_links_are_reported_only_on_public_pages(self):
        urls = ["http://localhost:5840/image", "http://127.0.0.2/image",
                "http://[::1]/image", "http://preview.localhost/image",
                "http://0.0.0.0/image"]
        body = "".join(f'<a href="{url}">Image</a>' for url in urls)
        robots = {"status": 404, "truncated": False}
        response = {"body": body, "final_url": "https://example.com/cases/",
                    "headers": {}}
        self.assertEqual(audit.html_report(response, [], robots)["local_preview_links"],
                         sorted(urls))
        response["final_url"] = "http://127.0.0.1:5840/cases/"
        self.assertEqual(audit.html_report(response, [], robots)["local_preview_links"], [])
        self.assertFalse(audit.local_preview_url("https://notlocalhost.example/image"))

    def test_real_http_before_after_closes_actual_defects(self):
        with FixtureServer() as site:
            before = audit.audit(site.origin + "/before/")
            after = audit.audit(site.origin + "/after/")
        codes = {f["code"] for f in before["findings"]}
        self.assertTrue({"googlebot_noindex", "broken_internal_url", "invalid_json_ld",
                         "missing_title", "canonical_missing_or_ambiguous"} <= codes)
        self.assertEqual(after["findings"], [])
        self.assertEqual(after["coverage"]["fetched_pages"], 2)
        self.assertEqual(before["search_outcomes"], after["search_outcomes"])

    def test_origin_robots_specific_group_and_longest_allow(self):
        with FixtureServer() as site:
            site.extra["/robots.txt"] = (200, {"Content-Type": "text/plain"}, """
User-agent: *
Disallow: /
User-agent: Googlebot
Disallow: /after/
Allow: /after/$
User-agent: Googlebot
Allow: /after/guide.html
""")
            result = audit.audit(site.origin + "/after/")
            self.assertIn("/robots.txt", site.requests)
            self.assertNotIn("/after/robots.txt", site.requests)
        home, guide = result["pages"]
        self.assertTrue(home["robots_policies"]["Googlebot"]["allowed"])
        self.assertTrue(guide["robots_policies"]["Googlebot"]["allowed"])
        self.assertFalse(home["robots_policies"]["OAI-SearchBot"]["allowed"])

    def test_scoped_header_and_duplicate_headers(self):
        with FixtureServer() as site:
            html = '<html><head><title>A</title></head><body>A page</body></html>'
            site.extra["/page"] = (200, {"Content-Type": "text/html", "X-Robots-Tag":
                ["bingbot: noindex", "max-snippet: 0"]}, html)
            result = audit.audit(site.origin + "/page", max_pages=1)
            page = result["pages"][0]
        self.assertFalse(page["googlebot_noindex"])
        self.assertTrue(page["googlebot_nosnippet"])
        self.assertEqual(len(page["headers"]["x-robots-tag"]), 2)

    def test_budget_reports_unvisited_and_keeps_external_origin_unfetched(self):
        with FixtureServer() as external, FixtureServer() as site:
            site.extra["/"] = (200, {"Content-Type": "text/html"},
                f'<a href="/one">one</a><a href="/two">two</a><a href="{external.origin}/external">external</a>')
            result = audit.audit(site.origin, max_pages=1)
            self.assertEqual(external.requests, [])
        self.assertEqual(result["coverage"]["fetched_pages"], 1)
        self.assertEqual(set(result["coverage"]["unvisited_urls"]),
                         {site.origin + "/one", site.origin + "/two"})

    def test_html_base_and_redirect_destination(self):
        with FixtureServer() as site:
            site.extra["/start"] = (301, {"Location": "/after/"}, "")
            result = audit.audit(site.origin + "/start", max_pages=1)
            self.assertEqual(result["pages"][0]["final_url"], site.origin + "/after/")
            self.assertEqual(result["pages"][0]["redirects"][0]["status"], 301)
            site.extra["/base"] = (200, {"Content-Type": "text/html"},
                '<base href="/after/"><title>Example</title><link rel="canonical" href="guide.html">'
                '<a href="guide.html">guide</a>')
            result = audit.audit(site.origin + "/base", max_pages=1)
        page = result["pages"][0]
        self.assertEqual(page["canonical"], [site.origin + "/after/guide.html"])
        self.assertEqual(page["links"][0]["url"], site.origin + "/after/guide.html")

    def test_sitemap_index_namespace_and_nested_budget(self):
        with FixtureServer() as site:
            site.extra["/robots.txt"] = (200, {"Content-Type": "text/plain"},
                f"Sitemap: {site.origin}/index.xml")
            site.extra["/index.xml"] = (200, {"Content-Type": "application/xml"},
                '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                f'<sitemap><loc>{site.origin}/after/sitemap.xml</loc></sitemap></sitemapindex>')
            result = audit.audit(site.origin + "/after/", max_pages=1)
        self.assertEqual([s["kind"] for s in result["sitemaps"]], ["sitemapindex", "urlset"])
        self.assertIn(site.origin + "/after/guide.html", result["coverage"]["unvisited_urls"])

    def test_missing_scoped_sitemap_and_explicit_project_sitemap(self):
        with FixtureServer() as site:
            home = site.origin + "/after/"
            site.extra["/after/sitemap.xml"] = (404, {}, "Not found")
            missing = audit.audit(home, max_pages=1)
            self.assertEqual(site.requests, ["/after/", "/robots.txt", "/after/sitemap.xml"])
            self.assertIsNone(missing["pages"][0]["sitemap_listed"])
            self.assertIn(f"| {home} | 200 | unknown |", audit.markdown(missing))
            self.assertIn(f"| {home}sitemap.xml | 404 |", audit.markdown(missing))

            site.extra["/project.xml"] = (200, {"Content-Type": "application/xml"},
                '<urlset xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'
                f"<url><loc>{home}guide.html</loc><image:image><image:loc>{home}</image:loc>"
                "</image:image></url></urlset>")
            result = audit.audit(home, sitemap=site.origin + "/project.xml")
            entry, guide = result["pages"]
            self.assertIs(entry["sitemap_listed"], False)
            self.assertIs(guide["sitemap_listed"], True)
            report = audit.markdown(result)
            self.assertIn(f"| {site.origin}/project.xml | 200 |", report)
            self.assertIn(f"| {home} | 200 | no |", report)
            self.assertIn(f"| {home}guide.html | 200 | yes |", report)

    def test_incomplete_sitemap_is_unknown(self):
        with FixtureServer() as site:
            for body in ("<urlset>", "<html/>", "<urlset><url/></urlset>",
                         "<urlset><url><loc>relative</loc></url></urlset>",
                         "<urlset/>" + " " * audit.MAX_BYTES):
                with self.subTest(body=body[:60]):
                    site.extra["/after/sitemap.xml"] = (200, {"Content-Type": "application/xml"}, body)
                    result = audit.audit(site.origin + "/after/", max_pages=1)
                    self.assertIsNone(result["pages"][0]["sitemap_listed"])
                    self.assertIn("| 200 | unknown |", audit.markdown(result))
            self.assertTrue(result["sitemaps"][0]["truncated"])

    def test_partial_sitemap_index_keeps_confirmed_listings(self):
        with FixtureServer() as external, FixtureServer() as site:
            home = site.origin + "/after/"
            xml = {"Content-Type": "application/xml"}
            site.extra["/one.xml"] = (200, xml, f"<urlset><url><loc>{home}</loc></url></urlset>")
            site.extra["/two.xml"] = site.extra["/one.xml"]
            for children in ([site.origin + "/missing.xml"], [external.origin + "/map.xml"],
                             [site.origin + "/two.xml", home + "sitemap.xml"]):
                with self.subTest(children=children):
                    urls = [site.origin + "/one.xml", *children]
                    site.extra["/index.xml"] = (200, xml, "<sitemapindex>" +
                        "".join(f"<sitemap><loc>{url}</loc></sitemap>" for url in urls) + "</sitemapindex>")
                    result = audit.audit(home, sitemap=site.origin + "/index.xml")
                    entry, guide = result["pages"]
                    self.assertIs(entry["sitemap_listed"], True)
                    self.assertIsNone(guide["sitemap_listed"])
            self.assertEqual(external.requests, [])
            self.assertEqual(len(result["sitemaps"]), 3)
            self.assertEqual(result["coverage"]["pending_sitemaps"], [home + "sitemap.xml"])
            self.assertNotIn("/after/sitemap.xml", site.requests)
            self.assertIn("coverage.pending_sitemaps", audit.markdown(result))

    def test_cross_origin_declaration_leaves_coverage_incomplete(self):
        with FixtureServer() as external, FixtureServer() as site:
            remote = external.origin + "/map.xml"
            site.extra["/robots.txt"] = (200, {"Content-Type": "text/plain"},
                f"Sitemap: {site.origin}/after/sitemap.xml\nSitemap: {remote}")
            site.extra["/after/new"] = (200, {"Content-Type": "text/html"}, "<title>New</title>")
            result = audit.audit(site.origin + "/after/new", max_pages=1)
            self.assertEqual(external.requests, [])
            self.assertEqual(result["coverage"]["pending_sitemaps"], [remote])
            self.assertIsNone(result["pages"][0]["sitemap_listed"])

    def test_empty_canonical_and_unusual_jsonld_shape_do_not_hide_the_page(self):
        with FixtureServer() as site:
            site.extra["/unusual"] = (200, {"Content-Type": "text/html"},
                '<html><head><title>Unusual</title><link rel="canonical" href="">'
                '<script type="application/ld+json">{"@type":[{"name":"bad"},"Thing"]}</script>'
                '</head><body>A readable page</body></html>')
            result = audit.audit(site.origin + "/unusual", max_pages=1)
        page = result["pages"][0]
        self.assertEqual(page["canonical"], [None])
        self.assertEqual(page["json_ld"][0]["types"], ["Thing"])
        self.assertIn("canonical_missing_or_ambiguous", {f["code"] for f in result["findings"]})

    def test_bom_robots_and_unicode_http_url(self):
        groups, _ = audit.robots_groups("\ufeffUser-agent: Googlebot\nDisallow: /private")
        self.assertFalse(audit.robots_policy(groups, "Googlebot", "https://example.com/private", 200)["allowed"])
        with FixtureServer() as site:
            site.extra["/%E5%AD%B8"] = (200, {"Content-Type": "text/html"}, "<title>Learning</title><p>Available</p>")
            result = audit.audit(site.origin + "/學", max_pages=1)
        self.assertEqual(result["pages"][0]["status"], 200)

    def test_robots_error_is_unknown_and_unicode_rule_matches(self):
        policy = audit.robots_policy([], "Googlebot", "https://example.com/a", 503)
        self.assertIsNone(policy["allowed"])
        groups, _ = audit.robots_groups("User-agent: Googlebot\nDisallow: /學習\nAllow: /學習/open$")
        self.assertFalse(audit.robots_policy(groups, "Googlebot", "https://example.com/%E5%AD%B8%E7%BF%92", 200)["allowed"])
        self.assertTrue(audit.robots_policy(groups, "Googlebot", "https://example.com/學習/open", 200)["allowed"])



    def test_perplexity_bot_disallowed_finding(self):
        with FixtureServer() as site:
            site.extra["/robots.txt"] = (
                200,
                {"Content-Type": "text/plain"},
                "User-agent: PerplexityBot\nDisallow: /\nUser-agent: *\nAllow: /\n",
            )
            site.extra["/perplexity-check"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                "<!doctype html><html><head><title>Home</title>"
                "<meta name=\"description\" content=\"Summary\">"
                f"<link rel=\"canonical\" href=\"{site.origin}/perplexity-check\"></head>"
                "<body><h1>Home</h1><p>" + ("word " * 40) + "</p></body></html>",
            )
            report = audit.audit(site.origin + "/perplexity-check", max_pages=1)
        home = report["pages"][0]
        self.assertFalse(home["robots_policies"]["PerplexityBot"]["allowed"])
        self.assertTrue(home["robots_policies"]["OAI-SearchBot"]["allowed"])
        self.assertTrue(any(
            f["code"] == "crawler_disallowed" and "PerplexityBot" in f["detail"]
            for f in report["findings"]
        ))



    def test_llms_txt_optional_observation_and_html_fallback(self):
        html_page = (
            "<!doctype html><html><head><title>Docs</title>"
            "<meta name=\"description\" content=\"Docs summary\"></head>"
            "<body><h1>Docs</h1><p>" + ("word " * 40) + "</p></body></html>"
        )
        # Case A: valid Markdown /llms.txt
        with FixtureServer() as site:
            site.extra["/llms.txt"] = (
                200,
                {"Content-Type": "text/markdown; charset=utf-8"},
                "# Example Docs\n\n> Concise index\n\n- [Guide](https://example.com/guide)\n- [API](https://example.com/api)\n",
            )
            site.extra["/llms-ok"] = (200, {"Content-Type": "text/html; charset=utf-8"}, html_page)
            rep = audit.audit(site.origin + "/llms-ok", max_pages=1, check_llms_txt=True)
        self.assertTrue(rep["llms_txt"]["present"])
        self.assertTrue(rep["llms_txt"]["has_h1"])
        self.assertEqual(rep["llms_txt"]["link_count"], 2)
        self.assertFalse(rep["llms_txt"]["html_fallback"])
        self.assertFalse(any(f["code"] == "llms_txt_html_fallback" for f in rep["findings"]))

        # Case B: absent /llms.txt (404) produces zero llms findings
        with FixtureServer() as site:
            site.extra["/llms-absent"] = (200, {"Content-Type": "text/html; charset=utf-8"}, html_page)
            rep_absent = audit.audit(site.origin + "/llms-absent", max_pages=1, check_llms_txt=True)
        self.assertFalse(rep_absent["llms_txt"]["present"])
        self.assertFalse(rep_absent["llms_txt"]["html_fallback"])
        self.assertFalse(any(f["code"] == "llms_txt_html_fallback" for f in rep_absent["findings"]))

        # Case C: HTTP 200 HTML soft-404 at /llms.txt triggers review finding
        with FixtureServer() as site:
            site.extra["/llms.txt"] = (200, {"Content-Type": "text/html; charset=utf-8"}, "<!doctype html><html><body>SPA Shell</body></html>")
            site.extra["/llms-html"] = (200, {"Content-Type": "text/html; charset=utf-8"}, html_page)
            rep_html = audit.audit(site.origin + "/llms-html", max_pages=1, check_llms_txt=True)
        self.assertFalse(rep_html["llms_txt"]["present"])
        self.assertTrue(rep_html["llms_txt"]["html_fallback"])
        self.assertTrue(any(f["code"] == "llms_txt_html_fallback" for f in rep_html["findings"]))

    def test_llms_txt_default_unobserved_no_extra_request(self):
        html_page = (
            "<!doctype html><html><head><title>Docs</title>"
            "<meta name=\"description\" content=\"Docs summary\"></head>"
            "<body><h1>Docs</h1><p>" + ("word " * 40) + "</p></body></html>"
        )
        with FixtureServer() as site:
            site.extra["/llms.txt"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                "<!doctype html><html><body>SPA Shell</body></html>",
            )
            site.extra["/llms-default"] = (200, {"Content-Type": "text/html; charset=utf-8"}, html_page)
            rep = audit.audit(site.origin + "/llms-default", max_pages=1)
        self.assertEqual(rep["llms_txt"], {"status": "unobserved", "present": None})
        self.assertNotIn("/llms.txt", site.requests)
        self.assertFalse(any(f["code"] == "llms_txt_html_fallback" for f in rep["findings"]))



    def test_check_llms_txt_subpath_scope_fallback(self):
        html_page = (
            "<!doctype html><html lang=\"en\"><head><title>Docs</title>"
            "<meta name=\"description\" content=\"Docs summary\"></head>"
            "<body><h1>Docs</h1><p>" + ("word " * 40) + "</p></body></html>"
        )
        with FixtureServer() as site:
            site.extra["/docs/"] = (200, {"Content-Type": "text/html; charset=utf-8"}, html_page)
            site.extra["/docs/llms.txt"] = (200, {"Content-Type": "text/markdown; charset=utf-8"}, "# Docs Index\n\n- [Guide](https://example.com/docs/guide/)\n")
            report = audit.audit(site.origin + "/docs/", max_pages=2, check_llms_txt=True)
        self.assertTrue(report["llms_txt"]["present"])
        self.assertTrue(report["llms_txt"]["has_h1"])
        self.assertEqual(report["llms_txt"]["link_count"], 1)
        self.assertTrue(report["llms_txt"].get("scope_fallback"))
        self.assertTrue(report["llms_txt"]["url"].endswith("/docs/llms.txt"))

    def test_check_llms_txt_root_takes_precedence_over_subpath(self):
        html_page = (
            "<!doctype html><html lang=\"en\"><head><title>Docs</title>"
            "<meta name=\"description\" content=\"Docs summary\"></head>"
            "<body><h1>Docs</h1><p>" + ("word " * 40) + "</p></body></html>"
        )
        with FixtureServer() as site:
            site.extra["/docs/"] = (200, {"Content-Type": "text/html; charset=utf-8"}, html_page)
            site.extra["/llms.txt"] = (200, {"Content-Type": "text/markdown; charset=utf-8"}, "# Root Index\n\n- [Home](https://example.com/)\n")
            site.extra["/docs/llms.txt"] = (200, {"Content-Type": "text/markdown; charset=utf-8"}, "# Docs Index\n\n- [Guide](https://example.com/docs/guide/)\n")
            report = audit.audit(site.origin + "/docs/", max_pages=2, check_llms_txt=True)
        self.assertTrue(report["llms_txt"]["present"])
        self.assertFalse(report["llms_txt"].get("scope_fallback", False))
        self.assertTrue(report["llms_txt"]["url"].endswith("/llms.txt"))
        self.assertFalse(report["llms_txt"]["url"].endswith("/docs/llms.txt"))


    def test_markdown_includes_llms_txt_when_checked(self):
        with FixtureServer() as site:
            site.extra["/sub/"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                "<!doctype html><html><head><title>Sub</title></head><body><h1>Sub</h1><p>Content for subpath site.</p></body></html>",
            )
            site.extra["/sub/llms.txt"] = (
                200,
                {"Content-Type": "text/plain; charset=utf-8"},
                "# Sub Index\n\n- [Home](https://example.com/sub/)\n- [Docs](https://example.com/sub/docs/)\n",
            )
            report = audit.audit(site.origin + "/sub/", max_pages=2, check_llms_txt=True)
            md = audit.markdown(report)
            self.assertIn("## Optional llms.txt", md)
            self.assertIn("/sub/llms.txt", md)
            self.assertIn("present (H1, 2 links) [scope fallback]", md)

    def test_markdown_omits_llms_txt_when_unobserved(self):
        with FixtureServer() as site:
            report = audit.audit(site.origin + "/", max_pages=1, check_llms_txt=False)
            md = audit.markdown(report)
            self.assertNotIn("## Optional llms.txt", md)



    def test_crawl_skips_media_and_data_download_assets(self):
        with FixtureServer() as site:
            site.extra["/subapp/"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                '<!doctype html><html lang="en"><head>'
                '<title>Subtitle App</title>'
                '<meta name="description" content="Demo">'
                f'<link rel="canonical" href="{site.origin}/subapp/">'
                '</head><body>'
                '<p>Edit captions in the browser with a sample clip and downloadable tracks.</p>'
                '<a href="/subapp/clip.webm">Video</a>'
                '<a href="/subapp/sample.srt">SRT</a>'
                '<a href="/subapp/sample.vtt">VTT</a>'
                '<a href="/subapp/data.csv">CSV</a>'
                '<a href="/subapp/state.json">JSON</a>'
                '<a href="/subapp/playback.html">Playback</a>'
                '</body></html>',
            )
            site.extra["/subapp/playback.html"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                '<!doctype html><html lang="en"><head>'
                '<title>Playback</title>'
                '<meta name="description" content="Playback check">'
                f'<link rel="canonical" href="{site.origin}/subapp/playback.html">'
                '</head><body><p>Check captions in the native player with sufficient text length for audit.</p></body></html>',
            )
            site.extra["/subapp/clip.webm"] = (200, {"Content-Type": "video/webm"}, "binary-video")
            site.extra["/subapp/sample.srt"] = (200, {"Content-Type": "text/plain"}, "1\n00:00:00,000 --> 00:00:01,000\nHi\n")
            site.extra["/subapp/sample.vtt"] = (200, {"Content-Type": "text/vtt"}, "WEBVTT\n")
            site.extra["/subapp/data.csv"] = (200, {"Content-Type": "text/csv"}, "a,b\n1,2\n")
            site.extra["/subapp/state.json"] = (200, {"Content-Type": "application/json"}, "{}")
            report = audit.audit(site.origin + "/subapp/", max_pages=10, timeout=5)
            crawled = [p["url"] for p in report["pages"]]
            self.assertEqual(crawled, [site.origin + "/subapp/", site.origin + "/subapp/playback.html"])
            linked = {link["url"] for link in report["pages"][0]["links"]}
            self.assertIn(site.origin + "/subapp/clip.webm", linked)
            self.assertIn(site.origin + "/subapp/sample.srt", linked)
            self.assertIn(site.origin + "/subapp/data.csv", linked)
            self.assertIn(site.origin + "/subapp/state.json", linked)


    def test_social_meta_relative_and_local_preview_urls(self):
        with FixtureServer() as site:
            site.extra["/"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                (
                    "<!doctype html><html lang='en'><head>"
                    "<title>Social Meta Check</title>"
                    "<meta name='description' content='Checking social meta URLs.'>"
                    f"<link rel='canonical' href='{f'{site.origin}/'}'>"
                    "<meta property='og:image' content='preview.jpg'>"
                    "<meta property='og:url' content='http://127.0.0.1:4173/'>"
                    "</head><body><h1>Social Meta Check</h1>"
                    "<p>Public page with a relative og:image and local preview og:url to verify findings.</p>"
                    "</body></html>"
                ),
            )
            report = audit.audit(f"{site.origin}/", max_pages=5)
            codes = [(f["code"], f["detail"]) for f in report["findings"]]
            self.assertTrue(
                any(code == "invalid_document_url" and "meta og:image" in detail for code, detail in codes),
                codes,
            )
            # Note: FixtureServer itself runs on 127.0.0.1, so test local_preview_url via html_report directly on a public URL
            pub_resp = {
                "url": "https://example.com/",
                "final_url": "https://example.com/",
                "status": 200,
                "headers": {"Content-Type": "text/html"},
                "body": (
                    "<!doctype html><html><head><title>Pub</title>"
                    "<meta property='og:image' content='http://localhost:3000/card.png'>"
                    "<meta name='twitter:image' content='/relative.png'>"
                    "</head><body><h1>Pub</h1></body></html>"
                ),
            }
            robots_resp = {"status": 404, "truncated": False}
            page = audit.html_report(pub_resp, {}, robots_resp)
            self.assertIn("http://localhost:3000/card.png", page["local_preview_links"])
            self.assertTrue(
                any(u["attribute"] == "meta twitter:image" and u["value"] == "/relative.png" for u in page["invalid_urls"]),
                page["invalid_urls"],
            )

    def test_llms_txt_reports_relative_link_count(self):
        with FixtureServer() as site:
            site.extra["/"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                (
                    "<!doctype html><html lang='en'><head><title>Home</title>"
                    f"<link rel='canonical' href='{f'{site.origin}/'}'>"
                    "</head><body><h1>Home</h1><p>Content for llms.txt relative link counting test.</p></body></html>"
                ),
            )
            site.extra["/llms.txt"] = (
                200,
                {"Content-Type": "text/markdown; charset=utf-8"},
                "# Example\n- [Abs](https://example.com/a)\n- [Rel](/docs/guide.md)\n- [Anchor](#top)\n",
            )
            report = audit.audit(f"{site.origin}/", max_pages=3, check_llms_txt=True)
            self.assertTrue(report["llms_txt"]["present"])
            self.assertEqual(report["llms_txt"]["link_count"], 1)
            self.assertEqual(report["llms_txt"]["relative_link_count"], 1)
            md = audit.markdown(report)
            self.assertIn("1 links, 1 relative", md)

    def test_duplicate_meta_description_raises_review(self):
        with FixtureServer() as site:
            site.extra["/"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                (
                    "<!doctype html><html lang='en'><head>"
                    "<title>Page One</title>"
                    "<meta name='description' content='Shared boilerplate description across routes.'>"
                    f"<link rel='canonical' href='{site.origin}/'>"
                    "</head><body><h1>Page One</h1>"
                    "<p>First page with enough server text to avoid the thin-content review finding.</p>"
                    "<a href='/two'>Page Two</a></body></html>"
                ),
            )
            site.extra["/two"] = (
                200,
                {"Content-Type": "text/html; charset=utf-8"},
                (
                    "<!doctype html><html lang='en'><head>"
                    "<title>Page Two</title>"
                    "<meta name='description' content='Shared boilerplate description across routes.'>"
                    f"<link rel='canonical' href='{site.origin}/two'>"
                    "</head><body><h1>Page Two</h1>"
                    "<p>Second page with enough server text to avoid the thin-content review finding.</p>"
                    "</body></html>"
                ),
            )
            report = audit.audit(f"{site.origin}/", max_pages=5)
            codes = [f["code"] for f in report["findings"]]
            self.assertIn("duplicate_description", codes)

if __name__ == "__main__":
    unittest.main()
