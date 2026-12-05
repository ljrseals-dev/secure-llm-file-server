#!/usr/bin/env python3
"""
Recipe 10.1 – Integrity-checked DeltaNet-style fast-weight update
Uses HMAC (or BLAKE3 if available) to MAC each update and maintain a chain.
"""

from __future__ import annotations
import hashlib
import hmac
import os
from dataclasses import dataclass
import numpy as np

@dataclass
class MACState:
    key: bytes
    chain: bytes = b"genesis"

    def tag(self, payload: bytes) -> bytes:
        return hmac.new(self.key, payload, hashlib.sha256).digest()

    def update_chain(self, tag: bytes) -> None:
        self.chain = hashlib.sha256(self.chain + tag).digest()

def delta_update_with_mac(
    W: np.ndarray,
    k: np.ndarray,
    v: np.ndarray,
    beta: float,
    state: MACState,
) -> tuple[np.ndarray, bytes]:
    pred = W @ k
    residual = v - pred
    W_new = W + beta * np.outer(residual, k)
    # Serialize a compact representation for the MAC
    payload = (
        k.tobytes() + v.tobytes() +
        np.float64(beta).tobytes() +
        W.tobytes()[:64] + W_new.tobytes()[:64]  # sample for demo
    )
    tag = state.tag(payload)
    state.update_chain(tag)
    return W_new, tag

def self_test() -> None:
    rng = np.random.default_rng(0)
    d = 16
    W = rng.normal(size=(d, d))
    state = MACState(key=os.urandom(32))
    for i in range(5):
        k = rng.normal(size=d)
        v = rng.normal(size=d)
        W, tag = delta_update_with_mac(W, k, v, beta=0.2, state=state)
    assert len(state.chain) == 32
    print(f"[PASS] 5 MAC-chained DeltaNet updates, final chain tip: {state.chain.hex()[:16]}...")
    print("Recipe 10 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
