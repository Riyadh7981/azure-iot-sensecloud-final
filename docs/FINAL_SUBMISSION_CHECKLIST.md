# S10 Final Submission and Verification Checklist

Student: Hossain Riyadh  
Student ID: 2026512836  
Scenario: S10 — Gecko Terrarium  
Device ID: `s10-2026512836`

This checklist separates repository preparation from Azure deployment. A checked item should only be marked complete after it has actually been verified in the Azure portal or in a live test.

## 1. Repository and submission

- [ ] Confirm the repository is public and opens without signing in:
  https://github.com/Riyadh7981/azure-iot-sensecloud-final
- [ ] Confirm README links open and the scenario card is included.
- [ ] Confirm no real secrets appear in source, commit history, screenshots, or ZIP files.
- [ ] Include the Wokwi project link and explain which endpoints are still placeholders.
- [ ] Email the repository URL to the instructor at the address specified in the course announcement.
- [ ] Keep Azure resources running until the project defense is graded.

## 2. Azure resource verification

Use the existing resource names only after confirming them in the correct subscription and resource group.

- [ ] IoT Hub: `overobot-iot-hub79`
- [ ] Stream Analytics job: `iot-telemetry-stream`
- [ ] Stream Analytics input alias matches the SQL query: `iot-hub-input`
- [ ] Stream Analytics archive output alias matches the SQL query: `telemetry-archive`
- [ ] Stream Analytics alert output alias matches the SQL query: `iot-alerts`
- [ ] Service Bus queue exists and is selected as the alert output.
- [ ] Blob container exists and is selected as the archive output.
- [ ] Cosmos DB database/container exist; verify the actual partition-key path before configuring bindings.
- [ ] Function App uses a supported Python runtime and has the required packages/settings.
- [ ] Static Web App has a secure API route and correct CORS origin.

Do not assume that a resource name proves its input/output binding or workflow is configured.

## 3. Telemetry contract

Each device message must contain these fields:

```json
{
  "deviceId": "s10-2026512836",
  "scenario": "S10",
  "temperature": 30.0,
  "humidity": 35.0,
  "timestamp": "2026-12-13T12:00:00Z"
}
```

The Function computes Humidex and status. The current Wokwi firmware in this repository still contains endpoint placeholders and is not yet an authenticated IoT Hub sender. Do not claim end-to-end ingestion until a real message is visible in the IoT Hub/Stream Analytics/Cosmos DB path.

## 4. S10 acceptance checks

- [ ] 30°C and 35% RH produce Humidex 32.68 and COMFORT.
- [ ] 24°C and 30% RH produce Humidex 23.41 and COLD.
- [ ] Humidex 29.99 is COLD; 30.00 is COMFORT.
- [ ] Humidex 41.99 is COMFORT; 42.00 is HEAT STRESS.
- [ ] Humidity 60.00% does not create a humidity alert.
- [ ] Humidity 60.01% creates a humidity alert.
- [ ] No telemetry for 10 minutes triggers the silent-device alert, subject to the configured first-run policy.
- [ ] Dashboard session counters increment once per unique reading.

## 5. Security

- Never commit IoT Hub device keys, SAS tokens, Function keys, Logic App signed URLs, Cosmos keys, storage connection strings, or email credentials.
- Do not place a Function key or signed Logic App URL in browser JavaScript.
- Store secrets in Function App application settings or Key Vault.
- Use TLS certificate validation in production; the Wokwi sketch's insecure TLS setting is demonstration-only.
- If a signed callback URL or key was previously exposed, regenerate it before using the workflow.

## 6. Current known implementation gaps

The repository contains source templates and deployment instructions, but the following are not confirmed as deployed:

1. Authenticated ESP32/Wokwi-to-IoT-Hub ingestion.
2. Event Hub-compatible trigger connection and Cosmos DB output binding.
3. Cosmos database/container name and partition-key compatibility.
4. Protected dashboard API deployment and browser-safe authentication.
5. Event Grid/Service Bus-to-email workflow wiring and exact alert payload mapping.
6. SignalR live update path, if required by the course brief.
7. The course-approved extension feature; the exact extension choices from the brief must be checked before claiming one is completed.

Do not mark these complete based only on files existing in GitHub.
