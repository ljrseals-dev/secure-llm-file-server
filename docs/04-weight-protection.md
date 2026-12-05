# Weight Protection

## Layered Approach

1. **Format hygiene** – reject pickle; require safetensors.  
2. **Content hashing** – SHA-256 / BLAKE3 of every tensor.  
3. **Merkle tree** – root committed to an external log or transparency service.  
4. **Encryption** – AES-256-GCM with keys derived via HKDF; anti-rollback counters.  
5. **Spectral truncation / LoRA-style adapters** (optional) – reduce the attack surface of full-rank weights.  
6. **Runtime** – never leave plaintext weights outside a TEE when confidentiality is required.

## Why “Just Encrypt the File” Fails (Theorem 3.2)

Standard inference requires the weights to be present in GPU memory in plaintext (or in a form the GPU can use). An adversary who can read that memory wins. Therefore:

- At-rest encryption protects against disk theft and supply-chain inspection.  
- Confidential Computing (Plane 2) is required for protection *during* inference.  
- Integrity checking (Plane 3) is required when confidentiality is secondary to detectability.

## Recipe Mapping

- Recipe 03 – artifact auditor (format + hash checks)  
- Recipe 07 – safetensors encryption / decryption with anti-rollback  
- Recipe 08 – confidential-computing deployment that keeps weights inside the attested environment
