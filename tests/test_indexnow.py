import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/ai-discoverability/scripts/submit_indexnow.py"

class IndexNowSubmission(unittest.TestCase):
    def setUp(self):
        self.received = []
        self.status = 202
        owner = self
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path == "/product/site-key.txt":
                    body = b"indexnow-test-key-2026"
                else:
                    self.send_error(404)
                    return
                self.send_response(200)
                self.end_headers()
                self.wfile.write(body)
            def do_POST(self):
                owner.received.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(owner.status)
                self.end_headers()
                self.wfile.write(b"key check pending" if owner.status == 202 else b"key rejected")
            def log_message(self, *args):
                pass
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.origin = "http://127.0.0.1:" + str(self.server.server_port)
        self.temp = TemporaryDirectory()
    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.temp.cleanup()
    def run_submission(self, urls, *options):
        root = Path(self.temp.name)
        (root / "urls.txt").write_text("\n".join(urls))
        run = subprocess.run([sys.executable, str(SCRIPT),
            "--key-location", self.origin + "/product/site-key.txt",
            "--urls-file", str(root / "urls.txt"),
            "--endpoint", self.origin + "/indexnow",
            "--output", str(root / "result.json"), *options],
            text=True, capture_output=True)
        return run, json.loads((root / "result.json").read_text())
    def test_pending_and_rejected_responses_retain_provider_state(self):
        urls = [self.origin + "/product/", self.origin + "/product/install/"]
        run, report = self.run_submission(urls)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(report["httpStatus"], 202)
        self.assertEqual(report["outcome"], "received; ownership validation pending")
        self.assertEqual(self.received[0]["urlList"], urls)
        self.assertEqual(self.received[0]["key"], "indexnow-test-key-2026")
        self.status = 403
        run, report = self.run_submission(urls)
        self.assertEqual(run.returncode, 1)
        self.assertEqual(report["httpStatus"], 403)
        self.assertEqual(report["response"], "key rejected")
        self.assertEqual(report["outcome"], "submission rejected")
    def test_scope_and_dry_run_send_no_notification(self):
        run, report = self.run_submission([self.origin + "/another-project/"])
        self.assertEqual(run.returncode, 1)
        self.assertIn("outside", report["error"])
        self.assertEqual(self.received, [])
        run, report = self.run_submission([self.origin + "/product/"], "--dry-run")
        self.assertEqual(run.returncode, 0)
        self.assertEqual(report["outcome"], "prepared; no notification sent")
        self.assertEqual(self.received, [])

if __name__ == "__main__":
    unittest.main()
