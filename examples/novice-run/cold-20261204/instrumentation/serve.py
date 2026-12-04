#!/usr/bin/env python3
"""Serve the evaluation copy under its deployment path; localhost only."""
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).parent / 'site'
class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        path = urlsplit(path).path
        if path.startswith('/fieldnotes/'):
            return str(ROOT / path[len('/fieldnotes/'):])
        return str(ROOT / '__not_served__')
    def do_GET(self):
        if urlsplit(self.path).path == '/fieldnotes':
            self.send_response(301)
            self.send_header('Location', '/fieldnotes/')
            self.end_headers()
            return
        super().do_GET()

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--port',type=int,default=8876)
    args=parser.parse_args()
    print(f'Serving {ROOT} at http://127.0.0.1:{args.port}/fieldnotes/',flush=True)
    ThreadingHTTPServer(('127.0.0.1',args.port),Handler).serve_forever()
