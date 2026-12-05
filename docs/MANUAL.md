# Secure LLM Full Stack – Operator Manual

## 1. Purpose

This manual tells you how to take the research package and turn it into a running, measurable system that simultaneously satisfies the seven primary use cases.

## 2. Prerequisites

- Linux host (or Kubernetes cluster) with Docker  
- Python 3.10+  
- Optional but recommended: NVIDIA GPU with Confidential Computing support + Intel TDX (or equivalent)  
- `pip install -r requirements.txt` (create from the recipe imports if needed)

## 3. Installation & Self-Test

```bash
cd secure-llm-full-stack
bash assets/run_selftests.sh
```

Torch-dependent tests are skipped automatically when `torch` is absent.

## 4. Reading Order for New Operators

1. `docs/00-frontmatter.md`  
2. `docs/02-threat-model.md`  
3. `docs/05-five-plane-architecture.md`  
4. `docs/06-use-cases.md`  
5. `docs/07-client-vs-architectural.md`  
6. `docs/01-theorems.md` (for the formal backbone)  
7. Individual recipes as needed

## 5. Bringing Up the Full Stack

### Step A – Artifact plane
```bash
python code/recipe_03_artifact_auditor.py --path /models/my-model
python code/recipe_07_safetensors_encryption.py encrypt --in model.safetensors --out model.enc
```

### Step B – Telemetry plane
```bash
python code/recipe_06_token_telemetry_schema.py   # validates schema
python code/recipe_09_vllm_security_metrics.py    # example metrics emitter
```

### Step C – Compute plane (Confidential Computing)
```bash
kubectl apply -f code/recipe_08_vllm_cc_deployment.yaml
# or for local dev:
docker compose -f assets/docker-compose.dev.yaml up
```

### Step D – Runtime integrity (if using DeltaNet / linear models)
```bash
python code/recipe_10_integrity_checked_deltanet.py
python code/recipe_12_integrity_benchmark.py
```

### Step E – End-to-end + containment
```bash
kubectl apply -f code/recipe_11_end_to_end_manifest.yaml
python code/recipe_11_smoke_test.py
```

## 6. Day-2 Operations

- Monitor Plane 4 metrics and SIEM alerts.  
- On integrity failure (Plane 3) the sidecar (Recipe 11) should halt the inference process and capture forensic state.  
- Rotate MAC and encryption keys according to your policy; anti-rollback counters prevent old encrypted artifacts from being re-introduced.  
- Re-run the artifact auditor on every new model version before it enters the serving path.

## 7. Measuring Overhead

Recipe 12 reports the cost of fast-weight MAC chaining. Typical numbers from the original research: 3–5 % for \(f \ge 0.9\) up to 8 k tokens. Re-benchmark on your hardware.

## 8. Extending the Stack

- Add new telemetry fields by extending `assets/token_telemetry.schema.json`.  
- Replace the example MAC implementation with a hardware-backed one if available.  
- Integrate an external transparency log for Merkle roots (Plane 1).

## 9. What This Package Does *Not* Provide

- Automatic prompt-injection defense beyond basic filtering.  
- Training-time security.  
- Guarantees against side-channels that the underlying TEE does not claim to close.  
- Legal or compliance certification.

## 10. Support & Contribution

Treat this as a living engineering artifact. Improvements to recipes, additional diagrams, and stronger formal proofs are welcome under the MIT license.
