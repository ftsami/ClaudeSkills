import unittest
import json
from pathlib import Path
from check import queue, date

class TestQueue(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path(__file__).with_name("sample.json").read_text())
        self.today = date(2026,12,15)

    def test_sample(self):
        items = queue(self.rows,self.today)
        self.assertEqual([i["status"] for i in items],["reopen","verify","ready for review","assign"])
        self.assertTrue(items[0]["overdue"])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            queue(self.rows * 2,self.today)

    def test_expiry(self):
        self.assertEqual(queue([self.rows[1]],date(2026,12,14))[0]["status"],"exception open")

    def test_evidence(self):
        for field in ("change","deployment","reviewer","test_record","retest"):
            self.assertEqual(queue([{**self.rows[2],field:" "}],self.today)[0]["status"],"verify")

    def test_failed(self):
        self.assertEqual(queue([dict(self.rows[2],retest="fail")],self.today)[0]["status"],"reopen")

    def test_date(self):
        with self.assertRaises(ValueError):
            queue([dict(self.rows[0],due="2026-02-31")],self.today)
