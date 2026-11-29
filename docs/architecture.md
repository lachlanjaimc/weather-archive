## System diagram (in words)

Open-Meteo Forecast API, EventBridge daily trigger, collector Lambda, DynamoDB WeatherArchive and S3 raw, summary Lambda, S3 summary/latest.json, S3 dashboard; API Gateway in front of the get-by-city Lambda; the CLI reading the sample file and the API

```mermaid
sequenceDiagram
  participant API as Open-Meteo API
  participant Collector as Collector Lambda
  participant Store as DynamoDB / S3
  participant Summary as Summary Lambda
  participant Gateway as API Gateway
  participant Client as CLI / Dashboard
  participant EventBridge as EventBridge (daily)

  EventBridge->>Collector: rate(1 day) trigger
  Collector->>API: GET forecast, past_days=7
  API-->>Collector: daily max/min, percipitation
  Collector->>Store: put 8 records per city
  Summary->>Store: scan WeatherArchive
  Summary->>Store: write summary.json
  Client->>Gateway: GET /cities/{city}
  Gateway->>Summary: invoke get-by-city
  Summary->>Store: query city
  Store-->>Summary: records
  Summary-->>Client: 200 with records
```

## Scheduled collector flow:
EventBridge rate(1 day) invokes the collector, which fetches all 5 cities, validates every day, writes DynamoDB and raw JSON.

## S3 layout: 
raw raw/{city}/{date}.json; archive daily/{date}.json and summary/latest.json

## Error handling
Failed city fetch: log the city, continue with the other 4 (per-city isolation); validation faliure: reject that day, log it, never write it; missing dat: report the gap, never invent a value.

## Cost note
On-demand DynamoDB, S3 storage, Lambda free tier; actual cost is read in the AWS Console (Billing/Cost Explorer)

## Security note
No secrets, no API key exists, least-privilege IAM per Lambda, Block public access is on for S3

## Decisions
- Forecast API is used for recent days, while Archive API is used to fill backlog. Archive lags current day by ~5 days.
- DynamoDB on-demand is used so there is no capacity planning required.
- urllib is used only in Lambdas so there's no dependencies to package.
