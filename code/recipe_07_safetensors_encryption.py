#!/usr/bin/env python3
"""
Recipe 7.1 – AES-256-GCM encryption helper for model artifacts
Demonstrates key derivation (HKDF) and anti-rollback counter concept.
For production use a proper KMS / HSM.
"""

from __future__ import annotations
import argparse
import os
from pathlib import Path

try:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    from cryptography.hazmat.primitives import hashes
    HAS_CRYPTO = True
except ImportError:
    HAS_CRYPTO = False

def derive_key(master: bytes, salt: bytes, info: bytes = b"secure-llm-weights") -> bytes:
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=info)
    return hkdf.derive(master)

def encrypt_file(in_path: Path, out_path: Path, master_key: bytes, counter: int = 1) -> None:
    salt = os.urandom(16)
    key = derive_key(master_key, salt)
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)
    plaintext = in_path.read_bytes()
    # Bind counter into AAD for anti-rollback
    aad = counter.to_bytes(8, "big")
    ct = aesgcm.encrypt(nonce, plaintext, aad)
    out_path.write_bytes(salt + nonce + aad + ct)
    print(f"Encrypted {in_path} → {out_path} (counter={counter})")

def decrypt_file(in_path: Path, out_path: Path, master_key: bytes) -> None:
    data = in_path.read_bytes()
    salt, nonce, aad, ct = data[:16], data[16:28], data[28:36], data[36:]
    key = derive_key(master_key, salt)
    aesgcm = AESGCM(key)
    pt = aesgcm.decrypt(nonce, ct, aad)
    out_path.write_bytes(pt)
    counter = int.from_bytes(aad, "big")
    print(f"Decrypted {in_path} → {out_path} (counter={counter})")

def self_test() -> None:
    if not HAS_CRYPTO:
        print("[SKIP] cryptography package not installed – encryption recipe skipped")
        return
    master = os.urandom(32)
    src = Path("/tmp/secure-llm-test-weights.bin")
    enc = Path("/tmp/secure-llm-test-weights.enc")
    dec = Path("/tmp/secure-llm-test-weights.dec")
    src.write_bytes(b"dummy model weights for test")
    encrypt_file(src, enc, master, counter=7)
    decrypt_file(enc, dec, master)
    assert src.read_bytes() == dec.read_bytes()
    src.unlink(); enc.unlink(); dec.unlink()
    print("[PASS] Encrypt / decrypt round-trip with anti-rollback AAD")
    print("Recipe 07 self-test completed successfully.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["encrypt", "decrypt", "self-test"], nargs="?", default="self-test")
    parser.add_argument("--in", dest="in_path")
    parser.add_argument("--out", dest="out_path")
    parser.add_argument("--key-file", help="32-byte key file (otherwise random for demo)")
    args = parser.parse_args()
    if args.command == "self-test":
        self_test()
    else:
        if not HAS_CRYPTO:
            raise SystemExit("cryptography package required")
        key = Path(args.key_file).read_bytes() if args.key_file else os.urandom(32)
        if args.command == "encrypt":
            encrypt_file(Path(args.in_path), Path(args.out_path), key)
        else:
            decrypt_file(Path(args.in_path), Path(args.out_path), key)
