# Azure IoT SenseCloud Final Project — Scenario S10

An ESP32-S3/DHT22 Gecko Terrarium monitoring project using Wokwi and Microsoft Azure.

## Scenario S10

- Device ID: `s10-2026512836`
- Scenario: `S10`
- Telemetry interval: 30 seconds
- Derived metric: Humidex (rounded to two decimal places)
- Status bands: COLD (<30), COMFORT (30 to <42), HEAT STRESS (≥42)
- Humidity alert: strictly greater than 60%
- Silent-device alert: no telemetry for 10 minutes

See [Scenario S10](docs/SCENARIO_S10.md) for the assigned formula, thresholds, and test vectors.

## Repository contents

- `firmware/wokwi/` — ESP32/DHT22 Wokwi firmware, circuit, dependencies, and project link.
- `azure/functions/processTelemetry/` — Event Hub-triggered telemetry validation, Humidex calculation, status classification, and Cosmos DB output.
- `azure/functions/getReadings/` — HTTP API starter for recent S10 Cosmos DB readings.
- `azure/functions/silentDeviceMonitor/` — timer-triggered 10-minute silent-device monitor with alert cooldown.
- `azure/stream-analytics/S10-query.sql` — Stream Analytics query template to archive S10 readings and route humidity strictly above 60% to the alert queue.
- `azure/static-web-app/` — sanitized S10 dashboard with session counters and charts.
- `azure/logic-apps/` — Logic App resource notes and S10 humidity-alert configuration.
- `docs/SCENARIO_S10.md` — assigned scenario requirements.
- `docs/AZURE_ARCHITECTURE.md` — high-level architecture and resource map.
- `docs/COSMOS_DB_SCHEMA_S10.md` — proposed Cosmos DB document model.
- `docs/DEPLOYMENT_GUIDE_S10.md` — ordered Azure deployment and security guide.
- `docs/DEPLOYMENT_STATUS.md` — current implementation and deployment status.

## Intended architecture

ESP32-S3 + DHT22 → Azure IoT Hub → Azure Functions → Cosmos DB → HTTP API → Static Web App dashboard.

Azure Stream Analytics, Service Bus, Blob Storage, and Logic Apps support stream processing, telemetry archiving, and alerts. The exact resource wiring must be verified in the Azure Portal.

## Run in Wokwi

1. Open the project link in `firmware/wokwi/wokwi-project.txt`.
2. Install the libraries listed in `firmware/wokwi/libraries.txt` if prompted.
3. Run the simulation and inspect the serial monitor for the S10 JSON telemetry.
4. Configure a private, secure IoT Hub ingestion method before expecting telemetry to reach Azure.

The checked-in firmware deliberately contains endpoint placeholders. It does not contain a device SAS token, IoT Hub connection string, or signed Logic App URL. Do not commit credentials to this public repository.

## Deployment and verification status

The repository contains source code and deployment documentation for the listed components. This does **not** mean all Azure components have been deployed, connected, or tested end-to-end. Consult [Deployment Status](docs/DEPLOYMENT_STATUS.md) and [Deployment Guide](docs/DEPLOYMENT_GUIDE_S10.md) before configuring Azure.

## Security

- Never commit connection strings, SAS tokens, Function keys, signed Logic App URLs, passwords, or `.env` files.
- Do not place a Function key in public dashboard JavaScript.
- Regenerate any signed endpoint URL that may have been exposed in an earlier archive or source file.
- Keep Azure credentials in Function App settings or another approved secret store.

## Live project links

- **Live Wokwi ESP32 simulation:** https://wokwi.com/projects/482862226559068161
- **Live Azure dashboard:** Pending confirmation of the Static Web App's default hostname. The Azure resource name alone does not reveal its public URL, so no URL is guessed here.
- **Dashboard source in this repository:** [azure/static-web-app/index.html](azure/static-web-app/index.html)

> Note: The Wokwi simulation link opens the live simulator project. The checked-in firmware still uses private endpoint placeholders, so a running simulation does not by itself prove that telemetry is reaching Azure. The dashboard's public URL should be added after copying the exact URL from Azure Portal → Static Web App → Overview → URL.

## Final submission and defense

- [Final submission and Azure verification checklist](docs/FINAL_SUBMISSION_CHECKLIST.md)
- [S10 project defense notes and likely questions](docs/DEFENSE_NOTES_S10.md)
