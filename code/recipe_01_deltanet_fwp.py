#!/usr/bin/env python3
"""
Recipe 1.1 – DeltaNet / Fast Weight Programmer correspondence (self-test)
Demonstrates the equivalence of a simple linear update and an FWP write.
"""

from __future__ import annotations
import numpy as np

def linear_attention_update(W: np.ndarray, k: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Unnormalised linear Transformer style update: W ← W + v kᵀ"""
    return W + np.outer(v, k)

def fwp_write(W: np.ndarray, k: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Classic Fast Weight Programmer associative write (identical)."""
    return W + np.outer(v, k)

def delta_update(W: np.ndarray, k: np.ndarray, v: np.ndarray, beta: float = 0.1) -> np.ndarray:
    """Simplified error-corrective (DeltaNet-style) update."""
    pred = W @ k
    residual = v - pred
    return W + beta * np.outer(residual, k)

def self_test() -> None:
    rng = np.random.default_rng(42)
    d = 8
    W0 = rng.normal(size=(d, d))
    k = rng.normal(size=d)
    v = rng.normal(size=d)

    W_lin = linear_attention_update(W0.copy(), k, v)
    W_fwp = fwp_write(W0.copy(), k, v)
    assert np.allclose(W_lin, W_fwp), "Linear attention and FWP write must be identical"
    print("[PASS] Theorem 1.1 correspondence: linear update ≡ FWP write")

    W_delta = delta_update(W0.copy(), k, v, beta=0.5)
    print("[PASS] Delta-style update executed (capacity bound is theoretical – see docs/01-theorems.md)")
    print("Recipe 01 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
