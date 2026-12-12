# S10 Azure Deployment Guide

This guide records the deployment order for the Gecko Terrarium (S10) project. Source code in this repository is not proof that the Azure resources have been deployed or that an end-to-end test has passed.

## 1. Required Azure resources

Use the existing resources where appropriate:

- IoT Hub: `overobot-iot-hub79`
- Resource group: `overobot`
- Region: Korea Central
- Stream Analytics job: `iot-telemetry-stream`
- Service Bus queue: `iot-alerts`
- Blob container: `telemetry-archive`
- Gmail notification workflow: `overobot-gmail-alert`
- Static Web App: `esp32-iot-dashboard-riyadh`

Confirm the actual database, container, Function App, and Event Hub-compatible endpoint names in the Azure portal before configuring settings. Do not assume a resource exists merely because it is listed in this guide.

## 2. Cosmos DB

Create or select a database and container for S10 telemetry. The container must accept documents containing:

- `id` (unique string)
- `deviceId` = `s10-2026512836`
- `scenario` = `S10`
- `temperature`, `humidity`, `humidex`
- `status`
- `timestamp`
- `receivedAt`
- `humidityAlert`

The current function output binding writes documents containing `deviceId`. If the container partition key is `/deviceId`, that matches the document shape. If the existing container uses another partition key, update the binding/document design before deployment; do not recreate or alter a production container blindly.

## 3. Deploy the Functions

Deploy the contents of `azure/functions` as one Python Azure Functions application using the Functions runtime and Python version supported by the selected hosting plan.

Configure application settings privately in Function App > Settings > Environment variables:

| Setting | Purpose |
|---|---|
| `IOT_HUB_EVENTHUB_NAME` | IoT Hub built-in Event Hubs-compatible endpoint name |
| `IOT_HUB_EVENTHUB_CONNECTION` | Event Hubs-compatible endpoint connection string with Listen permission |
| `COSMOS_DB_CONNECTION` | Cosmos DB connection string for the output binding |
| `COSMOS_ENDPOINT` | Cosmos DB account endpoint for SDK queries |
| `COSMOS_KEY` | Cosmos DB key for SDK queries |
| `COSMOS_DATABASE_NAME` | Actual database name |
| `COSMOS_CONTAINER_NAME` | Actual container name |
| `AzureWebJobsStorage` | Storage connection used by the Functions host and timer monitor |
| `SILENT_DEVICE_ALERT_URL` | Private HTTPS request-trigger URL for the silent-device email workflow |
| `DASHBOARD_CORS_ORIGIN` | Exact Static Web App origin, e.g. `https://<your-site>.azurestaticapps.net` |

Never put these values in GitHub, browser JavaScript, screenshots, or chat messages. Prefer managed identity and least-privilege role assignments where the hosting configuration supports them.

## 4. Telemetry ingestion path

The intended processing path is:

1. ESP32/Wokwi produces JSON telemetry for device `s10-2026512836` and scenario `S10`.
2. Telemetry must be delivered to the IoT Hub device-to-cloud endpoint.
3. The Function App Event Hub trigger reads the IoT Hub built-in endpoint.
4. `processTelemetry` validates the device/scenario, calculates Humidex and status, and writes a Cosmos DB document.
5. `getReadings` serves recent Cosmos DB records to the dashboard.

The checked-in Wokwi sketch deliberately contains endpoint placeholders. It prints the telemetry JSON but does not yet authenticate to the IoT Hub. A private device identity/SAS token or another approved secure ingestion mechanism must be configured before claiming that the Wokwi-to-IoT-Hub path is operational. Never commit a device connection string or SAS token.

## 5. Dashboard API security

The Static Web App must call the deployed `getReadings` HTTP endpoint. The current API function uses Function-level authorization. Do not put its function key in public `index.html`; anyone can inspect browser JavaScript.

Use a server-side proxy/backend integration or another authenticated gateway to keep the function key on the server. Configure `DASHBOARD_CORS_ORIGIN` to the exact deployed site origin rather than `*` for production. Update `API_URL` only in the deployment environment or a private, untracked configuration—not with a secret-bearing URL committed to this public repository.

## 6. Humidity email alert

The S10 rule is strictly humidity > 60%. Exactly 60% must not alert.

- Configure the event route/subscription and Logic App request schema using the actual event payload.
- Ensure the condition evaluates the numeric humidity field using a strict greater-than comparison.
- Email subject format: `[S10] Terrarium ALERT: <temperature> C, <humidity> %`.
- The current Gmail Logic App resource is documented separately in `azure/logic-apps/overobot-gmail-alert.md`.
- The exact Event Grid subscription and payload mapping must be verified in Azure; a code/documentation entry alone does not create that subscription.

## 7. Silent-device alert

`silentDeviceMonitor` checks the most recent S10 Cosmos DB record every minute. It requires Azure Table Storage and a private `SILENT_DEVICE_ALERT_URL` callback. It uses a 10-minute cooldown to avoid repeated emails. Configure and verify the request-trigger workflow separately.

## 8. Dashboard behavior

The dashboard polls the API every five seconds and maintains three counters for unique readings received during the current page session:

- COLD: Humidex < 30
- COMFORT: 30 ≤ Humidex < 42
- HEAT STRESS: Humidex ≥ 42

Counters reset when the page is refreshed or reopened.

## 9. Final evidence checklist

Before the defense, collect sanitized screenshots/logs showing:

- IoT Hub device and telemetry ingestion
- Function App deployment and successful invocation
- Cosmos DB documents with Humidex/status
- Dashboard connected to the protected API
- Humidity > 60% email, and no email at exactly 60%
- Silent-device email after 10 minutes without telemetry
- Stream Analytics outputs and the selected extension feature

Do not include connection strings, SAS tokens, Function keys, signed Logic App URLs, passwords, or personal email credentials in evidence or the public repository.
