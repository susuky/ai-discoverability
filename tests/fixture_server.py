"""Local fixture server shared by the tests and the reproducible demonstration."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
from urllib.parse import urlsplit

FIXTURES = Path(__file__).parent / "fixtures"


class FixtureServer:
    def __init__(self):
        self.requests = []
        self.extra = {}
        owner = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                owner.requests.append(self.path)
                path = urlsplit(self.path).path
                if path in owner.extra:
                    status, headers, body = owner.extra[path]
                elif path.endswith("/sitemap.xml") and path.split("/")[1] in ("before", "after"):
                    section = path.split("/")[1]
                    status, headers = 200, {"Content-Type": "application/xml"}
                    body = ('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                            f'<url><loc>{owner.origin}/{section}/</loc></url>'
                            f'<url><loc>{owner.origin}/{section}/guide.html</loc></url></urlset>')
                else:
                    file = FIXTURES / path.strip("/")
                    if path.endswith("/"):
                        file /= "index.html"
                    if file.is_file() and file.is_relative_to(FIXTURES):
                        status, headers = 200, {"Content-Type": "text/html; charset=utf-8"}
                        body = file.read_text().replace("__ORIGIN__", owner.origin)
                        if path == "/before/":
                            headers["X-Robots-Tag"] = "googlebot: noindex"
                    else:
                        status, headers, body = 404, {"Content-Type": "text/plain"}, "Not found"
                self.send_response(status)
                for key, value in headers.items():
                    if isinstance(value, list):
                        for item in value:
                            self.send_header(key, item)
                    else:
                        self.send_header(key, value)
                self.end_headers()
                self.wfile.write(body.encode())

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.origin = f"http://127.0.0.1:{self.server.server_port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *args):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
