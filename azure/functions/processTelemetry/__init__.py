import json
import logging
import math
import uuid
from datetime import datetime, timezone

import azure.functions as func


EXPECTED_DEVICE_ID = "s10-2026512836"
EXPECTED_SCENARIO = "S10"


def calculate_humidex(temperature_c: float, humidity_pct: float) -> float:
    """Return Humidex rounded to two decimal places."""
    vapor_pressure = (
        6.112
        * (10 ** ((7.5 * temperature_c) / (237.7 + temperature_c)))
        * humidity_pct
        / 100.0
    )
    value = temperature_c + 0.5555 * (vapor_pressure - 10.0)
    return round(value + 1e-10, 2)


def humidex_status(humidex: float) -> str:
    if humidex < 30:
        return "COLD"
    if humidex < 42:
        return "COMFORT"
    return "HEAT STRESS"


def decode_event(event: func.EventHubEvent) -> dict:
    body = event.get_body()
    if isinstance(body, bytes):
        body = body.decode("utf-8")
    return json.loads(body)


def main(events: list[func.EventHubEvent], outputDocument: func.Out[list]) -> None:
    """Process IoT Hub-compatible Event Hub messages and write S10 records to Cosmos DB."""
    documents = []

    for event in events:
        try:
            payload = decode_event(event)
            device_id = payload.get("deviceId") or payload.get("device")
            scenario = payload.get("scenario")

            # Ignore telemetry belonging to another scenario/device.
            if device_id != EXPECTED_DEVICE_ID or scenario != EXPECTED_SCENARIO:
                logging.info("Ignoring non-S10 telemetry: device=%s scenario=%s", device_id, scenario)
                continue

            temperature = float(payload["temperature"])
            humidity = float(payload["humidity"])

            if not math.isfinite(temperature) or not math.isfinite(humidity):
                raise ValueError("Temperature and humidity must be finite numbers.")
            if humidity < 0 or humidity > 100:
                raise ValueError("Humidity must be between 0 and 100 percent.")
            if temperature <= -237.7:
                raise ValueError("Temperature is outside the valid Humidex formula domain.")

            humidex = calculate_humidex(temperature, humidity)
            status = humidex_status(humidex)

            document = {
                "id": str(uuid.uuid4()),
                "deviceId": EXPECTED_DEVICE_ID,
                "scenario": EXPECTED_SCENARIO,
                "temperature": round(temperature, 2),
                "humidity": round(humidity, 2),
                "humidex": humidex,
                "status": status,
                "timestamp": payload.get("timestamp"),
                "receivedAt": datetime.now(timezone.utc).isoformat(),
                "humidityAlert": humidity > 60,
            }
            documents.append(document)

            if humidity > 60:
                logging.warning(
                    "S10 humidity alert threshold exceeded: %.2f%% for %s",
                    humidity,
                    EXPECTED_DEVICE_ID,
                )

        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            logging.exception("Skipping invalid telemetry event: %s", exc)

    if documents:
        outputDocument.set(documents)
        logging.info("Stored %d S10 telemetry document(s) in Cosmos DB.", len(documents))
