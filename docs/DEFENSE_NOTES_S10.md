# S10 Project Defense Notes

## Project overview

This project models a gecko terrarium monitoring system. An ESP32-S3 and DHT22 sensor collect temperature and relative humidity at 30-second intervals. The cloud pipeline is designed to process telemetry, calculate Humidex, store readings, display recent values, archive telemetry, and alert when humidity is above the scenario threshold.

## Scenario-specific logic

Humidex is calculated as:

```text
e = 6.112 × 10^(7.5 × T / (237.7 + T)) × RH / 100
Humidex = T + 0.5555 × (e − 10)
```

The result is rounded to two decimal places before assigning a status:

- Below 30: COLD
- 30 to below 42: COMFORT
- 42 or above: HEAT STRESS

The humidity alert condition is strictly greater than 60%. A reading of exactly 60% must not alert.

## Pipeline explanation

1. **Device and sensor:** DHT22 measures temperature and humidity.
2. **IoT ingestion:** IoT Hub is the intended secure device-ingestion entry point.
3. **Stream processing:** Stream Analytics filters the S10 device, archives readings, and routes humidity readings above 60% to the alert queue.
4. **Processing and storage:** The Azure Function validates telemetry, calculates Humidex/status, and writes a document to Cosmos DB.
5. **Read API and dashboard:** An HTTP Function reads recent S10 records for the Static Web App dashboard.
6. **Alerts:** The alert workflow sends an email for humidity above 60%; a timer-based monitor checks for a 10-minute telemetry gap.

## Important honesty point for the defense

Explain only the stages that are actually configured and demonstrated in Azure. The GitHub repository currently contains source templates and setup documentation. The firmware endpoint placeholders do not constitute a working IoT Hub connection. Do not say the complete pipeline is live unless you can show a message passing through the actual Azure resources.

## Likely questions and concise answers

**Why use Humidex?**  
It combines temperature and humidity into a single derived indicator, making the scenario's comfort/stress classification easy to display.

**Why round to two decimal places?**  
The scenario card explicitly requires two decimal places, and status is assigned using the rounded result.

**Why is the alert condition `humidity > 60`?**  
The scenario specifies strictly greater than 60%; therefore, exactly 60% is excluded.

**Why use Cosmos DB?**  
It stores individual telemetry documents in a JSON-friendly format and supports queries for the dashboard.

**How is a silent device detected?**  
A timer-triggered Function periodically checks the latest received timestamp. If the latest reading is at least ten minutes old, it can call the configured alert workflow.

**What is the main security consideration?**  
Credentials and signed callback URLs must remain server-side in application settings or Key Vault, never in public GitHub files or browser JavaScript.

## Demonstration order

1. Show the S10 scenario card and device ID.
2. Show the repository architecture and source folders.
3. Show the sensor telemetry format and 30-second interval.
4. Demonstrate the two official Humidex test vectors.
5. Show the Stream Analytics query and strict humidity threshold.
6. Show Cosmos DB documents and the dashboard only if the live deployment is available.
7. Show the alert email and silent-device alert only if they have been triggered and verified.
8. State any incomplete integration honestly and describe the next deployment step.
