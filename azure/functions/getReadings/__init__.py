import itertools
import json
import logging
import os

import azure.functions as func
from azure.cosmos import CosmosClient


def main(req: func.HttpRequest) -> func.HttpResponse:
    """Return recent S10 readings for the dashboard."""
    cors_origin = os.getenv("DASHBOARD_CORS_ORIGIN", "*")
    cors_headers = {
        "Access-Control-Allow-Origin": cors_origin,
        "Access-Control-Allow-Methods": "GET, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type",
        "Cache-Control": "no-store",
    }

    if req.method == "OPTIONS":
        return func.HttpResponse(status_code=204, headers=cors_headers)

    try:
        endpoint = os.environ["COSMOS_ENDPOINT"]
        key = os.environ["COSMOS_KEY"]
        database_name = os.environ["COSMOS_DATABASE_NAME"]
        container_name = os.environ["COSMOS_CONTAINER_NAME"]

        limit_raw = req.params.get("limit", "50")
        try:
            limit = max(1, min(int(limit_raw), 200))
        except (TypeError, ValueError):
            limit = 50

        client = CosmosClient(endpoint, credential=key)
        container = client.get_database_client(database_name).get_container_client(container_name)

        # Apply the limit in Python rather than interpolating user input into SQL.
        query = """
        SELECT *
        FROM c
        WHERE c.scenario = @scenario
          AND c.deviceId = @deviceId
        ORDER BY c._ts DESC
        """
        iterator = container.query_items(
            query=query,
            parameters=[
                {"name": "@scenario", "value": "S10"},
                {"name": "@deviceId", "value": "s10-2026512836"},
            ],
            enable_cross_partition_query=True,
        )
        items = list(itertools.islice(iterator, limit))

        return func.HttpResponse(
            json.dumps(
                {
                    "scenario": "S10",
                    "deviceId": "s10-2026512836",
                    "readings": items,
                },
                default=str,
            ),
            status_code=200,
            mimetype="application/json",
            headers=cors_headers,
        )
    except KeyError as exc:
        logging.exception("Missing Function App setting: %s", exc)
        return func.HttpResponse(
            "Server configuration is incomplete.",
            status_code=500,
            headers=cors_headers,
        )
    except Exception:
        logging.exception("Unable to query Cosmos DB.")
        return func.HttpResponse(
            "Unable to retrieve telemetry.",
            status_code=500,
            headers=cors_headers,
        )
