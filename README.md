# Secure LLM Full Stack

**Five-Plane Architecture · Fast-Weight Integrity · Confidential Computing · Complete Manual**

A self-contained engineering package that operationalizes the research in *Secure LLM Engineering with Fast-Weight Foundations* (Seals & Seals, 2026).  

It delivers:

- The complete **Five-Plane Reference Architecture**
- Formal theorems (re-stated with proofs sketches)
- 12 practical recipes (Python + Kubernetes/Compose)
- ASCII diagrams
- A detailed operator manual covering all 7 primary use cases
- Client-side vs architectural integration guidance

This is **not** a drop-in SaaS. It is a research-grade, production-oriented foundation for self-hosted LLMs that require strong confidentiality, weight protection, runtime integrity, and observability.

## Quick Start

```bash
# 1. Extract / clone
cd secure-llm-full-stack

# 2. Run self-tests (skips torch-dependent tests if torch not installed)
bash assets/run_selftests.sh

# 3. Read the manual
open docs/MANUAL.md          # or cat / less

# 4. Explore the five-plane architecture
cat docs/05-five-plane-architecture.md
cat diagrams/17-five-plane-architecture.txt
```

## Repository Layout

```
secure-llm-full-stack/
├── README.md
├── LICENSE
├── docs/
│   ├── MANUAL.md                        # Full operator & integration manual
│   ├── 00-frontmatter.md
│   ├── 01-theorems.md                   # Formal results + proof sketches
│   ├── 02-threat-model.md
│   ├── 03-fast-weight-foundations.md
│   ├── 04-weight-protection.md
│   ├── 05-five-plane-architecture.md
│   ├── 06-use-cases.md                  # All 7 use cases mapped
│   ├── 07-client-vs-architectural.md    # Client-style vs prompt vs five-plane
│   └── open-problems.md
├── code/
│   ├── recipe_01_deltanet_fwp.py
│   ├── recipe_02_moe_scaling.py
│   ├── recipe_03_artifact_auditor.py
│   ├── recipe_04_telemetry_collector.py
│   ├── recipe_05_secure_diagnostic_agent.py
│   ├── recipe_06_token_telemetry_schema.py
│   ├── recipe_07_safetensors_encryption.py
│   ├── recipe_08_vllm_cc_deployment.yaml
│   ├── recipe_09_vllm_security_metrics.py
│   ├── recipe_10_integrity_checked_deltanet.py
│   ├── recipe_11_end_to_end_manifest.yaml
│   ├── recipe_11_sidecar.py
│   ├── recipe_11_smoke_test.py
│   └── recipe_12_integrity_benchmark.py
├── diagrams/                            # ASCII engineering diagrams
├── assets/
│   ├── run_selftests.sh
│   ├── token_telemetry.schema.json
│   ├── Dockerfile.sidecar
│   └── docker-compose.dev.yaml
└── logs/
    └── execution-notes.md
```

## The Seven Use Cases (activated together)

1. Self-hosted / on-prem LLM serving with strong confidentiality  
2. Protection of proprietary model weights  
3. Research & hardening of linear / fast-weight architectures  
4. Observable, diagnosable, hardened inference stacks  
5. Confidential Computing deployments (TDX + NVIDIA CC)  
6. Supply-chain & artifact security for model distribution  
7. Academic / first-principles study of LLM security  

All seven are simultaneously addressed by the Five-Plane design (see `docs/06-use-cases.md` and `docs/05-five-plane-architecture.md`).

## Citation

```
Seals, L. J., Jr., & Seals, L. S. (2026).
Secure LLM Engineering with Fast-Weight Foundations.
Double-PhD Level Research Monograph.

This package: Secure LLM Full Stack (2026) – operational synthesis and recipes.
```

## License

MIT – see `LICENSE`.

## Important Notice

This is a research and engineering foundation. It is **not** production-certified security software. Always perform your own threat modeling, penetration testing, and compliance review before deploying with real sensitive data or model weights.
