import json
import logging
import os
import azure.functions as func
from azure.cosmos import CosmosClient


def main(req: func.HttpRequest) -> func.HttpResponse:
    """Return recent S10 readings for the dashboard."""
    try:
        endpoint = os.environ["COSMOS_ENDPOINT"]
        key = os.environ["COSMOS_KEY"]
        database_name = os.environ["COSMOS_DATABASE_NAME"]
        container_name = os.environ["COSMOS_CONTAINER_NAME"]

        client = CosmosClient(endpoint, credential=key)
        container = client.get_database_client(database_name).get_container_client(container_name)

        limit = req.params.get("limit", "50")
        try:
            limit = max(1, min(int(limit), 200))
        except ValueError:
            limit = 50

        query = """
        SELECT TOP @limit *
        FROM c
        WHERE c.scenario = @scenario
          AND c.deviceId = @deviceId
        ORDER BY c._ts DESC
        """
        items = list(container.query_items(
            query=query,
            parameters=[
                {"name": "@limit", "value": limit},
                {"name": "@scenario", "value": "S10"},
                {"name": "@deviceId", "value": "s10-2026512836"}
            ],
            enable_cross_partition_query=True
        ))

        # Return a stable API shape used by the Static Web App dashboard.
        return func.HttpResponse(
            json.dumps({"scenario": "S10", "deviceId": "s10-2026512836", "readings": items}, default=str),
            status_code=200,
            mimetype="application/json",
            headers={"Cache-Control": "no-store", "Access-Control-Allow-Origin": os.getenv("DASHBOARD_CORS_ORIGIN", "*")}
        )
    except KeyError as exc:
        logging.exception("Missing Function App setting: %s", exc)
        return func.HttpResponse("Server configuration is incomplete.", status_code=500)
    except Exception:
        logging.exception("Unable to query Cosmos DB.")
        return func.HttpResponse("Unable to retrieve telemetry.", status_code=500)
