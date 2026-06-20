#!/usr/bin/env python3
"""Unified landing page server — stdlib only.
   GET /         → index.html (landing page)
   GET /health   → {"status":"ok","uptime":<seconds>}
   GET /projects → JSON array from projects.json
   CORS on API endpoints, 404 for unknown routes.
"""
import json
import os
import time
from http.server import HTTPServer, BaseHTTPRequestHandler

START_TIME = time.monotonic()
HERE = os.path.dirname(os.path.abspath(__file__))
INDEX_HTML = os.path.join(HERE, "index.html")
PROJECTS_FILE = os.path.join(HERE, "projects.json")
PORT = int(os.environ.get("PORT", 9999))


class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self._cors()
        self.end_headers()
        self.wfile.write(body)

    def _html(self, body_str, status=200):
        body = body_str.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _text(self, msg, status):
        body = msg.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self._cors()
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path == "/":
            try:
                with open(INDEX_HTML) as f:
                    self._html(f.read())
            except FileNotFoundError:
                self._text("index.html not found", 500)

        elif self.path == "/health":
            uptime = time.monotonic() - START_TIME
            self._json({"status": "ok", "uptime": round(uptime, 3)})

        elif self.path == "/projects":
            try:
                with open(PROJECTS_FILE) as f:
                    projects = json.load(f)
                self._json(projects)
            except FileNotFoundError:
                self._text("projects.json not found", 500)
            except json.JSONDecodeError:
                self._text("projects.json is invalid JSON", 500)

        else:
            self._text("not found", 404)

    def log_message(self, fmt, *args):
        print(f"{self.command} {self.path} → {args[1] if len(args) > 1 else '—'}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"landing-page server listening on :{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nshutting down")
        server.server_close()
