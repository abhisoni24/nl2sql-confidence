# Replication guide

This repository is the replication package for the paper

> **Does Model Confidence Track Perturbation-Induced Failures? A Paired Study of Selective
> Prediction for Text-to-SQL.** Abhishek Soni and Shubham Harale, University of Illinois Chicago.

It regenerates every number, table and figure in the paper from public data and public models.
Final tables: `results/final/`. Figures: `results/final/figures/`. The LaTeX sources of the paper are not part of this repository.

## 1. One command

```bash
conda env create -f environment.yml && conda activate nl2sql-conf   # or: pip install -r requirements.txt && pip install -e .
bash scripts/reproduce.sh            # one GPU with >= 40 GB: all six models
bash scripts/reproduce.sh --gpu 24   # one 24 GB GPU: everything except Qwen2.5-Coder-14B
bash scripts/reproduce.sh --dry-run  # list the stages without running them
```

The conda file installs a CPU build of PyTorch; on a GPU machine install the CUDA build that matches your driver (https://pytorch.org) before running. Every stage leaves a marker, so after an interruption the same command resumes where it stopped.
On Google Colab, use the system Python and `pip install -r colab/requirements-colab.txt && pip install -e . --no-deps && pip uninstall -y torchao` (Colab's preinstalled `torchao` breaks `peft`).

## 2. What the stages do

| stage | command (run by `scripts/reproduce.sh`) | produces |
|---|---|---|
| 0 | `scripts/env_report.py`, `pytest`, `scripts/ensure_data.py` | `results/environment.json`; data under `data/raw/` (checksummed) |
| A | `scripts/run_cp2.py --plan configs/cp2_plan.yaml` | Dr.Spider runs `results/cp2_e1_<model>/` (six models) and `results/cp2_e3_qwen2.5-coder-7b/` (sampling) |
| B | `scripts/run_cp3_all.sh --skip-e3` with `CP3_GATE_DECISION=advising:0 CP3_E3_SUBSET=clean_correct` | phases below |
| B p0 | pilot gate: Qwen 7B on 40 Advising queries, zero-shot and 3-shot | `results/cp3_pilot*_v2/`, `results/.cp3/gate.json` |
| B p1 | Dr.Spider pair files | `data/processed/cp2_*` |
| B p2 | Advising greedy runs, six models | `results/cp3_adv_<model>/` |
| B p3 | rebuild Dr.Spider hidden-state features (teacher forcing), probes, re-analysis | `results/cp2_e1_<model>/analysis_*`, `results/cp2_summary/` |
| B p4 | probe transfer Dr.Spider to Advising, anchor-seed robustness | `scores_transfer.jsonl`, `anchor_robustness.md` |
| B p5 | LoRA training, standard and rewording arms | `results/ft_lora_{std,syn}_qwen2.5-coder-1.5b/` |
| B p6 | LoRA evaluation on Dr.Spider and Advising | `results/cp3_ft_{std,syn}_{drs,adv}_qwen2.5-coder-1.5b/` |
| B p8 | Advising sampling for Qwen 7B on the clean-correct subset (`scripts/e3_subset.py`) | `results/cp3_e3_adv_qwen2.5-coder-7b/` |
| B p10 | Advising test suite, analysis under the test-suite label, all-pairs flip analysis with and without trivial-answer gold queries | `ts_advising*.json*`, `analysis_ts_ok/`, `all_pairs*.json` (`*_nontrivial` without them), `results/final/advising_test_suite.md`, `results/final/advising_trivial_gold.json` |
| B p7 | final tables | `results/final/FINAL_SUMMARY.md`, `cross_dataset.csv`, `lora.csv` |
| C | `scripts/make_figures.py`, `scripts/analysis_numbers.py` | `results/final/figures/fig_*.pdf`, Section V numbers on stdout |

`scripts/verify_results.py` recomputes the headline numbers of every run independently and exits
with an error on any mismatch; the pipeline calls it after each analysis.

## 3. Where each paper item comes from

| paper item | file | made by |
|---|---|---|
| Table I (data) | `data/processed/cp3_adv_*/group_stats.json`, `data/processed/cp2_e1_*/pairs.jsonl` | `prepare_data.py` |
| Table II (signals) | `configs/experiment/_cp2_common.yaml`, `_cp3_advising_common.yaml` | |
| Fig. 1 (example pair) | `results/cp2_e1_qwen2.5-coder-7b/labeled.jsonl` (`p_gm`) | drawn by hand (TikZ) from these values |
| Fig. 2 (protocol) | | schematic drawn by hand (TikZ), no data |
| Fig. 3, Table III | `results/final/FINAL_SUMMARY.md` sections 1 and 5b; `results/cp2_e1_*/analysis_*/metrics.json` | `final_summary.py`, `make_figures.py` |
| Table IV (length) | `FINAL_SUMMARY.md` section 2 | `analyze.py` |
| Fig. 4 (risk-coverage) | `metrics.json` (`selective`), `labeled.jsonl`, `scores_augment.jsonl` | `make_figures.py` |
| Table V (LoRA) | `FINAL_SUMMARY.md` section 6, `all_pairs.json` | `final_summary.py` |
| Table VI (sampling) | `FINAL_SUMMARY.md` section 7 | `score_consistency.py`, `add_tiebreak.py`, `analyze.py` |
| Advising test suite | `results/final/advising_test_suite.md` | `advising_test_suite.py`, `all_pairs_t2s.py --label ts_ok` |
| Section V-E (manual audit of flips) | `results/final/flip_audit.csv` (50 Dr.Spider and 50 Advising flips of Qwen 7B, with categories) | sample drawn by `flip_audit_sample.py` (seed 0); categories assigned by reading each item |
| Section V-E (Advising without trivial-answer queries) | `results/final/advising_trivial_gold.json`, `results/<run>/all_pairs*_nontrivial.json` | `advising_trivial_gold.py`, `all_pairs_t2s.py --exclude-trivial` |
| Fig. 5 and Section V numbers | | `scripts/make_figures.py`, `scripts/analysis_numbers.py` |
| probe ablation, per-set tables | `results/cp2_e1_*/probe_ablation.json`, `results/cp2_summary/<label>/` | `augment.py`, `compare_models.py` |

## 4. Hardware we used

| work | hardware | approximate time |
|---|---|---|
| Stage A (Dr.Spider, six models, sampling) | Google Colab, one NVIDIA A100 | several GPU hours |
| Stage B for 0.5B to 7B and DeepSeek, feature rebuild, LoRA, Advising sampling | Google Colab, one NVIDIA L4 (24 GB), 12 vCPU, 52 GB RAM; `--batch-scale 0.25`, `sampling.prompts_per_batch=1 sampling.k_chunk=5` | about 18 hours (Advising greedy 4.7 h for four Qwen models and 5.2 h for DeepSeek, feature rebuild 1.1 h, LoRA 2 x 66 min, LoRA evaluation 2.3 h, sampling subset 1.3 h) |
| Stage B for Qwen-14B (Advising and its Dr.Spider features) | Google Colab, one NVIDIA A100 (40 GB), `generation.batch_size=4` | about 2 hours |
| Advising test suite, all-pairs, final tables, figures | CPU (4 cores) | about 15 minutes |

Qwen2.5-Coder-14B needs about 30 GB in bf16, so it requires a 40 GB GPU. Everything else fits on 24 GB.

## 5. Software

* Environment files: `environment.yml` (conda), `requirements.txt` (pip), `colab/requirements-colab.txt` (Colab).
* Versions used for the GPU runs (Colab image of November 2026): Python 3.13, transformers 5.22.1
  (pinned), peft 0.21.2 (recorded in `results/ft_lora_*/adapter/adapter_config.json`), PyTorch 2.14.1+cu130
  (CUDA 13.0 build, preinstalled by Colab). `scripts/env_report.py` records the exact versions in
  `results/environment.json` for every replication.
* Versions used for analysis, tables and figures: Python 3.13.18, numpy 2.5.3, pandas 3.0.5,
  scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, omegaconf 2.4.0.
* Unit tests: `python -m pytest -q`.

## 6. Data and models (all pinned)

| item | source | pin |
|---|---|---|
| Dr.Spider | `awslabs/diagnostic-robustness-text-to-sql` `data.tar.gz` | sha256 `d0f47e4d...3ba9` (`configs/data/drspider_nlq_all.yaml`) |
| Spider test-suite databases (also Advising variants) | Zhong et al. 2020, Google Drive id `1mkCx2GOFIqNesD4y8TDAO1yX1QZORP5w` | sha256 `9ec24ea8...da96` |
| Advising test pickle | `taoyds/test-suite-sql-eval` `classical_test.pkl` | commit `e97acc54`, sha256 `256f797c...ad1ab` |
| Advising questions and database | `jkkummerfeld/text2sql-data` | commit `5050bad2`, sha256 in `configs/data/advising.yaml` |
| Spider training set (LoRA) | Spider release, Google Drive id `1403EGqzIDoHMdQF4c9Bkyl7dZLZ5Wt6J` | `configs/lora/qwen1.5b_spider.yaml` |
| Spider-Syn (LoRA rewording arm) | `ygan/Spider-Syn` | commit `0b996a57`, sha256 in `configs/lora/qwen1.5b_spider.yaml` |
| Qwen2.5-Coder-{0.5B,1.5B,3B,7B,14B}-Instruct, DeepSeek-Coder-6.7B-Instruct | Hugging Face | revision hashes in `configs/model/gpu/*.yaml` |

## 7. Configuration and seeds

All settings live in YAML under `configs/`; every run saves its fully resolved config next to its
outputs (`results/<run>/config_*.yaml`).

| setting | value | file |
|---|---|---|
| global seed (pair sampling, folds, bootstrap) | 42 | `configs/base.yaml` |
| decoding | greedy, max 192 new tokens, stop on a 10-gram repeated 3 times | `configs/generation/greedy.yaml` |
| prompt | zero-shot, schema as `CREATE TABLE`, answer in a code fence; Advising adds one context line | `configs/prompt/` |
| Advising pairs | anchor seed 0, up to 20 rewordings per gold query; robustness check with anchor seeds 0 to 4 | `configs/data/advising.yaml`, `scripts/anchor_robustness.py` |
| probes | logistic regression (C = 0.05) and MLP (256 hidden) on the SQL-token mean at 75% depth, 5 folds grouped by database (Dr.Spider) or gold query (Advising) | `configs/experiment/_cp2_common.yaml` |
| sampling | k = 10, temperature 0.7, top-p 0.95, seed derived from the batch contents | `configs/experiment/cp2_e3_*.yaml`, `cp3_e3_*.yaml` |
| bootstrap | 1,000 cluster resamples (original question or gold query) | `configs/experiment/_cp2_common.yaml` |
| selective prediction | threshold for half the original error rate, chosen on originals | `configs/experiment/_cp2_common.yaml` |
| LoRA | r 16, alpha 32, dropout 0.05, all projections, 2 epochs, lr 2e-4 cosine, warmup 3%, batch 2 x 8, max length 2048, seed 42, rewording probability 0.5 | `configs/lora/qwen1.5b_spider.yaml` |

## 8. Notes on exactness

* **Decisions encoded in the driver.** No pilot reached the 25% gate, so the paper's runs used
  Advising zero-shot (`CP3_GATE_DECISION=advising:0`); the pilots are still run and logged.
  Advising sampling uses only the pairs whose anchor the greedy 7B run got right
  (`CP3_E3_SUBSET=clean_correct`, 206 pairs), as stated in the paper.
* **Batch size and hardware.** Greedy decoding is deterministic for a given GPU and batch size, but
  a different GPU or batch size can change a small number of outputs through floating-point
  differences in padded batches. Tables should reproduce within their confidence intervals, not
  necessarily to the last digit.
* **Hidden-state features** are rebuilt by a teacher-forced pass over the saved predictions
  (`scripts/extract_features.py`); we checked them against generation-time features (cosine at
  least 0.9999).
* **Not in git.** Downloaded data, per-example outputs (`predictions.jsonl`, `labeled.jsonl`,
  `scores_*.jsonl`), hidden-state features and LoRA adapters are regenerated by the pipeline.
  Run summaries (`metrics.json`, `SUMMARY.md`, `all_pairs*.json`, `results/final/`) are committed.
