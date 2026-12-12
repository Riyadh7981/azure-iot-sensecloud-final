# getReadings — S10 dashboard API

HTTP GET endpoint that returns recent S10 telemetry from Cosmos DB in the response shape expected by the Static Web App dashboard.

## Response shape

```json
{
  "scenario": "S10",
  "deviceId": "s10-2026512836",
  "readings": [
    {
      "deviceId": "s10-2026512836",
      "scenario": "S10",
      "temperature": 30.0,
      "humidity": 35.0,
      "humidex": 32.68,
      "status": "COMFORT"
    }
  ]
}
```

## Function App settings

Set these privately in Azure Function App Configuration:
- `COSMOS_ENDPOINT`
- `COSMOS_KEY`
- `COSMOS_DATABASE_NAME`
- `COSMOS_CONTAINER_NAME`
- `DASHBOARD_CORS_ORIGIN` (set to the exact Static Web App origin in production)

The function key is required because the HTTP trigger uses `authLevel: function`. Configure the dashboard to call the API through an appropriate protected integration. Do not commit the function key or Cosmos credentials.

## Deploy note

This is starter code for the Python v1 programming model used by the repository's `processTelemetry` function. It has not yet been deployed or tested against the live Cosmos DB resource. The query orders by Cosmos DB system timestamp `_ts`; confirm the container partition key and indexing policy in the target account.
