# Cosmos DB Data Model — Scenario S10

## Suggested database/container

Use the database and container names already present in the Azure deployment, and set them as Function App settings. Do not create duplicate resources just to match these example names.

- Database setting: `COSMOS_DATABASE_NAME`
- Container setting: `COSMOS_CONTAINER_NAME`
- Partition key recommendation: `/deviceId` (confirm before changing an existing container)

## Telemetry document

Example only; no live data or credentials:

```json
{
  "id": "generated-unique-id",
  "deviceId": "s10-2026512836",
  "scenario": "S10",
  "temperature": 30.0,
  "humidity": 35.0,
  "humidex": 32.68,
  "status": "COMFORT",
  "timestamp": "device timestamp or uptime",
  "receivedAt": "2026-12-13T00:00:00+00:00",
  "humidityAlert": false
}
```

## Field definitions

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Unique document identifier |
| `deviceId` | string | Assigned S10 device ID |
| `scenario` | string | Always `S10` |
| `temperature` | number | Temperature in °C |
| `humidity` | number | Relative humidity in % |
| `humidex` | number | Calculated Humidex, rounded to 2 decimals; no unit |
| `status` | string | `COLD`, `COMFORT`, or `HEAT STRESS` |
| `timestamp` | string/number | Device-provided timestamp |
| `receivedAt` | ISO 8601 string | Server receive time used by silent-device monitoring |
| `humidityAlert` | boolean | True only when humidity is strictly greater than 60% |

## Dashboard query

The `getReadings` HTTP Function returns up to 50 recent records by default (maximum 200), filtered to the S10 device. It returns the response as:

```json
{
  "scenario": "S10",
  "deviceId": "s10-2026512836",
  "readings": []
}
```

## Important

- Ensure the Cosmos container partition key matches the existing database configuration.
- The Functions source assumes the stored `receivedAt` field is an ISO 8601 timestamp.
- Do not store keys or connection strings in sample documents or GitHub.
