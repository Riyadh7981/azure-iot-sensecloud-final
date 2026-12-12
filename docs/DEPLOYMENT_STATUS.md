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
