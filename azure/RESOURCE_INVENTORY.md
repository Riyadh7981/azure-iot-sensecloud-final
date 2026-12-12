# Azure Resource Inventory

This inventory records Azure resources visible in the Azure Portal resource list on 13 December 2026. Only names and properties explicitly visible in the supplied list are recorded. Runtime configuration, keys, connection strings, endpoint URLs, and secrets are intentionally excluded.

| Resource name | Azure resource type | Region shown | Resource group shown | Notes |
|---|---|---|---|---|
| `overobot-iot-alert-logicapp` | Logic App | Korea Central | `overobot` | Separate workflow; previously observed as Enabled with 1 trigger and 0 actions. |
| `esp32-iot-dashboard-riyadh` | Static Web App | East Asia | `esp32-iot-rg` | Dashboard hosting resource. |
| `iot-telemetry-stream` | Stream Analytics job | Korea Central | `overobot` | Telemetry stream processing. |
| `overobot-gmail-alert` | Logic App | Korea Central | `overobot` | Gmail alert workflow; previously inspected as HTTP request trigger, condition, and Send email (V2) in the True branch. |
| `esp32-dashboard-read` | Logic App | Korea Central | `esp32-iot-rg` | Dashboard-related Logic App; configuration not yet documented. |
| `esp32-dashboard-http` | Logic App | Korea Central | `esp32-iot-rg` | Dashboard-related Logic App; configuration not yet documented. |
| `sts102026512836` | Storage account | Not recorded | `rg-s10-2026512836` | Confirm purpose and whether it is the archive storage account. |
| `overobot-alert-bus` | Service Bus namespace | Korea Central | `overobot` | Alert messaging resource. |
| `overobot-iot-hub79` | IoT Hub | Not recorded | Not recorded | The resource name was visible; remaining details need confirmation. |

## Verification still needed

- Confirm the IoT Hub resource group, region, device identities, and device connection status.
- Confirm the Storage account's role, containers, and whether it stores the telemetry archive.
- Inspect the definitions and run histories of `esp32-dashboard-read` and `esp32-dashboard-http`.
- Record deployment and runtime evidence for the Static Web App and Stream Analytics job.
- Add sanitized source/configuration files after reviewing the project ZIP.

## Security

Never commit Azure connection strings, access keys, SAS tokens, signed Logic App callback URLs (including `sig` values), passwords, API tokens, `.env` files, or `local.settings.json`. Keep secrets in Azure-managed settings or another secure secret store.
