"""Local HTTP server: stdlib only, binds 127.0.0.1:17540."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import build, demo_json, parse_input, report_json
from .web import PAGE

PORT = 17540


def health_json():
    return '{"ok":true,"agente":"ara1754","porta":17540}'


def handle(method, path, body=""):
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE
    if method == "GET" and path == "/api/health":
        return 200, "application/json", health_json()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", demo_json()
    if method == "POST" and path == "/api/build":
        return 200, "application/json", report_json(build(parse_input(body)))
    return 404, "application/json", '{"error":"not found"}'


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8") if length else ""
        code, ctype, payload = handle(method, self.path.split("?")[0], body)
        data = payload.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._reply("GET")

    def do_POST(self):
        self._reply("POST")

    def log_message(self, *args):
        pass


def serve():
    print("ARA 1754 Gymnastics Routine Builder at http://127.0.0.1:17540")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
