# Deployment status

Last repository update: 13 December 2026.

## Source files committed

- ESP32/Wokwi firmware and DHT22 circuit (GPIO 15; 30-second S10 telemetry interval).
- Official Scenario S10 specification and Humidex formula/status bands.
- Static Web App dashboard source with Humidex display, charts, humidity alert indicator, and three page-session status counters.
- Python Azure Functions starter:
  - `processTelemetry`: Event Hub trigger, S10 validation, Humidex/status calculation, Cosmos DB output.
  - `getReadings`: HTTP API for recent Cosmos DB readings, bounded result count, CORS preflight handling.
  - `silentDeviceMonitor`: timer-triggered 10-minute silent-device check with Table Storage cooldown.
- Shared Functions host configuration and Python dependencies.
- Cosmos DB schema proposal.
- S10 humidity-alert/Event Grid configuration notes.
- S10 Stream Analytics query template for archiving all S10 readings and sending humidity >60% events to the alert queue.
- Azure resource inventory, architecture map, deployment guide, and this status record.

## Azure resources previously observed

The owner previously shared Azure Portal information showing these resources:

- IoT Hub: `overobot-iot-hub79`
- Stream Analytics: `iot-telemetry-stream` (previously reported Running)
- Service Bus namespace: `overobot-alert-bus`, queue `iot-alerts`
- Storage account: `sts102026512836`
- Static Web App: `esp32-iot-dashboard-riyadh`
- Gmail Logic App: `overobot-gmail-alert`
- Other Logic Apps: `overobot-iot-alert-logicapp`, `esp32-dashboard-read`, and `esp32-dashboard-http`

These observations do not establish that all resources are currently running or correctly connected. Cosmos DB and the Function App deployment details have not been confirmed from the available portal evidence.

## Not yet verified / required before claiming completion

1. **IoT Hub ingestion:** The checked-in Wokwi sketch prints the S10 telemetry JSON but still has placeholder HTTP workflow endpoints. It does not yet authenticate and send device-to-cloud telemetry directly to IoT Hub.
2. **Stream Analytics:** The SQL file is a template. Confirm the job's actual input/output aliases and field schema, then paste/deploy the query and verify both outputs.
3. **Azure Functions:** The Python source has not been deployed to a confirmed Function App. Confirm runtime, hosting plan, extension bundle/bindings, app settings, and deployment package.
4. **Cosmos DB:** Confirm database/container names and partition key. The proposed output binding expects the partition key to match a field present in each document (suggested `/deviceId`).
5. **Dashboard API:** The dashboard endpoint remains a placeholder. The API Function uses Function-level authorization; do not expose its function key in public browser JavaScript. Put the key behind a server-side proxy or another protected gateway.
6. **Humidity email:** The S10 strict >60% rule is documented in the Stream Analytics query and Logic App notes. Confirm the queue/Event Grid/Logic App routing and the actual email action. Exactly 60% must not alert.
7. **Silent-device email:** Configure the monitor's private Logic App callback and Table Storage settings; verify the 10-minute silence threshold and cooldown.
8. **SignalR:** The course architecture mentions SignalR. The current dashboard source uses HTTP polling and is not yet a SignalR implementation. Confirm whether SignalR is mandatory for the assigned scenario and add it if required.
9. **Extension feature:** The exact extension choices in the course brief are not available in the current repository context. Identify the selected extension and add evidence.
10. **Evidence:** Add sanitized Azure screenshots/logs and complete end-to-end verification before describing the deployment as complete.

## Security

- Never commit Azure connection strings, keys, device SAS tokens, Function keys, signed Logic App callback URLs, passwords, connector credentials, or `.env` / `local.settings.json` files.
- Do not put a Function key or signed Logic App URL in public dashboard JavaScript.
- Regenerate signed callback URLs that may have been exposed in earlier source/archive material.
- Use Azure app settings or a secret store for credentials.

## Honest status

The repository now contains substantially more source and deployment documentation, but a Git commit is not proof of Azure deployment. No end-to-end success is claimed until the live resource configuration and telemetry path are verified.
