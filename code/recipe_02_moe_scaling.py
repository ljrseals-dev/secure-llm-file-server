#!/usr/bin/env python3
"""
Recipe 2.1 – Simple MoE vs dense scaling illustration
Illustrative loss-surface comparison; not a full training run.
"""

from __future__ import annotations
import numpy as np

def synthetic_loss(params: int, experts: int = 1) -> float:
    """Toy scaling law: loss decreases with effective capacity."""
    effective = params * np.log2(1 + experts)
    return 2.5 / np.sqrt(effective) + 0.1

def self_test() -> None:
    dense = synthetic_loss(1_000_000, experts=1)
    moe = synthetic_loss(1_000_000, experts=8)
    assert moe < dense, "MoE should show lower synthetic loss for same param count"
    print(f"[PASS] Dense loss ≈ {dense:.4f}, MoE-8 loss ≈ {moe:.4f}")
    print("Recipe 02 self-test completed successfully.")

if __name__ == "__main__":
    self_test()
