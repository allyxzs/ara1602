"""CLI + local server for ARA 1602 (stdlib only)."""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import analyze, demo_result
from .web import PAGE

CHART = '<svg xmlns="http://www.w3.org/2000/svg" width="425" height="360" viewBox="0 0 425 360"><rect width="425" height="360" fill="#0a101c"/><text x="36" y="44" font-family="sans-serif" font-size="22" font-weight="bold" fill="#ffffff">Glucose mass by element (g/mol)</text><rect x="70" y="119.81" width="62" height="180.19" rx="8" fill="#fbbf24"/><text x="101" y="326" text-anchor="middle" font-size="13" fill="#c9d6e8">C</text><text x="101" y="111.81" text-anchor="middle" font-size="13" fill="#ffffff">72.07</text><rect x="175" y="284.87" width="62" height="15.13" rx="8" fill="#fbbf24"/><text x="206" y="326" text-anchor="middle" font-size="13" fill="#c9d6e8">H</text><text x="206" y="276.87" text-anchor="middle" font-size="13" fill="#ffffff">6.05</text><rect x="280" y="60.00" width="62" height="240.00" rx="8" fill="#fbbf24"/><text x="311" y="326" text-anchor="middle" font-size="13" fill="#c9d6e8">O</text><text x="311" y="52.00" text-anchor="middle" font-size="13" fill="#ffffff">95.99</text></svg>\n'
PORT = 16020


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    filtered, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a == "--lang":
            skip = True
        else:
            filtered.append(a)
    args = filtered or ["demo"]
    cmd = args[0]
    if cmd in ("--version", "version"):
        print("ara1602 1.0.0")
    elif cmd == "demo":
        print(json.dumps(demo_result(), indent=2, ensure_ascii=False))
    elif cmd == "build":
        if len(args) < 2:
            print("usage: ara1602 build exemplo/molecula.json", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as fh:
            print(json.dumps(analyze(json.load(fh)), indent=2, ensure_ascii=False))
    elif cmd == "grafico":
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(CHART)
        else:
            sys.stdout.write(CHART)
    elif cmd == "serve":
        print(f"ARA 1602 at http://127.0.0.1:{PORT}")
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    else:
        print("commands: demo | build <file.json> | grafico [out.svg] | serve | --version",
              file=sys.stderr)
        return 2
    return 0


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGE)
        elif self.path == "/api/health":
            self._send(200, "application/json",
                       json.dumps({"ok": True, "agente": "ara1602", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, "application/json",
                       json.dumps(demo_result(), indent=2, ensure_ascii=False))
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/build":
            self._send(404, "application/json", json.dumps({"error": "not found"}))
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json",
                       json.dumps(analyze(payload), indent=2, ensure_ascii=False))
        except Exception as exc:  # noqa: BLE001 - report to caller as JSON
            self._send(400, "application/json", json.dumps({"error": str(exc)}))

    def log_message(self, *args):
        pass
