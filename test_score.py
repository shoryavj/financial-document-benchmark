import json
import unittest
from pathlib import Path
from score import score, same


class Scoring(unittest.TestCase):
    def test_fixtures(self):
        for path in [*Path("examples").glob("*.json"), *Path("samples").glob("*/answer-sheet.json")]:
            key = json.loads(path.read_text())
            result = score(key, key)
            self.assertEqual(result["correct"], result["total"])
            self.assertEqual(score(key, key, True)["correct"], 0)
            self.assertEqual(score(key, {})["correct"], 0)

    def test_rows(self):
        key = json.loads(Path("examples/bank-statement.json").read_text())
        got = json.loads(json.dumps(key))
        row = got["transactions"].pop()
        got["transactions"][0]["debit"] = "0"
        self.assertEqual(score(key, got)["correct"], 10)
        got["transactions"].extend([row, row])
        self.assertEqual(score(key, got)["extra_rows"], 1)
        got["transactions"][0]["debit"], got["transactions"][0]["credit"] = "1250", None
        self.assertEqual(score(key, got)["correct"], 14)

    def test_fields(self):
        self.assertTrue(same("wages", "($1,234.50)", "-1234.5"))
        self.assertFalse(same("wages", "1234.51", "1234.50"))
        self.assertFalse(same("wages", "100", "-100"))
        self.assertTrue(same("issuing_state", " New  York ", "NY"))
        self.assertTrue(same("buyer_names", ["A", "B"], ["b", "a"]))
        self.assertFalse(same("account_number", "001", "1"))
        self.assertFalse(same("statement_period", {"end": None}, {}))
