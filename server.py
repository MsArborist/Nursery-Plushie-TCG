import http.server
import os
import socketserver

PORT = int(os.environ.get("PORT", 8000))


class QuietStaticHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    with socketserver.TCPServer(("0.0.0.0", PORT), QuietStaticHandler) as httpd:
        print(f"Nursery-Plushie-TCG board running on port {PORT}")
        httpd.serve_forever()
