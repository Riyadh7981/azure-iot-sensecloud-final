# Deployment status

## Included in this repository package
- ESP32 firmware source (DHT22 on GPIO 15)
- Wokwi circuit diagram
- Wokwi library list
- Wokwi project reference

## Not included yet
- Azure Function source code
- Stream Analytics query/configuration export
- Cosmos DB schema/sample documents
- HTTP API source/configuration
- SignalR dashboard source
- Logic App workflow definition/export
- Final deployment and test screenshots

Do not add Azure secrets or signed trigger URLs to Git history. Use placeholders in examples and document how to configure secrets locally.

## S10 implementation added to repository
- Scenario S10 specification: `docs/SCENARIO_S10.md`.
- ESP32/Wokwi sketch now adds `deviceId`, `scenario`, temperature, humidity, Humidex, status, and a 30-second send interval.
- Static Web App dashboard source now includes Humidex display and page-session counters for COLD, COMFORT, and HEAT STRESS.
- Starter Python Function source is in `azure/functions/processTelemetry/` for IoT Hub-compatible Event Hub ingestion and Cosmos DB output.

## Important limitations
- These source changes are committed to GitHub but have not been deployed to Azure or end-to-end tested in this session.
- The Wokwi sketch still has placeholder HTTP workflow URLs and is not yet configured for direct IoT Hub device authentication. Do not add real signed URLs or keys to the repository.
- The dashboard API endpoint remains a placeholder. Its expected response is either one telemetry object, an array of telemetry objects, or an object with a `readings` array.
- The Event Grid humidity notification, 10-minute silent-device monitor, and any required extension feature still need implementation/connection evidence.

## Additional S10 source added
- `azure/functions/getReadings/`: HTTP API starter that queries recent S10 readings from Cosmos DB.
- `azure/functions/silentDeviceMonitor/`: timer-triggered monitor that checks for 10 minutes without telemetry and posts to a privately configured Logic App callback, with a 10-minute cooldown stored in Table Storage.
- `azure/functions/requirements.txt` and `host.json`: shared Python Function App dependencies/runtime configuration.
- `docs/COSMOS_DB_SCHEMA_S10.md`: telemetry document fields and dashboard response shape.
- `azure/logic-apps/S10-humidity-alert-event-grid.md`: scenario humidity filter and email subject specification.

## Remaining deployment/configuration tasks
- Configure and deploy the Python Function App with its application settings and compatible bindings.
- Confirm the Cosmos DB database, container, partition key, and credentials in secure settings.
- Connect the dashboard to the protected `getReadings` endpoint and configure CORS/authentication.
- Configure Event Grid delivery and the existing Gmail Logic App with the scenario filter and cooldown.
- Configure the silent-device monitor's private Logic App callback and Table Storage state.
- Configure a secure ESP32-to-IoT-Hub ingestion path. The current Wokwi sketch still uses private HTTP workflow endpoint placeholders, not direct IoT Hub authentication.
- Identify and implement the selected extension feature from the course brief; the exact list of permitted extensions is not present in the current repository context.
- Add sanitized deployment evidence and perform the required end-to-end checks before claiming completion.
