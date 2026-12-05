# Fast-Weight Foundations

## Why Fast Weights Matter for Security

Modern linear Transformers and DeltaNet-style models maintain a large, mutable runtime state (the fast-weight matrix). This state:

- Can be larger than the static checkpoint  
- Encodes information from the current context  
- Is a high-value target for extraction or poisoning  

Protecting only the static weights leaves this surface open.

## Correspondence (Theorem 1.1)

```
Linear attention update          Fast Weight Programmer
─────────────────────            ──────────────────────
W ← W + v kᵀ                     associative write
output = W q                     readout
```

DeltaNet adds an error-corrective term that improves capacity but does not change the fundamental need for integrity protection of W.

## Practical Protection Approach

1. Maintain a MAC key inside the TEE.  
2. After every (or every 1/f) update, compute  
   \(\tau_t = \mathrm{MAC}_K(k_t, v_t, \beta_t, W_{t-1}, W_t)\).  
3. Chain the tags: \(H_t = H(H_{t-1} \| \tau_t)\).  
4. On verification failure → halt and attest (Plane 5).

See Recipe 10 and Recipe 12 for concrete implementations and measured overhead.
