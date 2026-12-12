# Azure Functions — S10

Function source folders:
- `processTelemetry/`: Event Hub-compatible ingestion, S10 validation, Humidex/status calculation, Cosmos DB output.
- `getReadings/`: HTTP API for recent S10 readings.
- `silentDeviceMonitor/`: 10-minute silent-device detection and notification with a 10-minute cooldown.

All functions use the Python v1 programming model (per-function `function.json`). Deploy these folders as one Function App only after reviewing the binding/runtime compatibility and configuring all required settings securely.

The shared root `requirements.txt` contains dependencies used by all functions. No live Azure settings or secrets belong in this repository.
