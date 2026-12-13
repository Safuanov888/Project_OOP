"""Локальный mock API. Только стандартная библиотека Python."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import json
import time


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        order_id = parse_qs(urlparse(self.path).query).get("order_id", ["unknown"])[0]
        if path == "/payment":
            time.sleep(1.0)
            self._send(200, {"order_id": order_id, "status": "paid"})
        elif path == "/delivery":
            time.sleep(1.5)
            self._send(200, {"order_id": order_id, "status": "in_transit", "eta": "2026-12-05"})
        elif path == "/error":
            self._send(503, {"error": "Service temporarily unavailable"})
        else:
            self._send(404, {"error": "Unknown endpoint"})

    def log_message(self, fmt: str, *args: object) -> None:
        print("[mock-api]", fmt % args)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Mock API: http://127.0.0.1:8000 (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
