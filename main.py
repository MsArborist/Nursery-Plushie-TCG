import http.server
import os
import socketserver
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)


def resolve_port() -> int:
    raw_port = os.environ.get("PORT", "8000").strip()
    try:
        port = int(raw_port)
        return port if 1 <= port <= 65535 else 8000
    except ValueError:
        return 25278


class BoardHTTPServer(socketserver.TCPServer):
    allow_reuse_address = True


class QuietBoardHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    port = resolve_port()
    with BoardHTTPServer(("0.0.0.0", port), QuietBoardHandler) as httpd:
        print(f"Nursery-Plushie-TCG board running on http://0.0.0.0:{port}", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down board server.", flush=True)
