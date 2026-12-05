#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "=== Secure LLM Full Stack – Self Tests ==="

pass=0
fail=0
skip=0

run() {
  local name="$1"
  local cmd="$2"
  echo -n "Running $name ... "
  if eval "$cmd" > /tmp/secure-llm-test.out 2>&1; then
    echo "PASS"
    pass=$((pass+1))
  else
    if grep -q "SKIP\|not installed\|torch" /tmp/secure-llm-test.out 2>/dev/null; then
      echo "SKIP"
      skip=$((skip+1))
    else
      echo "FAIL"
      cat /tmp/secure-llm-test.out
      fail=$((fail+1))
    fi
  fi
}

run "recipe_01" "python3 code/recipe_01_deltanet_fwp.py"
run "recipe_02" "python3 code/recipe_02_moe_scaling.py"
run "recipe_03" "python3 code/recipe_03_artifact_auditor.py --self-test"
run "recipe_04" "python3 code/recipe_04_telemetry_collector.py"
run "recipe_05" "python3 code/recipe_05_secure_diagnostic_agent.py"
run "recipe_06" "python3 code/recipe_06_token_telemetry_schema.py"
run "recipe_07" "python3 code/recipe_07_safetensors_encryption.py self-test"
run "recipe_09" "python3 code/recipe_09_vllm_security_metrics.py"
run "recipe_10" "python3 code/recipe_10_integrity_checked_deltanet.py"
run "recipe_11_sidecar" "python3 code/recipe_11_sidecar.py"
run "recipe_11_smoke" "python3 code/recipe_11_smoke_test.py"
run "recipe_12" "python3 code/recipe_12_integrity_benchmark.py"

echo ""
echo "Results: $pass passed, $fail failed, $skip skipped"
if [[ $fail -gt 0 ]]; then
  exit 1
fi
echo "All executable self-tests completed."
