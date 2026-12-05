# Five-Plane Reference Architecture

## Overview

The architecture decomposes secure LLM serving into five largely independent planes. Each plane has a narrow interface to the others, so that a failure or compromise in one plane does not automatically collapse the rest (Theorem 11.1).

```
┌─────────────────────────────────────────────────────────────┐
│                     Plane 5 – Response                       │
│          Containment · Forensics · Automated Halt            │
└────────────────────────────┬────────────────────────────────┘
                             │ alerts / halt signals
┌────────────────────────────▼────────────────────────────────┐
│                     Plane 4 – Telemetry                      │
│     Token schema · Quality gating · SIEM · Audit logs        │
└────────────────────────────┬────────────────────────────────┘
                             │ metrics / integrity signals
┌────────────────────────────▼────────────────────────────────┐
│                 Plane 3 – Runtime Integrity                  │
│          Fast-weight MAC chaining · Halt-on-failure          │
└────────────────────────────┬────────────────────────────────┘
                             │ verified state
┌────────────────────────────▼────────────────────────────────┐
│                     Plane 2 – Compute                        │
│     TEE-GPU (TDX + NVIDIA CC) · Attested key release         │
└────────────────────────────┬────────────────────────────────┘
                             │ decrypted weights (inside TEE)
┌────────────────────────────▼────────────────────────────────┐
│                     Plane 1 – Artifact                       │
│  Safetensors · Signing · Merkle · Encryption · Anti-rollback │
└─────────────────────────────────────────────────────────────┘
```

## Plane Responsibilities

| Plane | Key artifacts / components | Failure mode if compromised |
|-------|----------------------------|-----------------------------|
| 1 Artifact | Encrypted safetensors, signatures, Merkle root | Tampered weights can be loaded (but Plane 2/3 may still detect) |
| 2 Compute | Attested TEE-GPU environment | Confidentiality of weights & prompts lost |
| 3 Runtime Integrity | MAC chain over fast weights | Silent modification of runtime state possible |
| 4 Telemetry | Schema, emitters, SIEM rules | Blindness to attacks; forensic gaps |
| 5 Response | Containment scripts, forensic capture | Delayed or missing reaction to detected incidents |

## Composition Rules

1. Keys used by Plane 1 encryption are released only after successful attestation of Plane 2.  
2. Plane 3 MAC keys live inside the same TEE as Plane 2.  
3. Plane 4 receives only integrity signals and privacy-preserving aggregates, never raw prompts by default.  
4. Plane 5 can force a halt of Planes 2 and 3; it cannot be overridden by the model process.

## Deployment Entry Point

See `code/recipe_11_end_to_end_manifest.yaml` and `code/recipe_11_sidecar.py`.
