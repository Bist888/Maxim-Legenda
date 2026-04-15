import json
import tempfile
import unittest
from pathlib import Path

from src.phonebook.storage import PhonebookStore


class TestPhonebookStore(unittest.TestCase):
    def test_add_list_and_export(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "db.json"
            out = Path(td) / "out.csv"
            store = PhonebookStore(db)

            c1 = store.add_contact("Alice", "+1 (555) 000-0001", "a@example.com")
            c2 = store.add_contact("Bob", "8 999 111-22-33", None)

            contacts = store.list_contacts()
            self.assertEqual([c.id for c in contacts], [c1.id, c2.id])

            store.export_csv(out)
            self.assertTrue(out.exists())
            self.assertIn("Alice", out.read_text(encoding="utf-8"))

            # file should be valid JSON
            raw = json.loads(db.read_text(encoding="utf-8"))
            self.assertIn("contacts", raw)

    def test_update_remove_and_search(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "db.json"
            store = PhonebookStore(db)

            c1 = store.add_contact("Alice", "+15550000001", None)
            store.update(c1.id, email="alice@example.com")

            matches = list(store.iter_search("alice@"))
            self.assertEqual(len(matches), 1)

            store.remove(c1.id)
            self.assertEqual(store.stats().total, 0)

