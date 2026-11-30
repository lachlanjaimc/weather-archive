"""weatherctl - query the weather archive sample data."""

import argparse
import json
import sys
from pathlib import Path

CITIES = ["denver", "london", "tokyo", "sydney", "adelaide"]
ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "sample-weather.json"
CITIES_FILE = ROOT / "data" / "cities.json"

def load_records():
  with open(DATA_FILE, encoding="utf-8") as f:
    return json.load(f)["records"]

def load_cities():
  with open(CITIES_FILE, encoding="utf-8") as f:
    return json.load(f)["cities"]

def cmd_list_cities(args):
  cities = load_cities()
  if args.format == "json":
    print(json.dumps(cities))
  else:
    for c in cities:
      print (f"{c['city']} {c['latitude']} {c['longitude']}")

def cmd_get(args):
  city = args.city.lower()
  if city not in CITIES:
    print(f"City not found: {args.city}. Valid cities: {', '.join(CITIES)}")
    sys.exit(2)
  rows = [r for r in load_records() if r["city"] == city]
  if args.format == "json":
    print(json.dumps(rows, indent=2))
  else:
    for r in rows:
      print(f"{r['date']}  max {r['temperature_max_c']}  min {r['temperature_min_c']}  precip {r['precipitation_mm']}")

def cmd_validate(args):
  with open(args.file, encoding="utf-8") as f:
    data = json.loads(f)
  records = data["records"] if isinstance(data, dict) else data 
  errors, _warnings = print_report(args.file, records)
  if errors:
    sys.exit(2)
  p_val.add_argument("file", help="Path to the JSON file to validate.")
  p_val.set_defaults(func=cmd_validate)
  
def main(argv=None):
  parser = argparse.ArgumentParser(
    prog="weatherctl", description="Query the weather archive."
  )
  sub = parser.add_subparsers(dest="command", required=True)

  p_list = sub.add_parser("list-cities", help="List the 5 cities.")
  p_list.add_argument("--format", choices=["table", "json"], default="table",
                      help="Output format.")
  p_list.set_defaults(func=cmd_list_cities)
  
  p_get = sub.add_parser("get", help="Show one city's daily records.")
  p_get.add_argument("city", help="City key, e.g. london.")
  p_get.add_argument("--format", choices=["table", "json"], default="table",
                     help="Output format.")
  p_get.set_defaults(func=cmd_get)

  args = parser.parse_args(argv)
  args.func(args)

if __name__ == "__main__":
  main()
