## WeatherArchive DynamoDB table
Partition key - `city` (String)
Sort key - `date` (String, YYYY-MM-DD)
Attributes - `temp_max_c`, `temp_min_c`, `precip_mm`; the 5 city keys
Validation - all four API arrays the same length; -50 <= temp <= 60 C, `precip_mm` >= 0; a failed day is rejected and logged.

## Decisions
city + date keys (all queries are by city, then date); temperatures and percipitation stored as numbers (for means and totals to be computed); rejected days are not written
