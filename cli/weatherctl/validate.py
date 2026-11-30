import json
import re
import sys
from pathlib import Path

CITIES = ["denver", "london", "tokyo", "sydney", "adelaide"]
REQUIRED_FIELDS = ["city", "date", "temperature_max_c", "temperature_min_c", "precipitation_mm"]
DATE_REGEX = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MIN_TEMP = -50
MAX_TEMP = 60

def count_by_city(records):
  counts = {}
  for r in records:
    if isinstance(r, dict) and "city" in r:
      counts[r["city"]] = counts.get(r["city"], 0) + 1
  return counts

def validate(records):
  errors = []

  if len(records) != 35:
    errors.append(f"count: expected 35, found {len(records)}")

  counts = count_by_city(records)

  if len(counts) != 5:
    errors.append(f"cities: expected 5, found {len(counts)}")

  for city in CITIES:
    if counts.get(city, 0) != 7:
      errors.append(f"count: city {city} has {counts.get(city, 0)} records, expected 7")

  seen = set()
  
  for i, r in enumerate(records):
    label = f"record {i}"
    if not isinstance(r, dict):
      errors.append(f"{label}: not an object")
      continue
    for field in REQUIRED_FIELDS:
      if field not in r:
        errors.append(f"{label}: missing field {field}")

    city = r.get("city")
    date = r.get("date")

    if city is not None and date is not None:
      key = (city, date)
      if key in seen:
        errors.append(f"Duplicate detected: city {city} date {date} appears more than once!")
      seen.add(key)

    if date is not None and not (isinstance(date, str) and DATE_REGEX.match(date)):
      errors.append(f"{label}: date {date!r} does not match YYYY-MM-DD")

    for field in ["temperature_max_c", "temperature_min_c", "precipitation_mm"]:
      value = r.get(field)
      if value is None or field not in r:
        continue
      if isinstance(value, bool) or not isinstance(value, (int, float)):
        errors.append(f"type: {label} field {field} is {value!r}, expected a number")

    tmax = r.get("temperature_max_c")
    tmin = r.get("temperature_min_c")
    precip = r.get("precipitation_mm")

    tmax_ok = isinstance(tmax, (int, float)) and not isinstance(tmax, bool)
    tmin_ok = isinstance(tmin, (int, float)) and not isinstance(tmin, bool)
    precip_ok = isinstance(precip, (int, float)) and not isinstance(precip, bool)
    
    if tmax_ok and not MIN_TEMP <= tmax <= MAX_TEMP:
      errors.append(f"range: {label} temperature_max_c {tmax} out of range {MIN_TEMP}..{MAX_TEMP}")
    if tmin_ok and not MIN_TEMP <= tmin <= MAX_TEMP:
      errors.append(f"range: {label} temperature_min_c {tmin} out of range {MIN_TEMP}..{MAX_TEMP}")
    if precip_ok and not precip >= 0:
      errors.append(f"range: {label} precipitation_mm {precip} is negative")
  
  return errors

  def warnings_for(records):
    """Out-of-order dates are a warning only"""
    warnings = []
    by_city = {}
    for r in records:
      if isinstance(r, dict) and isinstance(r.get("date"), str) and "city" in r:
        by_city.setdefault(r["city"], []).append(r["date"])
    for city, dates in by_city.items():
      if dates != sorted(dates):
        warnings.append(f"warning: dates for {city} are not in ascending order")
    return warnings

def print_report(path, records):
  """Print the validation report"""
  errors = validate(records)
  warnings = warnings_for(records)
  counts = count_by_city(records)

  print(f"file: {path}  records: {len(records)}")
  print(f"{'city':<10} {'records':>7}")

  for city in CITIES:
    print(f"{city:<10} {counts.get(city, 0):>7}")
  if errors:
    for e in errors:
      print(f"ERROR: {e}")
  else:
    print("OK")
  for w in warnings:
    print(w)
  
  return errors, warnings

def main(argv=None):
  argv = list(sys,argv[1:] if argv is None else argv)
  if len(argv) != 1:
    print("usage: python -m weatherctl validate <file>")
    return 2
  path = Path(argv[0])
  with open(path, encoding="utf-8") as f:
    data = json.load(f)
  records = data["records"] if isinstance(data, dict) else data
  errors, _warnings = print_report(str(path), records)
  return 2 if errors else 0

if __name__ == "__main__":
  raise SystemExit(main())
      

      
