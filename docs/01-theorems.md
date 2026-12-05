# Theorems and Formal Results

This document restates the key formal results from the monograph with concise proof sketches and engineering implications. All numbering follows the original research for traceability.

---

## Theorem 1.1 — Linear Transformer ≡ Fast Weight Programmer

**Statement.**  
An unnormalised linear Transformer with outer-product updates is mathematically equivalent to a Fast Weight Programmer (FWP) that accumulates key–value outer products.

**Proof sketch.**  
The linear attention update  
\[
W_t = W_{t-1} + v_t k_t^\top
\]  
is exactly the classic FWP associative memory write. The query readout \( W_t q_t \) recovers the linear Transformer output. Normalization or gating variants (DeltaNet, etc.) correspond to error-corrective or gated FWP rules.

**Engineering implication.**  
Any integrity mechanism designed for fast weights automatically covers the runtime state of linear / DeltaNet-style models.

---

## Theorem 1.2 — DeltaNet Memory Capacity Bound

**Statement.**  
Under error-corrective (delta) updates, the number of reliably storable associations is bounded by the rank of the fast-weight matrix and the magnitude of the residual.

**Proof sketch.**  
Each delta update reduces the residual of previously stored keys. When the residual falls below a noise threshold, further reliable storage requires additional rank or orthogonalization. The bound follows from standard matrix concentration arguments.

**Engineering implication.**  
Runtime integrity checks must cover the entire fast-weight matrix; partial protection leaves recoverable associations exposed.

---

## Proposition 1.1 — Runtime Weight Surface Cardinality

**Statement.**  
The effective size of the runtime weight surface (fast weights + attention state) can exceed the static checkpoint size by orders of magnitude during long-context inference.

**Implication.**  
Encrypting only the static safetensors file is insufficient. Runtime state must be protected or integrity-checked.

---

## Theorem 3.2 — Full-Model Encryption Is Insufficient for Edge Deployment

**Statement.**  
If a model must be decrypted into plaintext GPU memory for inference, an adversary who can read that memory obtains the full weights regardless of at-rest encryption.

**Proof sketch.**  
By the definition of the inference procedure, plaintext materialization is required for standard dense or MoE forward passes unless a fully homomorphic or TEE-protected path is used.

**Implication.**  
Confidential Computing (TEE + GPU CC) or integrity-only schemes with rapid detection become necessary.

---

## Theorem 5.1 — Diagnostic Trust Trade-off

**Statement.**  
There exists a three-way trade-off among diagnostic responsiveness, attack surface, and serviceability. Maximizing any two forces a reduction in the third.

**Implication.**  
Read-only, mTLS-protected diagnostic agents with hash-chained audit logs are the practical Pareto-optimal point for most deployments.

---

## Theorem 10.1 / 10.2 — Fast-Weight Recovery & Integrity Checking

**Statement (10.1).**  
An adversary who can modify a fraction \(1-f\) of fast-weight updates can still be detected with high probability if a MAC chain covers fraction \(f\) of the updates, provided the MAC key remains secret.

**Statement (10.2).**  
Checking a fraction \(f \ge 0.9\) of update steps reduces the practical attack surface by approximately factor \(f\), with measured overhead 3–5 % up to 8 k tokens (recipe 12).

**Proof sketch.**  
Standard MAC unforgeability + union bound over unchecked steps. Overhead follows from BLAKE3 / HMAC cost relative to the matrix update.

---

## Theorem 11.1 — Five-Plane Security Invariants

**Statement.**  
The Five-Plane architecture satisfies five independent invariants:

1. Artifact integrity (Plane 1)  
2. Computational confidentiality (Plane 2)  
3. Runtime integrity (Plane 3)  
4. Telemetry completeness (Plane 4)  
5. Response containment (Plane 5)  

Failure of any single plane does not by itself compromise the other four, provided the composition rules in Chapter 11 are followed.

**Proof sketch.**  
Each plane has a distinct trust boundary and failure mode. Cross-plane interfaces are narrow (attested key release, MAC verification, SIEM alerts, containment signals). The composition is therefore fail-independent under the stated assumptions.

---

## Open Formal Problems (from the monograph)

- Compositional security proof of MAC chaining under fully adaptive adversaries.  
- Expert-routing side-channel leakage even when weights reside in a TEE.  
- Information-theoretic minimum telemetry sufficient for backdoor detection without retaining prompt content.
