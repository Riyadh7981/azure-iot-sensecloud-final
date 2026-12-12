# Scenario S10 — Gecko Terrarium

Student: Hossain Riyadh  
Student ID: 2026512836  
Device ID: `s10-2026512836`  
Scenario code: `S10`

## Device telemetry

- Device: ESP32-S3 with DHT22 temperature/humidity sensor.
- Reporting interval: 30 seconds.
- Every telemetry message must include scenario `S10`.
- Required tags: `course=cloud-final`, `scenario=S10`.

## Derived metric: Humidex

Calculate vapor pressure:

```text
e = 6.112 × 10^(7.5 × T / (237.7 + T)) × RH / 100
```

Then calculate:

```text
humidex = T + 0.5555 × (e - 10)
```

- Round the derived metric to 2 decimal places.
- Store it in Cosmos DB using the field name `humidex`.

Where:
- `T` is temperature in degrees Celsius.
- `RH` is relative humidity as a percentage.
- `e` is vapor pressure.

## Humidex status bands

| Humidex | Status |
|---:|---|
| Less than 30 | COLD |
| 30 to less than 42 | COMFORT |
| 42 or higher | HEAT STRESS |

## Required alert rule

- Trigger an alert when humidity is greater than 60%.
- Event Grid advanced filter: `data.body.humidity` with operator `NumberGreaterThan` and value `60`.
- Email subject format: `[S10] Terrarium ALERT: <temperature> C, <humidity> %`.
- Apply a 10-minute silent period to avoid repeated notifications.
- The project brief also requires a silent-device email if the device has not reported for 10 minutes.

## Dashboard widget

Show counters for each Humidex status (COLD, COMFORT, HEAT STRESS). The counters represent readings received since the dashboard page was opened.

## Scenario reference test vectors

| Temperature (°C) | Humidity (%) | Expected Humidex | Expected status |
|---:|---:|---:|---|
| 30 | 35 | 32.68 | COMFORT |
| 24 | 30 | 23.41 | COLD |

These vectors are reference values for implementation and explanation.

## Required cloud pipeline

```text
ESP32-S3 + DHT22
  → Azure IoT Hub
  → Azure Function: processTelemetry
  → Cosmos DB
  → HTTP API: getReadings + SignalR dashboard
```

Additional required paths:
- Raw telemetry archive to Azure Blob Storage.
- Event Grid humidity alert → Logic App email.
- Silent-device detection and email after 10 minutes.

## Implementation evidence

This file records the assigned scenario requirements. It is not, by itself, evidence that every cloud component has been deployed, connected, or tested. Add sanitized implementation files and screenshots/run evidence separately.

## Security

Do not commit device keys, IoT Hub connection strings, Cosmos DB keys, Storage keys, SAS tokens, signed Logic App URLs, passwords, or other credentials. Use placeholders in public documentation and keep real secrets in secure application settings.
