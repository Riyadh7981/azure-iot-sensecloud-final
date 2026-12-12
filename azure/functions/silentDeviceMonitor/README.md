# silentDeviceMonitor — S10 10-minute offline alert

Timer-triggered Python Function that checks the latest S10 document in Cosmos DB every minute. If no telemetry has arrived for at least 10 minutes, it POSTs a notification payload to a privately configured Logic App HTTP endpoint.

A Table Storage state row records the last alert time and enforces a 10-minute email cooldown, preventing repeated alerts while the device remains offline.

## Required Function App settings

- `COSMOS_ENDPOINT`
- `COSMOS_KEY`
- `COSMOS_DATABASE_NAME`
- `COSMOS_CONTAINER_NAME`
- `AZUREWebJobsStorage` (storage connection string for timer state and Table Storage)
- `SILENT_DEVICE_ALERT_URL` (private Logic App HTTP trigger callback URL; never commit this value)
- Optional: `SILENT_ALERT_TABLE` (defaults to `SilentDeviceState`)

## Logic App expectation

The HTTP-triggered Logic App should accept JSON fields `scenario`, `deviceId`, `alertType`, `lastSeen`, `detectedAt`, and `subject`, then send the silent-device email. Use the exact required subject format if your instructor's rubric specifies one.

## Notes

- Runs every minute; it detects silence once the latest received telemetry is at least 10 minutes old.
- It suppresses repeat emails for 10 minutes after a successful callback.
- If no telemetry has ever been stored, it treats the device as silent. Decide whether to suppress this initial alert until the first device registration if that better matches your deployment.
- This starter implementation uses Azure Table Storage for cooldown state. Confirm storage account permissions and availability before deployment.
- Not deployed or tested against the live Azure resources yet.
- Never commit the signed Logic App callback URL or any connection strings/keys.
