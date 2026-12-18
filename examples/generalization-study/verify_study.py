#!/usr/bin/env python3
"""Run live audit.py against all 3 generalization-study before/fixed scenarios."""
import json
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUDIT = ROOT.parents[1] / "skills" / "ai-discoverability" / "scripts" / "audit.py"

SCENARIOS = [
    ("scenario-1-ferrule-cli", "https://ferrule-cli.dev"),
    ("scenario-2-kiln-and-crumb", "https://kilnandcrumb.example"),
    ("scenario-3-cronloom", "https://cronloom.tools"),
]


def serve_dir(directory: Path, origin_to_rewrite: str | None = None):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            req_path = self.path.split("?", 1)[0]
            if req_path in ("", "/"):
                req_path = "/index.html"
            target = (directory / req_path.lstrip("/")).resolve()
            if not str(target).startswith(str(directory.resolve())) or not target.is_file():
                self.send_response(404)
                self.end_headers()
                return
            data = target.read_bytes()
            if origin_to_rewrite and target.suffix in (".html", ".xml", ".txt", ".json"):
                local_origin = f"http://127.0.0.1:{self.server.server_address[1]}"
                data = data.decode("utf-8").replace(origin_to_rewrite, local_origin).encode("utf-8")
            ctype = {
                ".html": "text/html; charset=utf-8",
                ".xml": "application/xml; charset=utf-8",
                ".txt": "text/plain; charset=utf-8",
                ".json": "application/json; charset=utf-8",
                ".md": "text/markdown; charset=utf-8",
            }.get(target.suffix, "application/octet-stream")
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, fmt, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def run_audit(url: str) -> dict:
    proc = subprocess.run([sys.executable, str(AUDIT), url], capture_output=True, text=True, check=True)
    return json.loads(proc.stdout)


def main() -> int:
    write_artifacts = "--write" in sys.argv[1:]
    summary = []
    for name, prod_origin in SCENARIOS:
        sdir = ROOT / name
        baseline = json.loads((sdir / "audit-baseline.json").read_text(encoding="utf-8"))
        before_codes = [f["code"] for f in baseline.get("findings", [])]

        srv = serve_dir(sdir / "fixed", origin_to_rewrite=prod_origin)
        try:
            url = f"http://127.0.0.1:{srv.server_address[1]}/"
            after = run_audit(url)
        finally:
            srv.shutdown()

        if write_artifacts:
            (sdir / "audit-after.json").write_text(json.dumps(after, indent=2) + "\n", encoding="utf-8")
        after_codes = [f["code"] for f in after.get("findings", [])]
        summary.append({
            "scenario": name,
            "before_count": len(before_codes),
            "before_codes": before_codes,
            "after_count": len(after_codes),
            "after_codes": after_codes,
        })

    print(json.dumps(summary, indent=2))
    failed = [row for row in summary if row["after_count"] != 0]
    if failed:
        print("FAIL: non-zero findings remain after fix", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
