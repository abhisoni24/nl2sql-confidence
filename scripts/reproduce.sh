#!/usr/bin/env bash
# One-command replication of every number, table and figure in the paper.
#
#   bash scripts/reproduce.sh            # GPU with >= 40 GB (runs all six models)
#   bash scripts/reproduce.sh --gpu 24   # 24 GB GPU: smaller batches, Qwen-14B skipped
#   bash scripts/reproduce.sh --dry-run  # print the stages and exit
#
# Stages (each one resumes from markers, so re-running after an interruption continues):
#   0  environment record (results/environment.json), unit tests, data download + checksums
#   A  Dr.Spider: greedy generation with hidden states for six models, test-suite labels,
#      probes, Platt scaling, analysis; sampling (k = 10) for Qwen 7B on the synonym sets
#      -> scripts/run_cp2.py --plan configs/cp2_plan.yaml
#   B  Advising, feature rebuild, probe transfer, LoRA arm, Advising sampling subset,
#      Advising test suite, all-pairs analysis, final tables
#      -> scripts/run_cp3_all.sh (phases p0 to p10, then p7)
#   C  paper figures (scripts/make_figures.py) and the Section V numbers (scripts/analysis_numbers.py)
#
# Seeds are fixed in the configs (seed 42 everywhere; anchor seeds 0 to 4 for the
# robustness check); see REPRODUCE.md for hardware, software versions and expected runtimes.
set -euo pipefail
cd "$(dirname "$0")/.."

GPU=40
DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --gpu) GPU="$2"; shift 2;;
    --dry-run) DRY=1; shift;;
    *) echo "unknown argument: $1"; exit 2;;
  esac
done

ALL_MODELS="qwen2.5-coder-0.5b qwen2.5-coder-1.5b qwen2.5-coder-3b qwen2.5-coder-7b deepseek-coder-6.7b qwen2.5-coder-14b"
if [ "$GPU" -ge 40 ]; then
  # Default batch sizes; the out-of-memory backoff halves a batch when needed.
  BATCH=""; SAMPLING=""; MODELS="$ALL_MODELS"; ONLY=""
else
  # What the paper's Advising runs used on a 24 GB L4. Qwen-14B (about 30 GB in bf16)
  # does not fit; run it later on a larger GPU with the same commands and markers.
  BATCH="--batch-scale 0.25"; SAMPLING="sampling.prompts_per_batch=1 sampling.k_chunk=5"
  MODELS="qwen2.5-coder-0.5b qwen2.5-coder-1.5b qwen2.5-coder-3b qwen2.5-coder-7b deepseek-coder-6.7b"
  ONLY="--only 0.5b,1.5b,3b,coder-7b,deepseek"
fi

run() { echo "+ $*"; [ $DRY = 1 ] || "$@"; }
mkdir -p logs results

echo "== stage 0: environment, tests, data"
run python scripts/env_report.py --out results/environment.json
run python -m pytest -q
run python scripts/ensure_data.py

echo "== stage A: Dr.Spider (configs/cp2_plan.yaml)"
# shellcheck disable=SC2086
run python scripts/run_cp2.py --plan configs/cp2_plan.yaml $ONLY $BATCH $SAMPLING

echo "== stage B: Advising, features, transfer, LoRA, sampling subset, test suite, tables"
# shellcheck disable=SC2086
run env CP3_MODELS="$MODELS" CP3_GATE_DECISION=advising:0 CP3_E3_SUBSET=clean_correct \
    bash scripts/run_cp3_all.sh $ONLY --skip-e3 $BATCH $SAMPLING

echo "== stage C: figures and Section V numbers"
run python scripts/make_figures.py --results results --data data/processed --out results/final/figures
run python scripts/analysis_numbers.py --results results --data data/processed
echo "== done: tables in results/final/FINAL_SUMMARY.md, figures in results/final/figures/"
