#!/usr/bin/env python3
"""
Recipe 4.1 – Minimal telemetry collector (privacy-preserving)
Emits only aggregates and integrity signals, never raw prompts by default.
"""

from __future__ import annotations
import json
import time
from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class TelemetryEvent:
    ts: float
    event_type: str          # "integrity_ok" | "integrity_fail" | "request" | "halt"
    token_count: Optional[int] = None
    latency_ms: Optional[float] = None
    integrity_tag: Optional[str] = None

class Collector:
    def __init__(self):
        self.events: list[TelemetryEvent] = []

    def emit(self, event: TelemetryEvent) -> None:
        self.events.append(event)
        # In production: send to SIEM / log pipeline
        print(json.dumps(asdict(event)))

def self_test() -> None:
    c = Collector()
    c.emit(TelemetryEvent(ts=time.time(), event_type="integrity_ok", token_count=128))
    c.emit(TelemetryEvent(ts=time.time(), event_type="request", latency_ms=42.5))
    assert len(c.events) == 2
    print("[PASS] Telemetry collector emitted events")
    print("Recipe 04 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
