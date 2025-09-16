import os, json
import pytest
from utils.helpers import env
from utils.api_client import post_json
from utils.schema import assert_json_schema

pytestmark = pytest.mark.api

def test_learning_instance_create_and_validate():
    base = env("LEARNING_API_BASE")
    if not base:
        pytest.skip("LEARNING_API_BASE not configured.")

    token = env("API_BEARER_TOKEN")
    headers = {"Authorization": f"Bearer {token}"} if token else {}

    create_url = f"{base}/instances"
    payload = {
        "name": "Auto Learning Instance",
        "config": {"size": "small", "region": "us-east"}
    }
    resp, elapsed_ms = post_json(create_url, payload, headers=headers)
    assert resp.status_code in (200, 201), f"Unexpected status {resp.status_code}: {resp.text}"

    slo = int(env("RESPONSE_TIME_MS", "0") or 0)
    if slo > 0:
        assert elapsed_ms <= slo, f"Response too slow: {elapsed_ms}ms > {slo}ms"

    data = resp.json()

    schema_path = env("LEARNING_INSTANCE_SCHEMA_PATH")
    if schema_path and os.path.exists(schema_path):
        with open(schema_path, "r", encoding="utf-8") as f:
            schema = json.load(f)
    else:
        schema = {
            "type": "object",
            "required": ["id", "name", "status"],
            "properties": {
                "id": {"type": "string"},
                "name": {"type": "string"},
                "status": {"type": "string"}
            }
        }

    assert_json_schema(data, schema)
    assert data["name"] == payload["name"], "Name mismatch"
    assert data["status"] in ("CREATED", "READY", "PENDING"), f"Unexpected status: {data['status']}"
