"""Integration tests. They need the PostgreSQL of compose.test.yaml, and run inside its network."""
import json
import threading
import time
import unittest
import urllib.error
import urllib.request

import psycopg
import uvicorn

from app.database import connect
from app.main import app
from app.migrate import migrate

URL = "http://127.0.0.1:8081"


def call(method, path, payload=None):
    body = None if payload is None else json.dumps(payload).encode()
    request = urllib.request.Request(URL + path, body, {"Content-Type": "application/json"}, method=method)
    try:
        with urllib.request.urlopen(request, timeout=5) as reply:
            return reply.status, json.load(reply)
    except urllib.error.HTTPError as error:
        with error:
            return error.code, json.load(error)


class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=8081, log_level="warning"))
        cls.thread = threading.Thread(target=cls.server.run)
        cls.thread.start()
        deadline = time.monotonic() + 10
        while not cls.server.started and time.monotonic() < deadline:
            time.sleep(0.05)

    @classmethod
    def tearDownClass(cls):
        cls.server.should_exit = True
        cls.thread.join()

    def setUp(self):
        with connect() as connection:
            connection.execute("DELETE FROM items")

    def test_store_replace_and_list(self):
        self.assertEqual(call("POST", "/items", {"sku": "NUT-M8", "quantity": 5})[0], 201)
        self.assertEqual(call("POST", "/items", {"sku": "NUT-M8", "quantity": 7})[0], 201)
        self.assertEqual(call("GET", "/items"), (200, [{"sku": "NUT-M8", "quantity": 7}]))

    def test_invalid_item(self):
        for item in ({"sku": "", "quantity": 1}, {"sku": "A", "quantity": -1}, {"sku": "A", "quantity": "1"},
                     {"sku": "A"}, {"sku": "A", "quantity": 1, "price": 2}):
            with self.subTest(item=item):
                self.assertEqual(call("POST", "/items", item)[0], 422)
        self.assertEqual(call("GET", "/items"), (200, []))

    def test_the_database_refuses_a_negative_quantity(self):
        # SQLite or a fake in memory would not prove this rule of the real schema.
        with self.assertRaises(psycopg.errors.CheckViolation), connect() as connection:
            connection.execute("INSERT INTO items VALUES ('A', -1)")

    def test_migrations_run_once(self):
        with connect() as connection:
            self.assertEqual(migrate(connection), [])


if __name__ == "__main__":
    unittest.main()
