#!/usr/bin/env python3
"""
Recipe 5.1 – Read-only diagnostic agent with hash-chained audit log
Simulates an mTLS-protected, append-only diagnostic endpoint.
"""

from __future__ import annotations
import hashlib
import json
import time
from dataclasses import dataclass, asdict

@dataclass
class AuditEntry:
    ts: float
    action: str
    detail: str
    prev_hash: str
    entry_hash: str = ""

class DiagnosticAgent:
    def __init__(self):
        self.chain: list[AuditEntry] = []
        self._append("init", "agent started")

    def _append(self, action: str, detail: str) -> None:
        prev = self.chain[-1].entry_hash if self.chain else "genesis"
        entry = AuditEntry(ts=time.time(), action=action, detail=detail, prev_hash=prev)
        payload = json.dumps(asdict(entry), sort_keys=True).encode()
        entry.entry_hash = hashlib.sha256(payload).hexdigest()
        self.chain.append(entry)

    def status(self) -> dict:
        self._append("status", "read-only query")
        return {"ok": True, "chain_length": len(self.chain), "tip": self.chain[-1].entry_hash}

    def verify_chain(self) -> bool:
        for i, e in enumerate(self.chain):
            expected_prev = self.chain[i-1].entry_hash if i > 0 else "genesis"
            if e.prev_hash != expected_prev:
                return False
        return True

def self_test() -> None:
    agent = DiagnosticAgent()
    agent.status()
    agent.status()
    assert agent.verify_chain()
    print("[PASS] Diagnostic agent hash chain intact")
    print("Recipe 05 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
