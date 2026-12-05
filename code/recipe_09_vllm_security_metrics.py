#!/usr/bin/env python3
"""
Recipe 9.1 – Example security metrics emitter (Prometheus-style)
"""

from __future__ import annotations
import time

class Metrics:
    def __init__(self):
        self.integrity_failures = 0
        self.requests_total = 0
        self.halt_events = 0

    def inc_request(self):
        self.requests_total += 1

    def inc_integrity_fail(self):
        self.integrity_failures += 1

    def inc_halt(self):
        self.halt_events += 1

    def render(self) -> str:
        return "\n".join([
            f"# HELP secure_llm_requests_total Total inference requests",
            f"# TYPE secure_llm_requests_total counter",
            f"secure_llm_requests_total {self.requests_total}",
            f"# HELP secure_llm_integrity_failures_total Fast-weight integrity failures",
            f"# TYPE secure_llm_integrity_failures_total counter",
            f"secure_llm_integrity_failures_total {self.integrity_failures}",
            f"# HELP secure_llm_halt_events_total Containment / halt events",
            f"# TYPE secure_llm_halt_events_total counter",
            f"secure_llm_halt_events_total {self.halt_events}",
        ])

def self_test() -> None:
    m = Metrics()
    m.inc_request()
    m.inc_request()
    m.inc_integrity_fail()
    text = m.render()
    assert "secure_llm_requests_total 2" in text
    print(text)
    print("[PASS] Security metrics rendered")
    print("Recipe 09 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
