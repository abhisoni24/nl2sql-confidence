# cp3_e3_adv_qwen2.5-coder-7b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-7B-Instruct` (rev `c03e6d35`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_count | 102 | 100.0% | 63.7% | 36.3 | 37 | 0 | 1.46e-11 |
| advising_rows | 24 | 100.0% | 54.2% | 45.8 | 11 | 0 | 0.000977 |
| advising_boolean | 80 | 100.0% | 63.7% | 36.3 | 29 | 0 | 3.73e-09 |
| **pooled** | 206 | 100.0% | 62.6% | 37.4 | 77 | 0 | 1.32e-23 |

Pooled drop 95% CI: [21.7, 55.5] pts (14 distinct clean questions). Identical SQL for both twins in 18.4% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 2.9%. Execution errors: clean 0.0%, perturbed 22.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | n/a [n/a, n/a] | 0.727 [0.532, 0.880] |
| p_min | n/a [n/a, n/a] | 0.784 [0.646, 0.877] |
| seq_logprob | n/a [n/a, n/a] | 0.741 [0.554, 0.890] |
| neg_entropy | n/a [n/a, n/a] | 0.670 [0.465, 0.843] |
| sc_agree | n/a [n/a, n/a] | 0.862 [0.650, 0.976] |
| sc_agree_tb | n/a [n/a, n/a] | 0.885 [0.709, 0.979] |
| sc_majority | n/a [n/a, n/a] | 0.794 [0.596, 0.924] |
| sc_neg_entropy | n/a [n/a, n/a] | 0.625 [0.461, 0.776] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.934 | 1.000 | 0.066 | 0.006 |
| p_gm | perturbed | 0.937 | 0.626 | 0.311 | 0.322 |
| sc_agree | clean | 0.595 | 1.000 | 0.405 | 0.214 |
| sc_agree | perturbed | 0.557 | 0.626 | 0.153 | 0.146 |
| sc_majority | clean | 0.595 | 1.000 | 0.405 | 0.214 |
| sc_majority | perturbed | 0.635 | 0.626 | 0.102 | 0.176 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 206 clean-correct pairs, 77 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | 0.0043 | 0.0032 | 0.527 [0.334, 0.760] | 0.727 | 0.5189 | 0.519 |
| p_min | 0.0329 | -0.0076 | 0.598 [0.444, 0.769] | 0.784 | 0.0191 | 0.571 |
| seq_logprob | 0.7686 | -0.8675 | 0.567 [0.375, 0.798] | 0.741 | 0.1061 | 0.558 |
| neg_entropy | 0.0108 | 0.0120 | 0.497 [0.305, 0.713] | 0.670 | 0.9480 | 0.597 |
| sc_agree | 0.0775 | -0.2312 | 0.794 [0.524, 0.951] | 0.862 | 0.0000 | 0.221 |
| sc_agree_tb | 0.0775 | -0.2312 | 0.788 [0.533, 0.948] | 0.885 | 0.0000 | 0.182 |
| sc_majority | 0.0829 | -0.0312 | 0.654 [0.428, 0.815] | 0.794 | 0.0002 | 0.442 |
| sc_neg_entropy | 0.2014 | 0.2968 | 0.502 [0.339, 0.680] | 0.625 | 0.9614 | 0.701 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -6.68, R→W 13.25; flip AUROC from length increase alone 0.591 [0.393, 0.796].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_count | 102 | 37 | 0.425 | 0.622 |
| advising_rows | 24 | 11 | 0.112 | 0.909 |
| advising_boolean | 80 | 29 | 0.719 | 0.241 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob |
|---|---|---|
| advising_count | [0.138, 0.793] | [0.181, 0.906] |
| advising_rows | [0.100, 1.000] | [0.133, 1.000] |
| advising_boolean | [0.528, 0.892] | [0.472, 0.913] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (55 clean-correct pairs, 1 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.527 | 0.565 [0.367, 0.809] | 0.000 |
| p_min | 0.598 | 0.558 [0.413, 0.705] | 0.222 |
| seq_logprob | 0.567 | 0.560 [0.358, 0.812] | 0.019 |
| neg_entropy | 0.497 | 0.529 [0.326, 0.762] | 0.000 |
| sc_agree | 0.794 | 0.786 [0.505, 0.947] | 0.019 |
| sc_agree_tb | 0.788 | 0.786 [0.505, 0.947] | 0.000 |
| sc_majority | 0.654 | 0.644 [0.410, 0.813] | 0.019 |
| sc_neg_entropy | 0.502 | 0.499 [0.332, 0.668] | 0.019 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.000, perturbed 0.374. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.000 | 0.191 | 0.10 (0.10) | 1.000 | 0.000 | 1.000 | 0.374 |
| p_gm | 0.000 | 0.191 | 0.20 (0.20) | 1.000 | 0.000 | 1.000 | 0.374 |
| p_gm | 0.000 | 0.191 | 0.30 (0.30) | 1.000 | 0.000 | 1.000 | 0.374 |
| p_gm | 0.000 | 0.191 | half_base (0.00) | 1.000 | 0.000 | 1.000 | 0.374 |
| p_min | 0.000 | 0.174 | 0.10 (0.10) | 1.000 | 0.000 | 0.951 | 0.362 |
| p_min | 0.000 | 0.174 | 0.20 (0.20) | 1.000 | 0.000 | 0.951 | 0.362 |
| p_min | 0.000 | 0.174 | 0.30 (0.30) | 1.000 | 0.000 | 0.951 | 0.362 |
| p_min | 0.000 | 0.174 | half_base (0.00) | 1.000 | 0.000 | 0.951 | 0.362 |
| seq_logprob | 0.000 | 0.205 | 0.10 (0.10) | 1.000 | 0.000 | 0.966 | 0.352 |
| seq_logprob | 0.000 | 0.205 | 0.20 (0.20) | 1.000 | 0.000 | 0.966 | 0.352 |
| seq_logprob | 0.000 | 0.205 | 0.30 (0.30) | 1.000 | 0.000 | 0.966 | 0.352 |
| seq_logprob | 0.000 | 0.205 | half_base (0.00) | 1.000 | 0.000 | 0.966 | 0.352 |
| neg_entropy | 0.000 | 0.218 | 0.10 (0.10) | 1.000 | 0.000 | 1.000 | 0.374 |
| neg_entropy | 0.000 | 0.218 | 0.20 (0.20) | 1.000 | 0.000 | 1.000 | 0.374 |
| neg_entropy | 0.000 | 0.218 | 0.30 (0.30) | 1.000 | 0.000 | 1.000 | 0.374 |
| neg_entropy | 0.000 | 0.218 | half_base (0.00) | 1.000 | 0.000 | 1.000 | 0.374 |
| sc_agree | 0.000 | 0.143 | 0.10 (0.10) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree | 0.000 | 0.143 | 0.20 (0.20) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree | 0.000 | 0.143 | 0.30 (0.30) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree | 0.000 | 0.143 | half_base (0.00) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree_tb | 0.000 | 0.138 | 0.10 (0.10) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree_tb | 0.000 | 0.138 | 0.20 (0.20) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree_tb | 0.000 | 0.138 | 0.30 (0.30) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_agree_tb | 0.000 | 0.138 | half_base (0.00) | 1.000 | 0.000 | 0.714 | 0.170 |
| sc_majority | 0.000 | 0.168 | 0.10 (0.10) | 1.000 | 0.000 | 0.854 | 0.290 |
| sc_majority | 0.000 | 0.168 | 0.20 (0.20) | 1.000 | 0.000 | 0.854 | 0.290 |
| sc_majority | 0.000 | 0.168 | 0.30 (0.30) | 1.000 | 0.000 | 0.854 | 0.290 |
| sc_majority | 0.000 | 0.168 | half_base (0.00) | 1.000 | 0.000 | 0.854 | 0.290 |
| sc_neg_entropy | 0.000 | 0.243 | 0.10 (0.10) | 1.000 | 0.000 | 1.000 | 0.374 |
| sc_neg_entropy | 0.000 | 0.243 | 0.20 (0.20) | 1.000 | 0.000 | 1.000 | 0.374 |
| sc_neg_entropy | 0.000 | 0.243 | 0.30 (0.30) | 1.000 | 0.000 | 1.000 | 0.374 |
| sc_neg_entropy | 0.000 | 0.243 | half_base (0.00) | 1.000 | 0.000 | 1.000 | 0.374 |

Figures: `figures/`.
