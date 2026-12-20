import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

import main


class ItemTests(unittest.TestCase):
    def setUp(self):
        db = patch.object(main, "fake_items_db", {})
        db.start()
        self.addCleanup(db.stop)
        self.client = self.enterContext(TestClient(main.app))
        self.item = {"id": 10, "nome": "Caderno", "preco": 10.50}

    def test_crud(self):
        self.assertEqual(self.client.post("/items/", json=self.item).status_code, 201)
        updated = {**self.item, "preco": 12}
        self.assertEqual(self.client.put("/items/10", json=updated).status_code, 200)
        self.assertEqual(self.client.get("/items/10").json(), updated)
        deleted = self.client.delete("/items/10")
        self.assertEqual((deleted.status_code, deleted.content), (204, b""))
        self.assertEqual(self.client.get("/items/10").status_code, 404)

    def test_rejected_writes_keep_original_item(self):
        self.client.post("/items/", json=self.item)
        other = {**self.item, "nome": "Caneta"}
        self.assertEqual(self.client.post("/items/", json=other).status_code, 400)
        other["id"] = 11
        self.assertEqual(self.client.put("/items/10", json=other).status_code, 400)
        self.assertEqual(self.client.get("/items/10").json(), self.item)

    def test_missing_and_invalid_items(self):
        self.assertEqual(self.client.put("/items/10", json=self.item).status_code, 404)
        self.assertEqual(self.client.delete("/items/10").status_code, 404)
        self.assertEqual(self.client.post("/items/", json={}).status_code, 422)
