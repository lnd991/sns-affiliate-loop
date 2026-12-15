"""One-shot local receiver: saves POST body to a file, then exits.

Used to transfer the TikTok client secret from the developer portal
page (via fetch from page JS) into a local config file without the
secret passing through chat/tool output.

Usage: python secret_receiver.py <output_path> <port>
"""

import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class Handler(BaseHTTPRequestHandler):
    out_path = Path(sys.argv[1])

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    received = False

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)
        self.out_path.write_bytes(body)
        type(self).received = True
        self.send_response(200)
        self._cors()
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8799
    server = HTTPServer(("127.0.0.1", port), Handler)
    while not Handler.received:
        server.handle_request()
    print("received and saved")
