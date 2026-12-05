# Threat Model for Self-Hosted LLMs

## Assets

- Static model weights (safetensors / checkpoints)  
- Runtime fast-weight / attention state  
- User prompts and retrieved context  
- Generated outputs  
- Telemetry and diagnostic data  
- Cryptographic keys (encryption, MAC, attestation)

## Adversaries

1. **External network adversary** – can observe and inject traffic.  
2. **Compromised host / privileged process** – can read GPU memory, process memory, or filesystem.  
3. **Malicious or compromised model consumer** – can issue arbitrary prompts and observe outputs.  
4. **Supply-chain adversary** – can tamper with model artifacts before they reach the deployment.  
5. **Insider with diagnostic access** – can query monitoring endpoints.

## Security Goals

| Goal                        | Plane primarily responsible |
|----------------------------|-----------------------------|
| Confidentiality of weights | 1 + 2                       |
| Integrity of weights       | 1                           |
| Confidentiality of prompts | 2                           |
| Integrity of runtime state | 3                           |
| Detectability of tampering | 3 + 4                       |
| Containment after detection| 5                           |
| Auditability               | 4                           |

## Non-Goals (explicitly out of scope for this package)

- Prompt-injection resistance of the model itself (treated as an untrusted component).  
- Training-time poisoning defenses.  
- Differential privacy of training data.  
- Formal verification of the entire inference engine.

## Assumptions

- The TEE and GPU confidential computing hardware behave according to their published security claims.  
- MAC keys and attestation roots are protected by the TEE or by a separate HSM.  
- Operators follow the deployment manifests and do not disable integrity checks for convenience.
