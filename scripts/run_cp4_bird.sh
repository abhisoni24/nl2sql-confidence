#!/usr/bin/env bash
# Second dataset (BIRD-Persona) on one CUDA GPU, in order, resumable (each phase leaves a
# marker in results/.cp4/). Needs data/raw/bird_persona/dev.jsonl (gated, see
# src/nl2sql_conf/bird_persona.py); the BIRD databases are downloaded by prepare_data.py.
#   b0 pilot: Qwen 7B on 100 tasks; stop unless accuracy on original questions >= 25%
#   b1 six models (scripts/run_cp2.py --plan configs/cp4_bird_plan.yaml --skip-e3), generated
#      without hidden states (capturing them during generation was 3x slower on an L4)
#   b1f hidden-state features by one teacher-forced pass (scripts/extract_features.py), then
#      augment / analyze / verify again so the probes are fitted
#   b2 the two LoRA arms (configs/cp4_ft_plan.yaml; adapters from results/ft_lora_*)
#   b3 sampling agreement for Qwen 7B on the pairs whose original it answered correctly
# Usage: bash scripts/run_cp4_bird.sh [extra run_cp2.py args, e.g. --only coder-7b]
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p logs results/.cp4
PY=python
EXTRA="$*"

phase() {   # phase <name> <command...>: skip if done, stop the script on failure
  local name=$1; shift
  if [ -f results/.cp4/$name.done ]; then echo "[$(date +%T)] $name: already done"; return 0; fi
  echo "[$(date +%T)] $name: started"
  if "$@" > logs/cp4_$name.log 2>&1; then
    date +%F_%T > results/.cp4/$name.done; echo "[$(date +%T)] $name: done"
  else
    echo "[$(date +%T)] $name: FAILED (see logs/cp4_$name.log)"; exit 1
  fi
}

b0() {
  local c=configs/experiment/cp4_pilot_bird_qwen2.5-coder-7b.yaml
  $PY scripts/prepare_data.py --config $c && $PY scripts/run_inference.py --config $c \
    && $PY scripts/evaluate.py --config $c || return 1
  $PY - <<'PYEOF'
import json, sys
lab = {json.loads(l)["uid"]: json.loads(l) for l in open("results/cp4_pilot_bird_qwen2.5-coder-7b/labeled.jsonl")}
pairs = [json.loads(l) for l in open("data/processed/cp4_pilot_bird_qwen2.5-coder-7b/pairs.jsonl")]
orig = {p["clean_uid"] for p in pairs}
acc = {s: sum(lab[p["perturbed_uid"]]["exec_ok"] for p in pairs if p["set_name"] == s) /
          max(1, sum(p["set_name"] == s for p in pairs)) for s in ("bird_novice", "bird_expert")}
a0 = sum(lab[u]["exec_ok"] for u in orig) / len(orig)
res = {"accuracy_original": a0, **{f"accuracy_{k}": v for k, v in acc.items()}, "gate": 0.25,
       "passed": a0 >= 0.25}
json.dump(res, open("results/.cp4/gate.json", "w"), indent=1); print(res)
sys.exit(0 if res["passed"] else 1)
PYEOF
}
b1() { $PY scripts/run_cp2.py --plan configs/cp4_bird_plan.yaml --skip-e3 $EXTRA features.enabled=false; }
b1f() {
  local runs r
  runs=$(ls -d results/cp4_bird_* 2>/dev/null | xargs -n1 basename | grep -v "_e3_")
  for r in $runs; do
    [ -f results/$r/labeled.jsonl ] || continue
    if [ ! -f results/$r/.done_features ]; then
      $PY scripts/extract_features.py --config configs/experiment/$r.yaml || return 1
      date +%F_%T > results/$r/.done_features
      rm -f results/$r/.done_augment results/$r/.done_analyze results/$r/.done_verify
    fi
  done
  $PY scripts/run_cp2.py --plan configs/cp4_bird_plan.yaml --skip-e3 $EXTRA features.enabled=false
}
b2() {
  $PY scripts/run_cp2.py --plan configs/cp4_ft_plan.yaml --skip-e3 ${EXTRA//--only*/} features.enabled=false || return 1
  local r
  for r in cp4_ft_std_bird_qwen2.5-coder-1.5b cp4_ft_syn_bird_qwen2.5-coder-1.5b; do
    if [ ! -f results/$r/.done_features ]; then
      $PY scripts/extract_features.py --config configs/experiment/$r.yaml || return 1
      date +%F_%T > results/$r/.done_features
      rm -f results/$r/.done_augment results/$r/.done_analyze results/$r/.done_verify
    fi
  done
  $PY scripts/run_cp2.py --plan configs/cp4_ft_plan.yaml --skip-e3 ${EXTRA//--only*/} features.enabled=false
}
b3() {
  local c=configs/experiment/cp4_e3_bird_qwen2.5-coder-7b.yaml
  $PY scripts/e3_subset.py --config $c || return 1
  $PY scripts/run_cp2.py --plan configs/cp4_bird_plan.yaml --only coder-7b ${EXTRA//--skip-e3/}
}

phase b0_pilot b0
phase b1_models b1
phase b1f_features b1f
phase b2_lora b2
phase b3_sampling b3
echo "[$(date +%T)] CP4_ALL_DONE"
