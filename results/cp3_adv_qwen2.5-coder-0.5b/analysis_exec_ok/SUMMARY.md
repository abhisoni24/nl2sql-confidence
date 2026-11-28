# cp3_adv_qwen2.5-coder-0.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-0.5B-Instruct` (rev `ea3f2471`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 0.0% | 0.0% | 0.0 | 0 | 0 | 1 |
| advising_boolean | 375 | 0.0% | 0.0% | 0.0 | 0 | 0 | 1 |
| advising_count | 315 | 0.0% | 0.0% | 0.0 | 0 | 0 | 1 |
| **pooled** | 2647 | 0.0% | 0.0% | 0.0 | 0 | 0 | 1 |

Pooled drop 95% CI: [0.0, 0.0] pts (176 distinct clean questions). Identical SQL for both twins in 3.1% of pairs. No closing fence (cap or loop guard): clean 9.9%, perturbed 9.9%. Execution errors: clean 99.3%, perturbed 99.7%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | n/a [n/a, n/a] | n/a [n/a, n/a] |
| p_min | n/a [n/a, n/a] | n/a [n/a, n/a] |
| seq_logprob | n/a [n/a, n/a] | n/a [n/a, n/a] |
| neg_entropy | n/a [n/a, n/a] | n/a [n/a, n/a] |
| probe_lr_xfer | n/a [n/a, n/a] | n/a [n/a, n/a] |
| p_gm_platt_xfer | n/a [n/a, n/a] | n/a [n/a, n/a] |
| seq_len_lr_xfer | n/a [n/a, n/a] | n/a [n/a, n/a] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.817 | 0.000 | 0.817 | 0.668 |
| p_gm | perturbed | 0.818 | 0.000 | 0.818 | 0.671 |
| probe_lr_xfer | clean | 0.067 | 0.000 | 0.067 | 0.020 |
| probe_lr_xfer | perturbed | 0.073 | 0.000 | 0.073 | 0.021 |
| p_gm_platt_xfer | clean | 0.327 | 0.000 | 0.327 | 0.111 |
| p_gm_platt_xfer | perturbed | 0.331 | 0.000 | 0.331 | 0.114 |
| seq_len_lr_xfer | clean | 0.006 | 0.000 | 0.006 | 0.001 |
| seq_len_lr_xfer | perturbed | 0.004 | 0.000 | 0.004 | 0.000 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 0 clean-correct pairs, 0 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |
| p_min | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |
| seq_logprob | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |
| neg_entropy | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |
| probe_lr_xfer | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |
| p_gm_platt_xfer | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |
| seq_len_lr_xfer | n/a | n/a | n/a [n/a, n/a] | n/a | n/a | n/a |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R n/a, R→W n/a; flip AUROC from length increase alone n/a [n/a, n/a].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 0 | 0 | n/a | n/a |
| advising_boolean | 0 | 0 | n/a | n/a |
| advising_count | 0 | 0 | n/a | n/a |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob |
|---|---|---|
| advising_rows | [n/a, n/a] | [n/a, n/a] |
| advising_boolean | [n/a, n/a] | [n/a, n/a] |
| advising_count | [n/a, n/a] | [n/a, n/a] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (0 clean-correct pairs, 0 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | n/a | n/a [n/a, n/a] | n/a |
| p_min | n/a | n/a [n/a, n/a] | n/a |
| seq_logprob | n/a | n/a [n/a, n/a] | n/a |
| neg_entropy | n/a | n/a [n/a, n/a] | n/a |
| probe_lr_xfer | n/a | n/a [n/a, n/a] | n/a |
| p_gm_platt_xfer | n/a | n/a [n/a, n/a] | n/a |
| seq_len_lr_xfer | n/a | n/a [n/a, n/a] | n/a |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 1.000, perturbed 1.000. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |
| p_min | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 1.000 | 1.000 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 1.000 | 1.000 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 1.000 | 1.000 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 1.000 | 1.000 | half_base (0.50) | 0.000 | n/a | 0.000 | n/a |

Figures: `figures/`.
