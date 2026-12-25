import http.client
import json
import tempfile
import threading
import unittest
from pathlib import Path

from app.server import make_server, parse_item


class ParseItemTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_item(b'{"sku": "BOLT-M8", "quantity": 0}'), ("BOLT-M8", 0))

    def test_invalid(self):
        for body in (b"", b"[]", b'{"sku": "A"}', b'{"sku": "", "quantity": 1}',
                     b'{"sku": "A", "quantity": -1}', b'{"sku": "A", "quantity": true}',
                     b'{"sku": "A", "quantity": 1.0}', b'{"sku": 1, "quantity": 1}',
                     b'{"sku": "A\\n", "quantity": 1}', b'{"sku": "A", "quantity": 1, "x": 1}'):
            with self.subTest(body=body), self.assertRaises(ValueError):
                parse_item(body)


class ServerTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.server = make_server("127.0.0.1", 0, str(Path(folder.name) / "test.db"))
        self.server.RequestHandlerClass.log_message = lambda *args: None
        thread = threading.Thread(target=self.server.serve_forever)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def call(self, method, path, body=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=10)
        try:
            connection.request(method, path, body)
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_flow(self):
        self.assertEqual(self.call("GET", "/health"), (200, {"status": "ok"}))
        self.assertEqual(self.call("GET", "/items"), (200, []))
        item = {"sku": "BOLT-M8", "quantity": 12}
        self.assertEqual(self.call("POST", "/items", json.dumps(item)), (201, item))
        item["quantity"] = 7
        self.assertEqual(self.call("POST", "/items", json.dumps(item)), (201, item))
        self.assertEqual(self.call("GET", "/items"), (200, [item]))

    def test_errors(self):
        self.assertEqual(self.call("GET", "/missing")[0], 404)
        self.assertEqual(self.call("POST", "/missing", "{}")[0], 404)
        self.assertEqual(self.call("POST", "/items", "{")[0], 422)
        self.assertEqual(self.call("POST", "/items", "x" * 5000)[0], 413)


if __name__ == "__main__":
    unittest.main()
