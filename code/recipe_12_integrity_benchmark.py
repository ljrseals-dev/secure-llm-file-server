#!/usr/bin/env python3
"""
Recipe 12.1 – Fast-weight integrity overhead benchmark
Measures the cost of MAC chaining relative to the pure matrix update.
"""

from __future__ import annotations
import time
import os
import hashlib
import hmac
import numpy as np

def pure_update(W, k, v, beta):
    return W + beta * np.outer(v - W @ k, k)

def mac_update(W, k, v, beta, key, chain):
    W_new = pure_update(W, k, v, beta)
    payload = k.tobytes() + v.tobytes() + W.tobytes()[:128]
    tag = hmac.new(key, payload, hashlib.sha256).digest()
    chain = hashlib.sha256(chain + tag).digest()
    return W_new, chain

def benchmark(d: int = 64, steps: int = 200, f: float = 1.0):
    rng = np.random.default_rng(0)
    W = rng.normal(size=(d, d))
    key = os.urandom(32)
    chain = b"genesis"

    # Pure
    t0 = time.perf_counter()
    for _ in range(steps):
        k = rng.normal(size=d)
        v = rng.normal(size=d)
        W = pure_update(W, k, v, 0.1)
    pure_time = time.perf_counter() - t0

    # With MAC (fraction f of steps)
    W = rng.normal(size=(d, d))
    t0 = time.perf_counter()
    for i in range(steps):
        k = rng.normal(size=d)
        v = rng.normal(size=d)
        if (i / steps) < f or i % max(1, int(1/f)) == 0:
            W, chain = mac_update(W, k, v, 0.1, key, chain)
        else:
            W = pure_update(W, k, v, 0.1)
    mac_time = time.perf_counter() - t0

    overhead = (mac_time - pure_time) / pure_time * 100
    print(f"d={d}, steps={steps}, f={f:.2f}")
    print(f"  pure: {pure_time*1000:.1f} ms")
    print(f"  mac:  {mac_time*1000:.1f} ms")
    print(f"  overhead: {overhead:.1f} %")
    return overhead

def self_test() -> None:
    overhead = benchmark(d=32, steps=100, f=1.0)
    print(f"[PASS] Benchmark ran (overhead {overhead:.1f} % on this host)")
    print("Recipe 12 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
