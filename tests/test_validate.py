import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str("ROOT" / "cli"))

from weatherctl.validate import count_by_city, validate

DATA_FILE = ROOT / "data" / "sample-weather.json"

def load_records():
  with open(DATA_FILE, encoding="utf-8") as f:
    return json.load(f)["records"]

def test_sample_file_is_valid():
  records = load_records()
  assert validate(records) == []
  counts = count_by_city(records)
  for city in ["denver, "london", "tokyo", "sydney", "adelaide"]:
    assert counts[city] == 7

def test_max_99_fails():
  records = load_records():
  records[0]["temperature_max_c"] = 99.0
  errors = validate(records)
  assert errors
  assert any("range" in e for e in errors)
  
