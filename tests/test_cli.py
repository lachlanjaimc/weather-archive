import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run_cli(*args):
  env = dict(os.environ)
  env["PYTHONPATH"] = str(ROOT / "cli")
  return subprocess.run(
    [sys.executable, "-m", "weatherctl", *args],
    cwd=ROOT, capture_output=True, text=True, env=env,
  )

def test_list_cities_contains_all_5():
  result = run_cli("list_cities")
  assert result.returncode == 0
  for city in ["denver", "london", "tokyo", "sydney", "adelaide"]:
    assert city in result.stdout

def test_get_london_returns_7():
  result = run_cli("get", "london", "--format", "json")
  assert result.returncode == 0
  assert len(json.loads(result.stdout)) == 7

def test_get_paris_not_found():
  result = run_cli("get", "paris")
  assert result.returncode == 2
  assert "City not found" in result.stdout
  assert "denver" in result.stdout
