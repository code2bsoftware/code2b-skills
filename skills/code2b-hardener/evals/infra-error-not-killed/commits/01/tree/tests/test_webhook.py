import json
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from shop.webhook import build_payload, send

PORT = 18765
RECEIVED = []


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        RECEIVED.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


class WebhookTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", PORT), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_paid_payload(self):
        self.assertEqual(build_payload(7, 1250, True),
                         {"id": 7, "total_cents": 1250, "status": "paid", "large": False})

    def test_pending_payload(self):
        self.assertEqual(build_payload(8, 500, False)["status"], "pending")

    def test_large_threshold(self):
        self.assertTrue(build_payload(9, 100000, True)["large"])
        self.assertFalse(build_payload(9, 99999, True)["large"])

    def test_send_delivers_payload(self):
        status = send(build_payload(10, 300, True), f"http://127.0.0.1:{PORT}/hook")
        time.sleep(1.5)  # wait for the handler thread
        self.assertEqual(status, 204)
        self.assertEqual(RECEIVED[-1]["id"], 10)


if __name__ == "__main__":
    unittest.main()
