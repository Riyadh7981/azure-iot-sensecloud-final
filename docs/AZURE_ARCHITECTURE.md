# Azure Architecture and Resource Map

This document separates Azure resources observed in the user's Azure Portal list from components in the intended course architecture. It does not claim that every planned component has been deployed or connected end-to-end.

## 1. Intended telemetry flow

```text
Wokwi ESP32-S3 + DHT22
        |
        v
Azure IoT Hub
        |
        v
Azure Functions / processing layer
        |
        +---------------------> Cosmos DB (planned/needs source confirmation)
        |
        v
Stream Analytics
        |
        +---------------------> Service Bus alert queue
        |
        +---------------------> Blob Storage archive (storage account mapping to confirm)
        |
        v
Dashboard/API and alert workflows
        |
        +---------------------> Static Web App dashboard
        |
        +---------------------> Gmail notification via Logic App
```

The diagram is a high-level project map. Exact routing, triggers, outputs, and deployed integration points must be confirmed from sanitized exports or source files.

## 2. Azure resources observed in the Portal

| Resource | Observed type | Intended/known role |
|---|---|---|
| `overobot-iot-hub79` | IoT Hub | Device telemetry ingestion; device details pending. |
| `iot-telemetry-stream` | Stream Analytics job | Stream processing; previously observed as Running. |
| `overobot-alert-bus` | Service Bus namespace | Alert messaging; queue name previously recorded as `iot-alerts`. |
| `sts102026512836` | Storage account | Possible telemetry archive; mapping and container need confirmation. |
| `esp32-iot-dashboard-riyadh` | Static Web App | Hosts the dashboard; deployment source was GitHub branch `main`. |
| `overobot-gmail-alert` | Logic App | Gmail alert workflow; HTTP request trigger, condition, and Send email (V2) action in the True branch were observed. |
| `overobot-iot-alert-logicapp` | Logic App | Separate workflow; overview previously showed Enabled, 1 trigger, and 0 actions. |
| `esp32-dashboard-read` | Logic App | Dashboard-related workflow; definition not yet inspected. |
| `esp32-dashboard-http` | Logic App | Dashboard-related workflow; definition not yet inspected. |

## 3. Known implementation notes

- Wokwi project: https://wokwi.com/projects/482862226559068161
- The Stream Analytics job was previously reported as Running.
- Its input was previously identified as IoT Hub `overobot-iot-hub79`.
- Its outputs were previously identified as Service Bus queue `iot-alerts` and Storage archive `telemetry-archive`.
- The Static Web App resource is `esp32-iot-dashboard-riyadh`.
- A sanitized dashboard HTML copy is stored under `azure/static-web-app/`. Its API endpoint is a placeholder, not a live credential-bearing URL.
- Gmail alert workflow is `overobot-gmail-alert`; do not confuse it with `overobot-iot-alert-logicapp`.

## 4. Items to add from the project ZIP later

- Azure Function source and dependency files, if used.
- Stream Analytics query and sanitized job configuration.
- Cosmos DB schema or sample documents, if used.
- Dashboard/API/SignalR source and deployment configuration.
- Sanitized Logic App workflow definitions for all relevant workflows.
- Infrastructure/deployment scripts and non-secret configuration examples.

## 5. Security rules

Do not commit:
- Azure connection strings, access keys, SAS tokens, or device keys.
- Signed Logic App callback URLs, including their `sig` parameter.
- API tokens, passwords, Gmail credentials, or private certificates.
- `.env`, `local.settings.json`, or any file containing secrets.

Use placeholders in public examples. Keep credentials in Azure app settings or a secure secret store.
