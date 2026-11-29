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
  participant EventBridge as EventBridge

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
