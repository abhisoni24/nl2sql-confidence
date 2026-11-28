#!/usr/bin/env bash
# Stage B of scripts/reproduce.sh: Advising, features, transfer, LoRA, sampling, test suite.
# Runs on one CUDA GPU (the paper used Colab), in order, resumable (each phase leaves a marker).
#   p0 pilot gate: 7B on 40 Advising queries; if accuracy < 25%, retry with 3 few-shot
#      demos; the first variant that passes sets data.n_shot for all Advising runs.
#      If both fail, CP3_GATE_DECISION decides (the paper: advising:0, zero-shot).
#   p1 prepare Dr.Spider pair files (needed to re-analyze CP2 runs)
#   p2 Advising: 6 models + E3 sampling (scripts/run_cp2.py --plan configs/cp3_plan.yaml)
#   p3 rebuild Dr.Spider hidden-state features, re-run augment/analyze/verify for CP2 runs
#   p4 probe transfer Dr.Spider -> Advising, re-analyze, anchor robustness, summaries
#   p5 LoRA training (std, syn arms)
#   p6 LoRA evaluation on Dr.Spider and Advising (+ transfer, anchor robustness)
#   p9 (only with CP3_LATE_MODELS) the deferred models through p2-p4
#   p8 (only with --skip-e3 in the arguments) E3 sampling on the second dataset, run last;
#      with CP3_E3_SUBSET=clean_correct only the pairs whose anchor the greedy 7B run got
#      right are sampled (scripts/e3_subset.py), as in the paper
#   p10 Advising test suite (scripts/advising_test_suite.py), analysis under the ts_ok label,
#      all-pairs flip analysis under both labels
#   p7 final tables (results/final/FINAL_SUMMARY.md)
# Environment switches (scripts/reproduce.sh sets them to the paper's choices):
#   CP3_GATE_DECISION=advising:0  if neither pilot reaches the gate, use this dataset and
#                                 n_shot instead of stopping (both pilots are still run and
#                                 logged). The paper's runs used advising:0.
#   CP3_MODELS, CP3_LATE_MODELS   model lists (see below)
# Usage (detached): nohup bash scripts/run_cp3_all.sh > logs/cp3_all.log 2>&1 &
# Extra args are passed to run_cp2.py (e.g. --batch-scale 1.5).
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p logs results/.cp3
PY=python
# CP3_MODELS overrides the model list (e.g. without 14B on a 24 GB GPU); pass a matching
# "--only ..." to run_cp2 through the script arguments.
MODELS="${CP3_MODELS:-qwen2.5-coder-0.5b qwen2.5-coder-1.5b qwen2.5-coder-3b qwen2.5-coder-7b deepseek-coder-6.7b qwen2.5-coder-14b}"
EXTRA="$*"
# Batch size for the pilot's direct run_inference call (run_cp2 handles --batch-scale itself).
EXTRA_INFER=""
case " $EXTRA " in *" --batch-scale 2 "*) EXTRA_INFER="generation.batch_size=64";; esac

phase() {   # phase <name> <command...>: skip if done, stop the script on failure
  local name=$1; shift
  if [ -f "results/.cp3/$name.done" ]; then echo "[$(date +%T)] $name: already done"; return 0; fi
  echo "[$(date +%T)] $name: started"
  if "$@" > "logs/cp3_$name.log" 2>&1; then
    date +%F_%T > "results/.cp3/$name.done"; echo "[$(date +%T)] $name: done"
  else
    echo "[$(date +%T)] $name: FAILED (see logs/cp3_$name.log)"; tail -20 "logs/cp3_$name.log"; exit 1
  fi
}

p0() {   # run both pilots (their accuracy is reported in the paper), then pick a variant
  local c passed="" f
  for c in cp3_pilot_adv_qwen2.5-coder-7b_v2 cp3_pilot3shot_adv_qwen2.5-coder-7b_v2; do
    f=configs/experiment/$c.yaml
    $PY scripts/prepare_data.py --config $f && $PY scripts/run_inference.py --config $f $EXTRA_INFER \
      && $PY scripts/evaluate.py --config $f || return 1
    if $PY scripts/pilot_gate.py --config $f && [ -z "$passed" ]; then passed=$c; fi
  done
  if [ -n "$passed" ]; then
    local n=0; [ $passed = cp3_pilot3shot_adv_qwen2.5-coder-7b_v2 ] && n=3
    $PY -c "import json; json.dump({'dataset': 'advising', 'n_shot': $n, 'pilot': '$passed'}, open('results/.cp3/gate.json','w'))"
    return 0
  fi
  if [ -n "${CP3_GATE_DECISION:-}" ]; then
    local ds=${CP3_GATE_DECISION%%:*} n=${CP3_GATE_DECISION##*:}
    $PY -c "import json; json.dump({'dataset': '$ds', 'n_shot': $n, 'pilot': 'none passed; decision from CP3_GATE_DECISION'}, open('results/.cp3/gate.json','w'))"
    echo "No pilot reached the gate; using CP3_GATE_DECISION=$CP3_GATE_DECISION."
    return 0
  fi
  echo "Both pilots below threshold and CP3_GATE_DECISION is not set (the paper used advising:0)."; return 1
}

apply_gate() {   # re-applied on every start, since a fresh code bundle resets the config
  # gate.json = {"dataset": "advising", "n_shot": 0|3}; DS is the config infix.
  DS=adv; DSDATA=advising
  [ -f results/.cp3/gate.json ] || return 0
  local n; n=$($PY -c "import json; print(json.load(open('results/.cp3/gate.json'))['n_shot'])")
  sed -i "s/^  n_shot: .*/  n_shot: $n                    # set by the pilot gate (results\/.cp3\/gate.json)/" configs/data/$DSDATA.yaml
  echo "[$(date +%T)] pilot gate: dataset $DSDATA, data.n_shot = $n"
}

p1() {
  for m in $MODELS; do $PY scripts/prepare_data.py --config configs/experiment/cp2_e1_$m.yaml || return 1; done
  $PY scripts/prepare_data.py --config configs/experiment/cp2_e3_qwen2.5-coder-7b.yaml
}

p2() { local plan=configs/cp3_plan.yaml
  $PY scripts/run_cp2.py --plan $plan $EXTRA; }

p3() {
  for m in $MODELS; do
    local c=configs/experiment/cp2_e1_$m.yaml d=results/cp2_e1_$m
    [ -f $d/probe_ablation.cp2.json ] || cp $d/probe_ablation.json $d/probe_ablation.cp2.json
    [ -f $d/scores_augment.cp2.jsonl ] || cp $d/scores_augment.jsonl $d/scores_augment.cp2.jsonl
    $PY scripts/extract_features.py --config $c || return 1
    $PY scripts/augment.py --config $c || return 1
    $PY scripts/analyze.py --config $c || return 1
    for lab in exec_ok ts_ok; do $PY scripts/verify_results.py --config $c --label $lab || return 1; done
  done
  local e3=configs/experiment/cp2_e3_qwen2.5-coder-7b.yaml
  $PY scripts/add_tiebreak.py --config $e3 && $PY scripts/analyze.py --config $e3 || return 1
  $PY scripts/compare_models.py --plan configs/cp2_plan.yaml
}

p4() {
  for m in $MODELS; do
    local c=configs/experiment/cp3_${DS}_$m.yaml
    $PY scripts/probe_transfer.py --config $c --source-config configs/experiment/cp2_e1_$m.yaml || return 1
    $PY scripts/analyze.py --config $c || return 1
    $PY scripts/verify_results.py --config $c --label exec_ok || return 1
    $PY scripts/anchor_robustness.py --config $c || return 1
  done
  $PY scripts/compare_models.py --plan configs/cp3_plan.yaml
}

p5() {
  for arm in std syn; do
    $PY scripts/train_lora.py --config configs/experiment/ft_lora_${arm}_qwen2.5-coder-1.5b.yaml || return 1
  done
}

p6() {
  local plan=configs/cp3_ft_plan.yaml
  $PY scripts/run_cp2.py --plan $plan --skip-e3 $EXTRA || return 1
  for arm in std syn; do
    local c=configs/experiment/cp3_ft_${arm}_${DS}_qwen2.5-coder-1.5b.yaml
    $PY scripts/probe_transfer.py --config $c \
        --source-config configs/experiment/cp3_ft_${arm}_drs_qwen2.5-coder-1.5b.yaml || return 1
    $PY scripts/analyze.py --config $c || return 1
    $PY scripts/anchor_robustness.py --config $c || return 1
  done
  $PY scripts/compare_models.py --plan $plan
}

p8() {   # E3 sampling on the second dataset, run last when --skip-e3 is in the arguments
  local plan=configs/cp3_plan.yaml
  if [ "${CP3_E3_SUBSET:-}" = clean_correct ]; then
    $PY scripts/e3_subset.py --config configs/experiment/cp3_e3_${DS}_qwen2.5-coder-7b.yaml || return 1
  fi
  $PY scripts/run_cp2.py --plan $plan --only coder-7b ${EXTRA//--skip-e3/} || return 1
}

p9() {   # models deferred to the end (CP3_LATE_MODELS, e.g. a slow model on a small GPU)
  local saved="$MODELS" savedx="$EXTRA" pat
  pat=$(echo $CP3_LATE_MODELS | sed 's/qwen2.5-coder-//g; s/-coder-6.7b//g; s/ /,/g')
  MODELS="$CP3_LATE_MODELS"
  EXTRA=$(echo "$savedx" | sed "s/--only [^ ]*/--only $pat/")
  for m in $MODELS; do   # Dr.Spider pair files may not exist yet for late models (p1 used CP3_MODELS)
    $PY scripts/prepare_data.py --config configs/experiment/cp2_e1_$m.yaml || return 1
  done
  p2 && p3 && p4; local rc=$?
  MODELS="$saved"; EXTRA="$savedx"; return $rc
}

p10() {   # Advising test suite, ts_ok analysis, all-pairs under both labels, with and
          # without trivial-answer gold queries (CPU only)
  local runs c r
  runs=$(ls -d results/cp3_${DS}_* results/cp3_ft_*_${DS}_* 2>/dev/null | xargs -n1 basename | grep -v "_e3_")
  $PY scripts/advising_test_suite.py || return 1
  $PY scripts/advising_trivial_gold.py --config configs/experiment/cp3_adv_qwen2.5-coder-7b.yaml || return 1
  for r in $runs; do
    c=configs/experiment/$r.yaml
    [ -f results/$r/labeled.jsonl ] || continue
    $PY scripts/analyze.py --config $c 'analysis.labels=[ts_ok]' || return 1
    for lab in exec_ok ts_ok; do
      $PY scripts/all_pairs_t2s.py --config $c --label $lab || return 1
      $PY scripts/all_pairs_t2s.py --config $c --label $lab --exclude-trivial || return 1
    done
  done
}

p7() { $PY scripts/final_summary.py; }

$PY scripts/ensure_data.py > logs/cp3_ensure_data.log 2>&1 || { echo "ensure_data FAILED"; tail -20 logs/cp3_ensure_data.log; exit 1; }
phase p0_pilot_gate p0
apply_gate
phase p1_prepare_drspider p1
phase p2_advising_main p2
phase p3_drspider_features p3
phase p4_transfer_anchor p4
phase p5_lora_train p5
phase p6_lora_eval p6
[ -n "${CP3_LATE_MODELS:-}" ] && phase p9_late_models p9
case " $EXTRA " in *" --skip-e3 "*) phase p8_e3_sampling p8;; esac
[ "$DS" = adv ] && phase p10_advising_extras p10
phase p7_final p7
echo "[$(date +%T)] ALL CP3 PHASES DONE"
