"""Exercise the installed-style, two-document evidence CLI against real HTTP."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from fixture_server import FixtureServer

SCRIPT = Path(__file__).parents[1] / "skills/ai-discoverability/scripts/evidence.py"


class EvidenceChecks(unittest.TestCase):
    def check(self, origin, code, **fields):
        args = ["--claim", "Two cards", "--source", "cards.csv", "--evidence", "chat,貓"]
        for key, value in fields.items():
            args[args.index("--" + key) + 1] = value
        p = subprocess.run([sys.executable, SCRIPT, origin + "/start", *args],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, code, p.stderr + p.stdout)
        return json.loads(p.stdout)

    def test_claim_source_and_csv_are_independent_checks(self):
        with FixtureServer() as site:
            site.extra["/start"] = (200, {"Content-Type": "text/html"},
                '<head><base href="/data/"><title>Only metadata</title></head>'
                '<body>Two <b>cards</b> <a href="cards.csv">Get CSV</a>'
                '<div hidden><a href="extra.csv">Other</a></div>'
                '<script>secret</script><a href="broken">Broken</a></body>')
            site.extra["/data/cards.csv"] = (200, {"Content-Type": "text/csv"}, "chat,貓\nchien,狗\n")
            result = self.check(site.origin, 0)
            self.assertTrue(result["linked"])
            self.assertTrue(result["document"]["found"])
            self.assertFalse(self.check(site.origin, 1, evidence="chien,貓")["document"]["found"])
            for phrase in ("Only metadata", "secret"):
                self.assertFalse(self.check(site.origin, 1, claim=phrase)["entry"]["found"])
            self.assertIsNone(self.check(site.origin, 1, source="extra.csv")["document"])
            self.assertNotIn("/data/extra.csv", site.requests)
            missing = self.check(site.origin, 2, source="broken")
            self.assertEqual(missing["document"]["status"], 404)
            self.assertIsNone(missing["document"]["found"])

    def test_inline_markup_preserves_visible_words_on_both_pages(self):
        with FixtureServer() as site:
            site.extra["/start"] = (200, {"Content-Type": "text/html"},
                '<body>可匯出<strong>兩條</strong>河道<a href="proof">查看</a></body>')
            site.extra["/proof"] = (200, {"Content-Type": "text/html"},
                '<body><p>河道名稱為<strong>南溪</strong>。</p><p>附錄</p></body>')
            options = dict(claim="可匯出兩條河道", source="proof")
            self.check(site.origin, 0, evidence="河道名稱為南溪。", **options)
            self.check(site.origin, 1, evidence="南溪。附錄", **options)

    def test_unicode_source_uses_encoded_request_and_keeps_original_link(self):
        with FixtureServer() as site:
            site.extra["/start"] = (200, {"Content-Type": "text/html"},
                '<body>可匯出兩條河道<a href="data/河道.csv">下載</a></body>')
            path = "/data/%E6%B2%B3%E9%81%93.csv"
            site.extra[path] = (200, {"Content-Type": "text/csv"}, "編號,名稱\nB,南溪\n")
            result = self.check(site.origin, 0, claim="可匯出兩條河道", source="data/河道.csv", evidence="B,南溪")
            self.assertEqual(result["source"], site.origin + "/data/河道.csv")
            self.assertEqual(site.requests, ["/start", path])

    def test_exact_anchor_and_source_body(self):
        with FixtureServer() as site:
            site.extra["/start"] = (200, {"Content-Type": "text/html"},
                '<body>Two cards <a href="/proof#cards">Details</a></body>')
            site.extra["/proof"] = (200, {"Content-Type": "text/html"},
                '<body><h2 id="cards">chat,貓</h2><template>unpublished</template></body>')
            self.assertTrue(self.check(site.origin, 0, source="/proof#cards")["document"]["found"])
            self.assertFalse(self.check(site.origin, 1, source="/proof#other")["linked"])
            self.assertFalse(self.check(site.origin, 1, source="/proof#cards",
                                        evidence="unpublished")["document"]["found"])
