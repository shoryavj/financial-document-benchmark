"""Compare a decoded prediction with a trusted answer sheet. Python 3.10+."""
import argparse
import json
import re
from decimal import Decimal
from pathlib import Path

STATE_NAMES = """Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|West Virginia|Wisconsin|Wyoming|District of Columbia"""
CODES = "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC"
STATES = dict(zip(STATE_NAMES.lower().split("|"), CODES.lower().split(), strict=True))
MONEY = {"gross_pay", "net_pay", "wages", "purchase_price", "credit", "debit", "balance", "amount"}


def text(value):
    return " ".join(value.casefold().split())


def amount(value):
    value = value.strip()
    negative = value.startswith("(") and value.endswith(")")
    if negative:
        value = value[1:-1].strip()
    if not re.fullmatch(r"(?:[+-]?\$?|\$[+-])\s*(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?", value):
        raise ValueError("Invalid amount")
    if negative and ("-" in value or "+" in value):
        raise ValueError("Double sign")
    return Decimal(("-" if negative else "") + re.sub(r"[$,\s]", "", value))


def same(field, expected, actual):
    if type(expected) is not type(actual):
        return False
    if expected is None:
        return True
    if field in MONEY:
        try:
            return amount(expected) == amount(actual)
        except ValueError:
            return False
    if field in {"buyer_names", "seller_names"}:
        return all(isinstance(v, str) for v in actual) and sorted(map(text, expected)) == sorted(map(text, actual))
    if field == "issuing_state":
        return STATES.get(text(expected), text(expected)) == STATES.get(text(actual), text(actual))
    if field in {"account_number", "licence_number", "tax_year", "statement_period", "date"} or field.endswith("_date") or field == "date_of_birth":
        return expected == actual
    return text(expected) == text(actual)


def score(key, response, incomplete=False):
    failed = incomplete or not isinstance(response, dict)
    if failed:
        response = {}
    points = {}
    blanks = set()

    def compare(expected, actual, prefix=""):
        for field, value in expected.items():
            if field != "transactions":
                if "transactions" in key and value is None:
                    blanks.add(prefix + field)
                points[prefix + field] = int(field in actual and same(field, value, actual[field]))

    compare(key, response)
    rows = response.get("transactions", [])
    if not isinstance(rows, list):
        rows = []
    expected = key.get("transactions", [])
    for i, row in enumerate(expected):
        got = rows[i] if i < len(rows) and isinstance(rows[i], dict) else {}
        compare(row, got, f"transactions[{i}].")
    # A bank layout with more empty cells must not receive extra reading credit.
    blank_correct = sum(points[name] for name in blanks)
    result = dict(correct=sum(points.values()) - blank_correct, total=len(points) - len(blanks),
                  points=points, extra_rows=max(0, len(rows) - len(expected)),
                  missing_rows=max(0, len(expected) - len(rows)), incomplete=failed)
    if "transactions" in key:
        result.update(blank_correct=blank_correct, blank_total=len(blanks))
    return result


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def reject_constant(value):
    raise ValueError("Invalid JSON constant")


def decode(raw):
    try:
        return json.loads(raw, object_pairs_hook=unique_keys, parse_constant=reject_constant)
    except ValueError:
        return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("prediction", type=Path)
    parser.add_argument("--incomplete", action="store_true")
    args = parser.parse_args()
    prediction = decode(args.prediction.read_text())
    print(json.dumps(score(json.loads(args.reference.read_text()), prediction, args.incomplete), indent=2))
