"""Send simulated S10 telemetry to Azure IoT Hub.

Set IOTHUB_DEVICE_CONNECTION_STRING in your local .env file before running.
Never commit the real connection string or device key to source control.
"""
import json
import os
import random
import time

from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

load_dotenv()

CONNECTION_STRING = os.getenv("IOTHUB_DEVICE_CONNECTION_STRING")
DEVICE_ID = os.getenv("IOT_DEVICE_ID", "s10-2026512836")

if not CONNECTION_STRING:
    raise RuntimeError(
        "IOTHUB_DEVICE_CONNECTION_STRING is missing. "
        "Add it to your local .env file; do not hard-code credentials."
    )

client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)

try:
    client.connect()
    print("Connected to Azure IoT Hub.")
    while True:
        telemetry = {
            "deviceId": DEVICE_ID,
            "scenario": "S10",
            "temperature": round(random.uniform(20, 35), 2),
            "humidity": round(random.uniform(40, 80), 2),
        }
        client.send_message(Message(json.dumps(telemetry)))
        print("Telemetry sent:", telemetry)
        time.sleep(30)
finally:
    client.shutdown()
