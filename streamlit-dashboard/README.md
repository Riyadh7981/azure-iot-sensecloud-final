# Streamlit IoT Dashboard and Device Sender

This folder contains an additional Python dashboard and a simulated Azure IoT Hub device sender.

## Files

- `app.py` — reads newline-delimited telemetry JSON files from the Azure Blob Storage container and displays metrics, charts, and recent records.
- `iot_device.py` — sends simulated S10 temperature and humidity telemetry to Azure IoT Hub every 30 seconds.
- `.env.example` — lists the environment variables required for local execution.
- `requirements.txt` — Python dependencies.

## Local setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and enter your own Azure/Gmail settings locally.
4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

5. In a separate terminal, start the simulator after setting the IoT Hub device connection string:

   ```bash
   python iot_device.py
   ```

## Important configuration notes

- The Blob Storage dashboard expects JSON-lines files under the `telemetry/` prefix in the configured container. Each record must include numeric `temperature` and `humidity` fields. The timestamp field `EventProcessedUtcTime` is used for chart axes when available.
- The device sender requires an IoT Hub device connection string in `IOTHUB_DEVICE_CONNECTION_STRING`.
- Gmail alerting is optional and requires `EMAIL_ADDRESS` and `EMAIL_APP_PASSWORD`.
- The Python Streamlit app is a separate app; it is not automatically deployed by the Azure Static Web App URL documented in the root README.
- These files are source code and configuration templates. Their presence does not prove that Azure ingestion, Blob routing, email delivery, or public hosting has been tested end to end.
- Never upload the real `.env` file, device connection strings, storage connection strings, passwords, or signed URLs to GitHub.
