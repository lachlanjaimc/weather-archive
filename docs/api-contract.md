## Routes table:

`GET /cities` - 200, the 5 city keys

`GET /cities/{city}` - 200, that city's records sorted by date; 404 `{"error": "city not found"}` unknown city; 400 `{"error": "bad date format, use YYYY-MM-DD"}` bad date

`GET /summary` - 200, the 5-city summary

## Examples

`GET /cities` - 200:

{"cities": ["denver", "london", "tokyo", "sydney", "adelaide"]}

`GET /cities/adelaide` - 200 single record, will return last 7 days:

{"city": "adelaide", "records": [{"date": "2026-11-21", "temp_max_c": 30.8, "temp_min_c": 21.6, "percip_mm"; 0.8}]}

`GET /cities/adelaide?start=2026-11-21&end=2026-11-27` - 200, returns records in that range only. 400 if bad date format (e.g. start=21-11-2026)

`GET /cities/nowhere` - 404:

{"error": "unknown city", "valid_cities": ["denver", "london", "tokyo", "sydney", "adelaide"]}

`GET /summary` - 200, per city over the last 7 sample days:

```
{"summary": [
  {"city": "sydney", "mean_max_c": 27.1, "mean_min_c": 19.5, "total_percip_mm": 13.0},
  {"city": "adelaide", "mean_max_c": 27.1, "mean_min_c": 17.1, "total_percip_mm": 6.0},
  {"city": "tokyo", "mean_max_c": 14.6, "mean_min_c": 5.7, "total_percip_mm": 16.6},
  {"city": "denver", "mean_max_c": 11.3, "mean_min_c": -2.3, "total_percip_mm": 0.0},
  {"city": "london", "mean_max_c": 7.2, "mean_min_c": 3.1, "total_percip_mm": 0.6}
]}
```

## Decisions
Using 404 for an unknown city, but 400 for a bad request for date format (not YYYY-MM-DD); /summary serves the Lambda output and does not recompute the mean temperatures and total percipitation
