#!/usr/bin/env python3
"""
Recipe 6.1 – Token-level telemetry schema validation
Loads assets/token_telemetry.schema.json and validates a sample event.
"""

from __future__ import annotations
import json
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parents[1] / "assets" / "token_telemetry.schema.json"

def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text())

def validate_event(event: dict, schema: dict) -> bool:
    required = schema.get("required", [])
    for k in required:
        if k not in event:
            return False
    return True

def self_test() -> None:
    schema = load_schema()
    sample = {
        "ts": 1733380000.0,
        "event_type": "integrity_ok",
        "token_count": 256,
        "model_id": "example-7b",
        "integrity_tag": "abc123"
    }
    assert validate_event(sample, schema)
    print("[PASS] Token telemetry schema loaded and sample validated")
    print("Recipe 06 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
