# processTelemetry — Scenario S10

Python Azure Functions v1-style Event Hub trigger sample for the S10 telemetry processing stage.

## What it does

1. Reads batches of messages from the IoT Hub built-in Event Hubs-compatible endpoint.
2. Accepts only device ID `s10-2026512836` with scenario `S10`.
3. Validates temperature and relative humidity.
4. Calculates Humidex using the assigned scenario formula and rounds to two decimals.
5. Assigns `COLD`, `COMFORT`, or `HEAT STRESS`.
6. Writes normalized telemetry documents to the configured Cosmos DB container.
7. Marks `humidityAlert: true` when humidity is strictly greater than 60%.

## Required Function App settings

Configure these in Azure Function App → Configuration → Application settings. Do not place actual values in source control.

- `IOT_HUB_EVENTHUB_NAME`: IoT Hub built-in Event Hubs-compatible endpoint name.
- `IOT_HUB_EVENTHUB_CONNECTION`: connection setting for the IoT Hub built-in endpoint, with required listen permission.
- `COSMOS_DATABASE_NAME`: target Cosmos DB database name.
- `COSMOS_CONTAINER_NAME`: target container name.
- `COSMOS_DB_CONNECTION`: Cosmos DB connection setting supported by the Functions Cosmos DB output binding.
- Standard Function App settings such as `AzureWebJobsStorage` and `FUNCTIONS_WORKER_RUNTIME=python` must also be configured.

## Important deployment notes

- Install the Python dependencies from `requirements.txt` and deploy this function folder as part of a compatible Azure Functions Python app.
- Confirm the Event Hub-compatible endpoint name and connection setting in the IoT Hub before deployment.
- Create the Cosmos DB database and container before deploying; this sample sets `createIfNotExists` to false.
- Confirm the Functions runtime/binding extension versions in the target Function App. Binding configuration can differ across runtime generations.
- This is starter source code, not evidence of a deployed or tested Function App.
- This sample only normalizes/stores telemetry and logs the humidity threshold. The separate Event Grid/Logic App alert workflow and 10-minute silent-device monitor still need to be connected and verified.

## Security

Never commit real connection strings, keys, SAS tokens, or secrets. Use Azure Function App application settings or a secure secret store.
