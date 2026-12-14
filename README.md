# Cloud Computing Final Project – SenseCloud
## Scenario S10: Gecko Terrarium

## Student Information

| Field | Details |
|---|---|
| Student Name | Hossain Riyadh |
| Student ID | 2026512836 |
| Course | Cloud Computing |
| Major | Global IT Engineering |
| Scenario | S10 – Gecko Terrarium |
| Device ID | s10-2026512836 |
| Sending Interval | 30 seconds |
| Azure Subscription | Azure for Students |
| Main Azure Region | Korea Central |

---

## 1. Project Overview

SenseCloud is an IoT-based environmental monitoring project designed for a gecko terrarium. An ESP32-S3 with a DHT22 sensor is used to collect temperature and relative-humidity readings. The project includes Wokwi simulation firmware, Azure-oriented telemetry processing components, a web dashboard, data-storage integration templates, and alert workflow documentation.

The project is designed to calculate a Humidex value from temperature and humidity, classify the terrarium condition, store telemetry, display recent readings, archive incoming data, and support alerts when the scenario's humidity threshold is exceeded or the device becomes silent.

This repository contains the project source code, Azure configuration templates, deployment guidance, and scenario documentation. Components that still require Azure configuration or end-to-end verification are identified separately; the presence of source files does not mean that every cloud connection is already live.

## 2. Architecture

### A. Intended IoT Telemetry Pipeline

ESP32-S3 + DHT22
↓
Wokwi Simulation
↓
Azure IoT Hub
↓
Azure Stream Analytics / Azure Functions
↓
Cosmos DB and Blob Storage
↓
HTTP API
↓
Azure Static Web App Dashboard

### B. Alert Processing

Azure IoT Hub / Stream Processing
↓
Service Bus or Event Grid
↓
Azure Logic App
↓
Email Notification

A timer-triggered Azure Function is also included as a template for checking whether telemetry has stopped for at least ten minutes.

### Implementation Status

| Component | Repository status |
|---|---|
| ESP32-S3 and DHT22 Wokwi firmware | Source and circuit files included |
| S10 telemetry fields and 30-second interval | Implemented in firmware source |
| Humidex calculation and status classification | Implemented in Function source and tests |
| Azure IoT Hub | Existing resource identified; device ingestion needs end-to-end verification |
| Azure Stream Analytics | Existing job identified; query aliases and outputs need verification |
| Service Bus and Blob Storage | Existing resources identified; complete routing needs verification |
| Azure Functions | Source templates included; deployment and bindings need verification |
| Cosmos DB | Data model and Function integration template included; actual database/container settings need verification |
| HTTP readings API | Function source included; deployment and secure access need verification |
| Static Web App dashboard | Dashboard source and live site URL included; live API data connection needs verification |
| Logic App email alert | Existing Logic App resource identified; exact trigger/filter mapping needs verification |
| Silent-device monitor | Timer Function source included; deployment and alert workflow need verification |
| Azure SignalR | Not confirmed as implemented |
| Course-approved extension | Must be checked against the course brief and demonstrated before claiming completion |

## 3. Azure Resource Inventory

The following Azure resources were identified during project setup. Their names and existence do not by themselves confirm that every input, output, trigger, or connection is correctly configured.

| Resource | Name | Purpose |
|---|---|---|
| Resource Group | overobot | Main project resource group |
| IoT Hub | overobot-iot-hub79 | Intended IoT telemetry ingestion |
| Stream Analytics Job | iot-telemetry-stream | Stream processing and routing |
| Service Bus Namespace | overobot-alert-bus | Alert-message transport |
| Service Bus Queue | iot-alerts | Intended humidity-alert queue |
| Logic App | overobot-gmail-alert | Email alert workflow |
| Logic App | overobot-iot-alert-logicapp | Additional alert workflow resource |
| Static Web App | esp32-iot-dashboard-riyadh | Web dashboard hosting |
| Storage Account | sts102026512836 | Storage resource identified for the scenario |
| Blob Container | telemetry-archive | Intended telemetry archive |

The Static Web App is hosted in the Azure region shown in its resource configuration. The main IoT resources were identified in Korea Central. Confirm current resource settings in Azure Portal before the demonstration.

## 4. Telemetry Configuration

| Property | Value |
|---|---|
| Device ID | s10-2026512836 |
| Scenario | S10 |
| Sensor | DHT22 |
| Temperature unit | Celsius |
| Humidity unit | Percentage (%) |
| Sending interval | 30 seconds |
| Microcontroller | ESP32-S3 |
| Simulation platform | Wokwi |

The telemetry JSON is designed to include:

```json
{
  "deviceId": "s10-2026512836",
  "scenario": "S10",
  "temperature": 30.0,
  "humidity": 35.0,
  "timestamp": "2026-12-13T12:00:00Z"
}
```

The processing Function validates the device and scenario fields, calculates Humidex, assigns a status, and prepares a Cosmos DB document. The checked-in Wokwi firmware currently contains endpoint placeholders. It is not yet an authenticated, verified direct sender to the Azure IoT Hub.

## 5. Derived Metric: Humidex

The project calculates Humidex using the scenario-specific formula:

```text
e = 6.112 × 10^(7.5 × T / (237.7 + T)) × RH / 100
Humidex = T + 0.5555 × (e − 10)
```

Where:
- T = Temperature in degrees Celsius
- RH = Relative humidity in percentage
- e = Water vapour pressure

The Humidex result is rounded to two decimal places before assigning the status.

### Status Classification

| Humidex value | Status |
|---|---|
| Below 30 | COLD |
| 30 to below 42 | COMFORT |
| 42 or above | HEAT STRESS |

### Scenario Test Vectors

| Temperature | Humidity | Expected Humidex | Expected Status |
|---:|---:|---:|---|
| 30°C | 35% | 32.68 | COMFORT |
| 24°C | 30% | 23.41 | COLD |

Automated test source for these scenario vectors and boundary checks is included in `azure/functions/tests/test_humidex.py`. The tests should be run in the deployment environment before reporting them as passed.

## 6. Dashboard Features

The Static Web App source is located in `azure/static-web-app/`.

The dashboard interface is designed to provide:
- Current temperature and humidity readings
- Calculated Humidex and terrarium status
- Alert-state display
- Recent telemetry visualization
- Temperature and humidity charts
- Session counters for COLD, COMFORT, and HEAT STRESS readings
- Periodic API polling for updated readings

The dashboard source currently uses an API endpoint placeholder. The public dashboard website is available at the live link below, but actual telemetry display depends on a correctly deployed and connected API.

## 7. Alert Configuration

### A. High-Humidity Alert

The S10 scenario requires an alert only when humidity is strictly greater than 60%.

| Humidity | Expected behavior |
|---:|---|
| 60.00% | No alert |
| 60.01% | Alert condition is true |
| Above 60% | Alert condition is true |

The documented Event Grid advanced filter uses the `NumberGreaterThan` operator on `data.body.humidity` with a threshold of `60`.

The intended email subject format is:

```text
[S10] Terrarium ALERT: <temperature> C, <humidity> %
```

The actual Event Grid subscription, payload mapping, Logic App trigger, and received email must be checked in Azure Run History before claiming the alert workflow is fully verified.

### B. Silent-Device Alert

The repository includes a timer-triggered Function template that checks the most recent Cosmos DB telemetry timestamp. It is designed to send an alert when no telemetry has been received for ten minutes and to use a cooldown to avoid repeated notifications.

Deployment settings and the private alert endpoint must be configured before this feature can operate.

## 8. Repository Structure

```text
azure-iot-sensecloud-final/
│
├── firmware/
│   └── wokwi/
│       ├── sketch.ino
│       ├── diagram.json
│       ├── libraries.txt
│       └── wokwi-project.txt
│
├── azure/
│   ├── functions/
│   │   ├── processTelemetry/
│   │   ├── getReadings/
│   │   ├── silentDeviceMonitor/
│   │   ├── host.json
│   │   └── requirements.txt
│   │
│   ├── logic-apps/
│   ├── static-web-app/
│   └── stream-analytics/
│       └── S10-query.sql
│
├── docs/
│   ├── SCENARIO_S10.md
│   ├── AZURE_ARCHITECTURE.md
│   ├── COSMOS_DB_SCHEMA_S10.md
│   ├── DEPLOYMENT_GUIDE_S10.md
│   └── DEPLOYMENT_STATUS.md
│
├── README.md
└── .gitignore
```

### Main Source Directories

- `firmware/wokwi/` — ESP32-S3/DHT22 firmware, circuit definition, libraries, and Wokwi project reference.
- `azure/functions/processTelemetry/` — telemetry validation, Humidex calculation, status classification, and Cosmos DB output template.
- `azure/functions/getReadings/` — HTTP API source for retrieving recent S10 readings.
- `azure/functions/silentDeviceMonitor/` — timer-triggered silent-device monitoring template.
- `azure/stream-analytics/` — Stream Analytics SQL query template for S10 telemetry.
- `azure/logic-apps/` — Logic App resource notes and humidity-alert workflow configuration.
- `azure/static-web-app/` — web dashboard source code.
- `docs/` — scenario requirements, architecture, database schema, deployment instructions, and implementation status.

## 9. Live Project Links

### Wokwi ESP32-S3 Simulation

https://wokwi.com/projects/482862226559068161

### Live Azure Dashboard

https://gray-mud-0b3582e00.5.azurestaticapps.net

### GitHub Repository

https://github.com/Riyadh7981/azure-iot-sensecloud-final

The Wokwi link opens the simulator project. The firmware currently contains endpoint placeholders, so a successful simulation alone does not prove that telemetry is reaching Azure. The dashboard URL opens the Azure Static Web App; live readings depend on the API being correctly deployed and connected.

## 10. Deployment and Verification Notes

The repository provides implementation source and deployment instructions. Before describing the system as fully operational, verify the following in Azure:

- Authenticated Wokwi/ESP32 telemetry ingestion into IoT Hub.
- Stream Analytics input and output aliases and successful job output.
- Function App runtime, application settings, Event Hub trigger, and Cosmos DB binding.
- Actual Cosmos DB database, container, and partition-key configuration.
- Secure dashboard API connection and CORS settings.
- Event Grid or Service Bus alert routing into the Logic App.
- Successful high-humidity email alert and silent-device alert.
- Any Azure SignalR and extension requirements specified in the course brief.

Use `docs/DEPLOYMENT_STATUS.md` and `docs/DEPLOYMENT_GUIDE_S10.md` for the current implementation notes and deployment sequence. Do not report a component as completed until it has been demonstrated or verified.

## 11. Security

- Do not commit IoT Hub device keys, SAS tokens, connection strings, Function keys, Cosmos DB keys, signed Logic App URLs, passwords, or email credentials.
- Keep secrets in Function App application settings or an approved secret store.
- Never put a Function key or signed Logic App URL in public browser JavaScript.
- The Wokwi firmware uses placeholder endpoints; configure a secure ingestion method privately.
- The Wokwi sketch's insecure TLS setting is for simulation/demo use only and must not be used in production.
- Regenerate any signed endpoint URL or credential that may have been exposed previously.

## 12. Conclusion

The S10 SenseCloud repository organizes the Gecko Terrarium IoT project into firmware, Azure processing templates, dashboard source, alert configuration notes, and deployment documentation. It documents the scenario-specific Humidex calculation, status thresholds, and strict humidity alert rule.

The repository and live project links provide a central location for reviewing the source and project materials. Azure end-to-end operation should be described according to the components that have actually been configured and demonstrated.

## 10. Additional Python Dashboard and IoT Device Sender

An additional Streamlit-based dashboard and simulated IoT Hub device sender are available in `streamlit-dashboard/`.

- `app.py`: reads telemetry JSON-lines files from Azure Blob Storage and displays temperature, humidity, charts, and recent records.
- `iot_device.py`: sends simulated S10 telemetry to Azure IoT Hub every 30 seconds.
- `requirements.txt`: Python dependencies.
- `.env.example`: safe environment-variable template. Create a private local `.env` file from it before running.

See [streamlit-dashboard/README.md](streamlit-dashboard/README.md) for local setup and configuration.

**Security:** Real credentials are not included in this repository. Do not commit `.env`, Azure connection strings, device keys, Gmail app passwords, or signed callback URLs. The Streamlit dashboard is a separate Python application and is not automatically hosted by the Azure Static Web App URL above. Its Azure data and email integrations require local configuration and end-to-end verification.
