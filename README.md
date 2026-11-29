# weather-archive

By Friday 4 December 2026, anyone can open a live dashboard and see 7 days of daily weather - maximum temperature, minimum temperature and percipitation - for 5 cities, collected automatically every morning from a public API, with a command-line tool and an API to query it, and a 7-day history that ties out to 35 daily records (5 cities x 7 days).

# The 5 cities

| City | Latitude | Longitude |
| --- | --- | --- |
| Denver | 39.7392 | -104.9903 |
| London | 51.5074 | -0.1278 |
| Tokyo | 35.6762 | 139.6503 |
| Sydney | -33.8688 | 151.2093 |
| Adelaide | -34.92866 | 138.59863 |

## Project structure

- `api/` - Lambda functions
- `cli/weatherctl` - Python CLI
- `data/` - city list and sample data
- `docs/` - architecture and API contract
- `infra/` - CloudFormation templates
- `tests/` - pytest tests
- `web/` - dashboard page

## How to run the CLI

```bash
python -m weatherctl list-cities
python -m weatherctl get london
python -m weatherctl compare
python -m weatherctl summary
```

## Contributing

- One branch per task, named after the task (for example `feature/weatherctl-v1`).
- Open a pull request into `main` for each task.
- CI must be green before merging - `python -m pytest` passes and the CLI commands run.
- Use sample data only, from the Open-Meteo Forecast API.

## Data source

Open-Meteo Forecast API, no API key, past_days=7, daily max/min temperature in degrees C and perciptiation in mm, timezone UTC. Archive API lags about 5 days - backfill only.
