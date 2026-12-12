# Azure IoT SenseCloud Final Project

An ESP32-S3/DHT22 telemetry prototype using Wokwi and Azure-hosted HTTP workflows.

## Repository contents

- `firmware/wokwi/sketch.ino` — ESP32 firmware that reads DHT22 temperature and humidity and posts telemetry as JSON.
- `firmware/wokwi/diagram.json` — Wokwi circuit layout.
- `firmware/wokwi/libraries.txt` — Wokwi library dependencies.
- `firmware/wokwi/wokwi-project.txt` — Wokwi project link.
- `docs/DEPLOYMENT_STATUS.md` — scope and deployment notes.

## Architecture (prototype)

ESP32 + DHT22 → HTTPS-triggered Azure Logic App workflow(s) → downstream processing/notification.

The wider course architecture also includes Azure IoT Hub, Azure Functions, Cosmos DB, Stream Analytics, an HTTP API, SignalR dashboard, and alerting. Those service source files/configuration exports are not included in this repository yet; see `docs/DEPLOYMENT_STATUS.md`.

## Run in Wokwi

1. Open the project link in `firmware/wokwi/wokwi-project.txt`.
2. Install the libraries listed in `firmware/wokwi/libraries.txt` if prompted.
3. Configure the Wi-Fi and endpoint settings in `sketch.ino` for your own test environment.
4. Do not commit real signed Logic App trigger URLs, connection strings, keys, or credentials. Use placeholders in source control and store secrets in local/private configuration.

## Telemetry payload

The firmware sends a JSON object containing temperature and humidity readings. See `firmware/wokwi/sketch.ino` for the exact field names and posting interval.

## Security

Any signed endpoint URLs previously included in shared source/archive material should be regenerated in Azure before reuse. Never publish SAS tokens, signed trigger URLs, API keys, connection strings, or personal credentials.

## Current status

This repository currently documents and contains the Wokwi/ESP32 firmware portion only. Add the Azure Function app, Stream Analytics query, Cosmos DB/API/SignalR dashboard code, Logic App workflow exports (without secrets), and evidence screenshots to make the repository a complete project hand-in.

## Azure resource documentation

- `azure/RESOURCE_INVENTORY.md` — Azure resources observed in the Portal.
- `docs/AZURE_ARCHITECTURE.md` — high-level architecture and resource map, distinguishing observed resources from components still requiring source/configuration confirmation.
- `docs/SCENARIO_S10.md` — assigned Gecko Terrarium scenario, device ID, Humidex formula/status bands, alert rule, dashboard widget, and reference test vectors.
- `azure/functions/processTelemetry/` — starter Python Azure Function for S10 validation, Humidex calculation, status classification, and Cosmos DB output.
- `azure/functions/getReadings/` — HTTP API starter for recent S10 Cosmos DB readings.
- `azure/functions/silentDeviceMonitor/` — timer-triggered 10-minute silent-device monitor with alert cooldown.
- `docs/COSMOS_DB_SCHEMA_S10.md` — proposed S10 Cosmos DB document model.
- `azure/logic-apps/S10-humidity-alert-event-grid.md` — Event Grid humidity-alert configuration notes.
- `azure/static-web-app/` — sanitized dashboard source copy and setup notes.
- `azure/logic-apps/` — notes about the observed Logic App workflows.

The Azure architecture document is a project map, not proof that every planned service is connected end-to-end. Add sanitized source/configuration exports and deployment evidence as they become available.

