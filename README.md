# nl2sql_confidence

Code, data pipeline and results for the paper

> **Does Model Confidence Track Perturbation-Induced Failures? A Paired Study of Selective
> Prediction for Text-to-SQL.** Abhishek Soni (asoni24@uic.edu) and Shubham Harale
> (shara6@uic.edu), University of Illinois Chicago.

We ask whether a text-to-SQL model's confidence falls when a meaning-preserving rewording turns
a correct answer into a wrong one. Using paired questions from Dr.Spider and Advising, six open
code models (Qwen2.5-Coder 0.5B to 14B, DeepSeek-Coder-6.7B) and four families of confidence
signals, we find that token confidence is a weak warning of these failures.

## Reproducing the paper

```bash
conda env create -f environment.yml && conda activate nl2sql-conf
bash scripts/reproduce.sh          # one GPU with >= 40 GB; use --gpu 24 on a 24 GB GPU
```

**[REPRODUCE.md](REPRODUCE.md)** is the full replication guide: stages, hardware, software
versions, pinned data and model revisions, seeds and configuration, and a map from every table
and figure to the file and script that produce it.

| where | what |
|---|---|
| `scripts/make_figures.py`, `scripts/analysis_numbers.py` | the paper's data figures (`results/final/figures/`) and the Section V numbers |
| `results/final/FINAL_SUMMARY.md` | all tables of the paper |
| `results/final/advising_test_suite.md` | Advising test-suite check |
| `results/cp2_summary/<label>/CP2_SUMMARY.md` | Dr.Spider tables by model, per perturbation set |
| `scripts/reproduce.sh` | one-command replication |
| `configs/` | every setting (YAML); each run saves its resolved config |

## Quick checks

```bash
make test                      # unit tests (CPU, seconds)
make smoke                     # every Dr.Spider and Advising stage on the 0.5B model, a few questions (GPU, minutes)
make run EXP=configs/experiment/cp2_e1_qwen2.5-coder-7b.yaml   # one run: data, infer, eval, analyze, verify
```

Inference is resumable: re-running skips finished examples, and `--max-seconds N` time-boxes a chunk.

## Configs

Run names keep the prefixes of the project's checkpoints: `cp2_` runs are on Dr.Spider and
`cp3_` runs are on Advising or use the LoRA models.

```
configs/base.yaml                      seed, paths
configs/data/                          drspider_nlq_all (9 sets), drspider_nlq_pilot3_all (sampling subset), advising
configs/model/gpu/                     the six models, with pinned revisions
configs/prompt/, configs/generation/   zero-shot prompts, greedy decoding
configs/lora/qwen1.5b_spider.yaml      LoRA settings shared by both arms
configs/experiment/                    one file per run:
    cp2_e1_<model>        Dr.Spider, greedy          cp2_e3_qwen2.5-coder-7b   Dr.Spider sampling
    cp3_adv_<model>       Advising, greedy           cp3_e3_adv_qwen2.5-coder-7b  Advising sampling
    cp3_pilot*_v2         Advising pilot gate        ft_lora_{std,syn}_*       LoRA training
    cp3_ft_{std,syn}_*    LoRA evaluation            smoke_*                   quick check
configs/cp2_plan.yaml, cp3_plan.yaml, cp3_ft_plan.yaml   run orders used by scripts/run_cp2.py
```

Override anything from the command line, without editing files:

```bash
python scripts/run_inference.py --config configs/experiment/cp2_e1_qwen2.5-coder-0.5b.yaml \
    generation.batch_size=2
```

Every run saves its fully resolved config next to its outputs.

## Pipeline and outputs

| step | script | output |
|---|---|---|
| 1 | `prepare_data.py` | `data/processed/<run>/pairs.jsonl`, `examples.jsonl` |
| 2 | `run_inference.py` | `results/<run>/predictions.jsonl` (SQL + per-token log-probs/entropies) |
| 3 | `evaluate.py` | `results/<run>/labeled.jsonl` (execution-match label) |
| 4 | `analyze.py` | `metrics.json`, `pairs_scored.csv`, `figures/`, `SUMMARY.md` |
| 5 | `verify_results.py` | independent recomputation of headline numbers (exit 1 on mismatch) |
| CP2 | `augment.py` | E5 probes + E6 Platt scaling, out-of-fold by DB -> `scores_augment.jsonl` |
| CP2 | `score_consistency.py` | E3 sample-agreement scores -> `scores_consistency.jsonl` |
| CP2 | `compare_models.py` | cross-model tables and figures -> `results/cp2_summary/` |
| CP2 | `run_cp2.py` | runs all of the above per a plan file (`configs/*_plan.yaml`), resumably |
| CP3 | `extract_features.py` | teacher-forced rebuild of hidden-state features |
| CP3 | `probe_transfer.py` | probes fit on Dr.Spider, applied to Advising -> `scores_transfer.jsonl` |
| CP3 | `anchor_robustness.py` | Advising results for anchor seeds 0 to 4 |
| CP3 | `train_lora.py` | LoRA arms (standard, rewording) |
| CP3 | `e3_subset.py` | Advising sampling restricted to clean-correct pairs |
| CP3 | `advising_test_suite.py` | Advising test-suite labels (`ts_ok`), CPU only |
| CP3 | `all_pairs_t2s.py` | all-pairs flip analysis for Advising (`--label exec_ok` or `ts_ok`; `--exclude-trivial` drops gold queries with an empty, 0 or NULL answer) |
| CP3 | `advising_trivial_gold.py` | lists Advising gold queries with a trivial answer -> `results/final/advising_trivial_gold.json` |
| audit | `flip_audit_sample.py` | draws the 100 flips of the manual audit; categories in `results/final/flip_audit.csv` |
| CP3 | `final_summary.py` | `results/final/FINAL_SUMMARY.md` (all paper tables) |
| CP3 | `pilot_gate.py`, `run_cp3_all.sh` | Advising pilot gate; stage B driver (phases p0 to p10) |
| all | `env_report.py`, `ensure_data.py`, `reproduce.sh` | environment record; data check; one-command replication |

## Code map

| module | responsibility |
|---|---|
| `config.py` | layered YAML + CLI overrides (OmegaConf) |
| `data.py` | download, checksum, pair integrity checks, seeded sampling |
| `schema.py` / `prompting.py` | schema text and chat prompt (wording lives in config) |
| `model.py` | greedy/sampled decoding, token log-probs and entropies, loop guard, hidden-state features |
| `confidence.py` | sequence-level scores: `p_gm`, `p_min`, `seq_logprob`, `neg_entropy` |
| `execution.py` | read-only SQLite execution with timeout, result comparison, test-suite match |
| `metrics.py` | AUROC, ECE, Brier, McNemar, Mann-Whitney, (cluster) bootstrap CIs |
| `text2sql_data.py` | Advising/ATIS loader: placeholder filling, paraphrase groups, anchors |

## Data

Dr.Spider (Chang et al., ICLR 2023) from `awslabs/diagnostic-robustness-text-to-sql`
(annotations under CC BY 4.0 per the repo's `LICENSE-ANNOTATIONS`; built on Spider-dev). Downloaded on first run to `data/raw/`
(git-ignored) and checked against the SHA-256 in the data config.
