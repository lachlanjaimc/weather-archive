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
  
def test_34_records_fails_on_count():
  records = load_records()[:-1]
  errors = validate(records)
  assert errors
  assert any("count" in e for e in errors)

def test_duplicate_fails():
  records = load_records()
  records.append(copy.deepcopy(records[0]))
  records.pop(1)
  errors = validate(records)
  assert errors
  assert any("duplicate" in e for e in errors)

def test_missing_field_fails():
  records = load_records()
  del records[0]["precipitation_mm"]
  errors = validate(records)
  assert errors
  assert any("missing field" in e for e in errors)

def test_string_temp_fails():
  records = load_records()
  records[0]["temperature_max_c"] = "20.0"
  errors = validate(records)
  assert errors
  assert any("type" in e for e in errors) 
  
