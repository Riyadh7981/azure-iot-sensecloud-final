# Scenario S10 — Gecko Terrarium

**Student:** Hossain Riyadh (호사인 리야드)  
**Student ID:** 2026512836

A pet shop keeps leopard geckos in warm, fairly dry terrariums.

## Assigned settings

| Setting | Value |
|---|---|
| Device ID | `s10-2026512836` |
| Scenario field in every telemetry message | `S10` |
| Sending interval | 30 seconds |
| Resource tag `course` | `cloud-final` |
| Resource tag `scenario` | `S10` |

## Derived metric: Humidex (no unit)

Cosmos DB field name: `humidex`.

Where:
- `T` = temperature in degrees Celsius.
- `RH` = relative humidity in percent.
- `e` = vapour pressure.
- Round the calculated Humidex to 2 decimal places before assigning its status.

```text
e = 6.112 × 10^(7.5 × T / (237.7 + T)) × RH / 100

humidex = T + 0.5555 × (e − 10)
```

## Status bands

Use the rounded Humidex value:

| Humidex | Status |
|---|---|
| Below 30 | COLD |
| 30 up to (not including) 42 | COMFORT |
| 42 or higher | HEAT STRESS |

## Required test vectors

| Temperature (°C) | Humidity (%) | Expected Humidex | Expected status | Email alert? |
|---:|---:|---:|---|---|
| 30 | 35 | 32.68 | COMFORT | No |
| 24 | 30 | 23.41 | COLD | No |

## Alerts

| Item | Requirement |
|---|---|
| Email alert rule | Humidity greater than 60% |
| Event Grid advanced filter | Field: `data.body.humidity`; operator: `NumberGreaterThan`; value: `60` |
| Email subject | `[S10] Terrarium ALERT: <temperature> C, <humidity> %` |
| Silent-device alert | Send an email when no telemetry is received for 10 minutes |

A humidity value equal to 60% does not satisfy the strict greater-than alert rule.

## Dashboard widget

Show three separate counters:
- COLD readings
- COMFORT readings
- HEAT STRESS readings

Each counter must count readings received since the dashboard page was opened (not an all-time total).

## Required cloud pipeline

```text
ESP32-S3 + DHT22
  → Azure IoT Hub
  → Azure Function: processTelemetry
  → Cosmos DB
  → HTTP API: getReadings + SignalR dashboard
```

The project also requires:
- Raw telemetry archive to Azure Blob Storage.
- Humidity alert through Event Grid and a Logic App email workflow.
- Silent-device detection and email after 10 minutes.

## Security

Never commit device keys, IoT Hub connection strings, Cosmos DB keys, Storage keys, SAS tokens, signed Logic App callback URLs (including `sig` values), passwords, or other credentials. Use placeholders in public documentation and keep real secrets in secure application settings.

## Implementation evidence status

This document records the assigned scenario requirements supplied on the scenario card. It is not proof that each cloud component has been deployed, connected, or tested. Add sanitized source/configuration files and deployment evidence separately.
