import json
import unittest
from pathlib import Path
from score import score, same, decode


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
        result = score(key, got)
        self.assertEqual((result["correct"], result["total"]), (10, 14))
        self.assertEqual((result["blank_correct"], result["blank_total"]), (1, 4))
        self.assertEqual(result["missing_rows"], 1)
        got["transactions"].extend([row, row])
        self.assertEqual(score(key, got)["extra_rows"], 1)
        got["transactions"][0]["debit"], got["transactions"][0]["credit"] = "1250", None
        self.assertEqual(score(key, got)["correct"], 13)
        self.assertEqual(score(key, got)["blank_correct"], 3)

    def test_signed_amount(self):
        key = {"transactions": [{"amount": "-150.00", "debit": None, "credit": None}]}
        for value, correct in [("($150)", 1), ("150", 0), (None, 0), ("-150.01", 0)]:
            with self.subTest(value=value):
                got = {"transactions": [{"amount": value, "debit": None, "credit": None}]}
                self.assertEqual(score(key, got)["correct"], correct)
        moved = {"transactions": [{"amount": None, "debit": "150", "credit": None}]}
        result = score(key, moved)
        self.assertEqual((result["correct"], result["blank_correct"]), (0, 1))
        self.assertEqual(score(key, {}, True)["blank_correct"], 0)

    def test_licence_name(self):
        name = "Alex M. Reed-Wu"
        self.assertTrue(same("full_name", name, "alex  m. reed-wu"))
        for wrong in ["Reed-Wu Alex M.", "Alex Reed-Wu", "Alex M. Reed Wu"]:
            self.assertFalse(same("full_name", name, wrong))

    def test_invalid_json(self):
        for raw in ['{"x": 1, "x": 2}', '{"x": NaN}', '{']:
            self.assertIsNone(decode(raw))

    def test_fields(self):
        self.assertTrue(same("wages", "($1,234.50)", "-1234.5"))
        self.assertFalse(same("wages", "1234.51", "1234.50"))
        self.assertFalse(same("wages", "100", "-100"))
        self.assertTrue(same("issuing_state", " New  York ", "NY"))
        self.assertTrue(same("buyer_names", ["A", "B"], ["b", "a"]))
        self.assertFalse(same("account_number", "001", "1"))
        self.assertFalse(same("statement_period", {"end": None}, {}))
