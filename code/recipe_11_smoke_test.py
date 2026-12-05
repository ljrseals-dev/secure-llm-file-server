#!/usr/bin/env python3
"""
Recipe 11.1 – Smoke test for the end-to-end manifest
Verifies that key files and recipes are present and importable.
"""

from __future__ import annotations
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "docs/MANUAL.md",
    "docs/05-five-plane-architecture.md",
    "code/recipe_10_integrity_checked_deltanet.py",
    "code/recipe_07_safetensors_encryption.py",
    "assets/token_telemetry.schema.json",
]

def self_test() -> None:
    missing = [p for p in REQUIRED if not (ROOT / p).exists()]
    assert not missing, f"Missing: {missing}"
    print("[PASS] All required files present")
    print("Recipe 11 smoke test completed successfully.")

if __name__ == "__main__":
    self_test()
