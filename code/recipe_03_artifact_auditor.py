#!/usr/bin/env python3
"""
Recipe 3.1 – Model artifact security auditor
Rejects pickle, checks basic safetensors hygiene, computes content hashes.
"""

from __future__ import annotations
import argparse
import hashlib
import json
import sys
from pathlib import Path

FORBIDDEN_EXTENSIONS = {".pkl", ".pickle", ".pt", ".pth", ".bin"}  # prefer safetensors

def audit_path(path: Path) -> dict:
    report = {"path": str(path), "status": "ok", "findings": []}
    if not path.exists():
        report["status"] = "missing"
        report["findings"].append("Path does not exist")
        return report

    if path.is_file():
        files = [path]
    else:
        files = list(path.rglob("*"))

    for f in files:
        if f.suffix.lower() in FORBIDDEN_EXTENSIONS:
            report["status"] = "reject"
            report["findings"].append(f"Forbidden format: {f}")
        if f.suffix.lower() == ".safetensors" or f.name.endswith(".safetensors"):
            h = hashlib.sha256(f.read_bytes()).hexdigest()
            report["findings"].append(f"SHA-256 {f.name}: {h}")
    return report

def self_test() -> None:
    # Create a temporary dummy file
    dummy = Path("/tmp/secure-llm-audit-test.txt")
    dummy.write_text("test artifact")
    r = audit_path(dummy)
    assert r["status"] == "ok"
    dummy.unlink()
    print("[PASS] Artifact auditor basic path handling")
    print("Recipe 03 self-test completed successfully.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--path", type=str, default=None)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test or args.path is None:
        self_test()
    else:
        report = audit_path(Path(args.path))
        print(json.dumps(report, indent=2))
        if report["status"] == "reject":
            sys.exit(1)
