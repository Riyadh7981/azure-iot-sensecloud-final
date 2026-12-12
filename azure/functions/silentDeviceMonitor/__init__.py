import json
import logging
import os
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen

import azure.functions as func
from azure.cosmos import CosmosClient


def main(mytimer: func.TimerRequest) -> None:
    """Check the latest S10 telemetry and notify once per silent period."""
    now = datetime.now(timezone.utc)
    if mytimer.past_due:
        logging.warning("Silent-device timer invocation is past due.")

    try:
        client = CosmosClient(os.environ["COSMOS_ENDPOINT"], credential=os.environ["COSMOS_KEY"])
        container = client.get_database_client(
            os.environ["COSMOS_DATABASE_NAME"]
        ).get_container_client(os.environ["COSMOS_CONTAINER_NAME"])

        query = """
        SELECT TOP 1 c.receivedAt, c.deviceId
        FROM c
        WHERE c.scenario = @scenario AND c.deviceId = @deviceId
        ORDER BY c._ts DESC
        """
        latest = list(container.query_items(
            query=query,
            parameters=[
                {"name": "@scenario", "value": "S10"},
                {"name": "@deviceId", "value": "s10-2026512836"}
            ],
            enable_cross_partition_query=True
        ))

        is_silent = True
        last_seen = None
        if latest and latest[0].get("receivedAt"):
            last_seen = datetime.fromisoformat(latest[0]["receivedAt"].replace("Z", "+00:00"))
            is_silent = now - last_seen >= timedelta(minutes=10)

        if not is_silent:
            logging.info("S10 device is reporting; last seen at %s", last_seen.isoformat())
            return

        # Store the alert state in Azure Table Storage to avoid repeated emails.
        from azure.data.tables import TableServiceClient, UpdateMode
        table_service = TableServiceClient.from_connection_string(os.environ["AzureWebJobsStorage"])
        table = table_service.get_table_client(os.getenv("SILENT_ALERT_TABLE", "SilentDeviceState"))
        try:
            table.create_table()
        except Exception:
            pass

        partition_key = "S10"
        row_key = "s10-2026512836"
        try:
            state = table.get_entity(partition_key=partition_key, row_key=row_key)
            last_alert = state.get("lastAlertAt")
        except Exception:
            state = None
            last_alert = None

        if last_alert:
            last_alert_dt = datetime.fromisoformat(str(last_alert).replace("Z", "+00:00"))
            if now - last_alert_dt < timedelta(minutes=10):
                logging.info("Silent-device email suppressed by 10-minute cooldown.")
                return

        callback_url = os.environ["SILENT_DEVICE_ALERT_URL"]
        payload = {
            "scenario": "S10",
            "deviceId": "s10-2026512836",
            "alertType": "SILENT_DEVICE",
            "lastSeen": last_seen.isoformat() if last_seen else None,
            "detectedAt": now.isoformat(),
            "subject": "[S10] Terrarium ALERT: device silent for 10 minutes"
        }
        request = Request(
            callback_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        with urlopen(request, timeout=15) as response:
            logging.info("Silent-device Logic App callback returned HTTP %s", response.status)

        entity = {
            "PartitionKey": partition_key,
            "RowKey": row_key,
            "lastAlertAt": now.isoformat()
        }
        if state:
            table.update_entity(entity=entity, mode=UpdateMode.REPLACE)
        else:
            table.create_entity(entity=entity)

    except KeyError as exc:
        logging.exception("Missing Function App setting: %s", exc)
    except Exception:
        logging.exception("Silent-device monitoring failed.")
