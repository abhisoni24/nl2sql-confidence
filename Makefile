# Shortcuts. The whole paper: make reproduce. One experiment end to end:
#   make run EXP=configs/experiment/<name>.yaml
# Extra config overrides:                      make infer ARGS="generation.batch_size=2"
EXP  ?= configs/experiment/cp2_e1_qwen2.5-coder-0.5b.yaml
PY   ?= python
ARGS ?=

.PHONY: env test data infer eval analyze verify run smoke cp2-status reproduce figures

env:      ## create the conda environment
	conda env create -f environment.yml

test:     ## unit tests
	$(PY) -m pytest -q

data:     ## download, verify, sample pairs
	$(PY) scripts/prepare_data.py --config $(EXP) $(ARGS)

infer:    ## generate SQL + token confidences (resumable)
	$(PY) scripts/run_inference.py --config $(EXP) $(ARGS)

eval:     ## execution-match labels
	$(PY) scripts/evaluate.py --config $(EXP) $(ARGS)

analyze:  ## metrics, figures, SUMMARY.md
	$(PY) scripts/analyze.py --config $(EXP) $(ARGS)

verify:   ## independent re-check of headline numbers
	$(PY) scripts/verify_results.py --config $(EXP) $(ARGS)

run: data infer eval analyze verify  ## one experiment (EXP) end to end

smoke:     ## quick GPU check: every Dr.Spider and Advising stage on 0.5B, a few questions
	$(PY) scripts/run_cp2.py --plan configs/cp2_plan_smoke.yaml $(ARGS)
	$(PY) scripts/run_cp2.py --plan configs/cp3_plan_smoke.yaml $(ARGS)

cp2-status: ## progress table for the Dr.Spider plan
	$(PY) scripts/run_cp2.py --status $(ARGS)

reproduce: ## the whole paper, one command (GPU >= 40 GB; make reproduce GPU=24 otherwise)
	bash scripts/reproduce.sh --gpu $(or $(GPU),40)

figures:   ## paper figures from results/
	$(PY) scripts/make_figures.py --results results --data data/processed --out results/final/figures

