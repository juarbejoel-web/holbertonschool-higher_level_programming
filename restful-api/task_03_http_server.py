#!/usr/bin/python3
"""A simple API built with the http.server module."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class SimpleAPIHandler(BaseHTTPRequestHandler):
    """Handles GET requests and routes them to the right endpoint."""

    def _send(self, code, body, content_type="text/plain"):
        """Send a response with the given status code, body and type."""
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))

    def do_GET(self):
        """Route GET requests by path and send the matching response."""
        if self.path == "/":
            self._send(200, "Hello, this is a simple API!")
        elif self.path == "/data":
            data = {"name": "John", "age": 30, "city": "New York"}
            self._send(200, json.dumps(data), "application/json")
        elif self.path == "/status":
            self._send(200, "OK")
        elif self.path == "/info":
            info = {"version": "1.0",
                    "description": "A simple API built with http.server"}
            self._send(200, json.dumps(info), "application/json")
        else:
            self._send(404, "Endpoint not found")


if __name__ == "__main__":
    server = HTTPServer(("", 8000), SimpleAPIHandler)
    print("Serving on port 8000")
    server.serve_forever()
