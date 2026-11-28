# cp3_ft_syn_adv_qwen2.5-coder-1.5b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 1.3% | 1.4% | -0.1 | 2 | 3 | 1 |
| advising_boolean | 375 | 17.6% | 14.1% | 3.5 | 47 | 34 | 0.182 |
| advising_count | 315 | 12.1% | 17.5% | -5.4 | 10 | 27 | 0.00763 |
| **pooled** | 2647 | 4.9% | 5.1% | -0.2 | 59 | 64 | 0.719 |

Pooled drop 95% CI: [-2.4, 2.3] pts (176 distinct clean questions). Identical SQL for both twins in 13.9% of pairs. No closing fence (cap or loop guard): clean 4.1%, perturbed 4.9%. Execution errors: clean 36.6%, perturbed 34.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.508 [0.241, 0.790] | 0.498 [0.336, 0.649] |
| p_min | 0.603 [0.365, 0.861] | 0.635 [0.510, 0.742] |
| seq_logprob | 0.579 [0.347, 0.828] | 0.629 [0.487, 0.748] |
| neg_entropy | 0.495 [0.211, 0.798] | 0.489 [0.321, 0.645] |
| p_gm_platt | 0.360 [0.109, 0.610] | 0.334 [0.217, 0.464] |
| seq_platt | 0.519 [0.276, 0.773] | 0.592 [0.461, 0.698] |
| seq_len_lr | 0.571 [0.336, 0.829] | 0.647 [0.512, 0.762] |
| probe_lr | 0.790 [0.610, 0.943] | 0.899 [0.806, 0.959] |
| probe_mlp | 0.799 [0.661, 0.932] | 0.842 [0.759, 0.904] |
| probe_lr_xfer | 0.602 [0.316, 0.906] | 0.680 [0.515, 0.803] |
| p_gm_platt_xfer | 0.508 [0.241, 0.790] | 0.498 [0.336, 0.649] |
| seq_len_lr_xfer | 0.575 [0.342, 0.820] | 0.624 [0.481, 0.743] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.905 | 0.049 | 0.856 | 0.782 |
| p_gm | perturbed | 0.905 | 0.051 | 0.854 | 0.780 |
| p_gm_platt | clean | 0.051 | 0.049 | 0.002 | 0.047 |
| p_gm_platt | perturbed | 0.052 | 0.051 | 0.001 | 0.049 |
| seq_platt | clean | 0.050 | 0.049 | 0.009 | 0.047 |
| seq_platt | perturbed | 0.052 | 0.051 | 0.009 | 0.049 |
| seq_len_lr | clean | 0.048 | 0.049 | 0.007 | 0.047 |
| seq_len_lr | perturbed | 0.052 | 0.051 | 0.010 | 0.048 |
| probe_lr | clean | 0.039 | 0.049 | 0.054 | 0.047 |
| probe_lr | perturbed | 0.038 | 0.051 | 0.029 | 0.038 |
| probe_mlp | clean | 0.057 | 0.049 | 0.049 | 0.052 |
| probe_mlp | perturbed | 0.047 | 0.051 | 0.027 | 0.043 |
| probe_lr_xfer | clean | 0.144 | 0.049 | 0.103 | 0.076 |
| probe_lr_xfer | perturbed | 0.147 | 0.051 | 0.100 | 0.076 |
| p_gm_platt_xfer | clean | 0.485 | 0.049 | 0.436 | 0.259 |
| p_gm_platt_xfer | perturbed | 0.482 | 0.051 | 0.431 | 0.256 |
| seq_len_lr_xfer | clean | 0.168 | 0.049 | 0.133 | 0.099 |
| seq_len_lr_xfer | perturbed | 0.181 | 0.051 | 0.147 | 0.106 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 130 clean-correct pairs, 59 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0034 | 0.0335 | 0.270 [0.115, 0.626] | 0.667 | 0.0000 | 0.746 |
| p_min | 0.0047 | -0.0393 | 0.566 [0.425, 0.789] | 0.810 | 0.1936 | 0.458 |
| seq_logprob | -0.3157 | 0.7925 | 0.365 [0.210, 0.744] | 0.776 | 0.0082 | 0.644 |
| neg_entropy | -0.0089 | 0.0952 | 0.224 [0.080, 0.561] | 0.634 | 0.0000 | 0.814 |
| p_gm_platt | -0.0032 | 0.0059 | 0.250 [0.089, 0.575] | 0.341 | 0.0000 | 0.627 |
| seq_platt | -0.0024 | 0.0097 | 0.368 [0.203, 0.751] | 0.766 | 0.0100 | 0.644 |
| seq_len_lr | -0.0026 | -0.0038 | 0.437 [0.278, 0.879] | 0.772 | 0.2153 | 0.508 |
| probe_lr | 0.1681 | -0.2369 | 0.850 [0.671, 0.964] | 0.854 | 0.0000 | 0.136 |
| probe_mlp | 0.0676 | -0.1622 | 0.728 [0.487, 0.915] | 0.747 | 0.0000 | 0.356 |
| probe_lr_xfer | -0.0152 | -0.0369 | 0.381 [0.214, 0.697] | 0.737 | 0.0204 | 0.661 |
| p_gm_platt_xfer | 0.0030 | 0.0919 | 0.314 [0.134, 0.646] | 0.667 | 0.0003 | 0.746 |
| seq_len_lr_xfer | -0.0053 | 0.0057 | 0.405 [0.239, 0.713] | 0.768 | 0.0634 | 0.627 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -0.56, R→W 7.98; flip AUROC from length increase alone 0.713 [0.521, 0.921].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 26 | 2 | 1.000 | 0.000 |
| advising_boolean | 66 | 47 | 0.113 | 0.809 |
| advising_count | 38 | 10 | 0.579 | 0.600 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [1.000, 1.000] | [1.000, 1.000] | [1.000, 1.000] | [1.000, 1.000] |
| advising_boolean | [0.032, 0.268] | [0.173, 0.460] | [0.303, 0.656] | [0.741, 0.999] |
| advising_count | [0.554, 1.000] | [0.568, 1.000] | [0.021, 1.000] | [0.200, 1.000] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (46 clean-correct pairs, 3 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.270 | 0.315 [0.147, 0.700] | 0.349 |
| p_min | 0.566 | 0.541 [0.405, 0.749] | 0.481 |
| seq_logprob | 0.365 | 0.307 [0.152, 0.627] | 0.287 |
| neg_entropy | 0.224 | 0.283 [0.124, 0.680] | 0.388 |
| p_gm_platt | 0.250 | 0.255 [0.091, 0.590] | 0.411 |
| seq_platt | 0.368 | 0.292 [0.151, 0.596] | 0.287 |
| seq_len_lr | 0.437 | 0.285 [0.125, 0.641] | 0.442 |
| probe_lr | 0.850 | 0.763 [0.522, 0.945] | 0.667 |
| probe_mlp | 0.728 | 0.692 [0.397, 0.899] | 0.442 |
| probe_lr_xfer | 0.381 | 0.351 [0.207, 0.624] | 0.496 |
| p_gm_platt_xfer | 0.314 | 0.344 [0.167, 0.688] | 0.403 |
| seq_len_lr_xfer | 0.405 | 0.292 [0.123, 0.561] | 0.380 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.949, perturbed 0.949. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.932 | 0.934 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.932 | 0.934 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.932 | 0.934 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.932 | 0.934 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.908 | 0.913 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.908 | 0.913 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.908 | 0.913 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.908 | 0.913 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.906 | 0.913 | 0.10 (0.10) | 0.006 | 0.000 | 0.012 | 0.438 |
| seq_logprob | 0.906 | 0.913 | 0.20 (0.20) | 0.006 | 0.000 | 0.012 | 0.438 |
| seq_logprob | 0.906 | 0.913 | 0.30 (0.30) | 0.006 | 0.000 | 0.012 | 0.438 |
| seq_logprob | 0.906 | 0.913 | half_base (0.47) | 0.006 | 0.000 | 0.012 | 0.438 |
| neg_entropy | 0.939 | 0.936 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.939 | 0.936 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.939 | 0.936 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.939 | 0.936 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.961 | 0.970 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.961 | 0.970 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.961 | 0.970 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.961 | 0.970 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.932 | 0.939 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.932 | 0.939 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.932 | 0.939 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.932 | 0.939 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.923 | 0.927 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.923 | 0.927 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.923 | 0.927 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.923 | 0.927 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.872 | 0.846 | 0.10 (0.10) | 0.006 | 0.000 | 0.003 | 0.000 |
| probe_lr | 0.872 | 0.846 | 0.20 (0.20) | 0.006 | 0.000 | 0.003 | 0.000 |
| probe_lr | 0.872 | 0.846 | 0.30 (0.30) | 0.023 | 0.250 | 0.015 | 0.375 |
| probe_lr | 0.872 | 0.846 | half_base (0.47) | 0.028 | 0.400 | 0.022 | 0.373 |
| probe_mlp | 0.886 | 0.864 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.886 | 0.864 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.886 | 0.864 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.886 | 0.864 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.888 | 0.887 | 0.10 (0.10) | 0.006 | 0.000 | 0.004 | 0.000 |
| probe_lr_xfer | 0.888 | 0.887 | 0.20 (0.20) | 0.006 | 0.000 | 0.004 | 0.000 |
| probe_lr_xfer | 0.888 | 0.887 | 0.30 (0.30) | 0.006 | 0.000 | 0.004 | 0.000 |
| probe_lr_xfer | 0.888 | 0.887 | half_base (0.47) | 0.040 | 0.429 | 0.024 | 0.556 |
| p_gm_platt_xfer | 0.932 | 0.934 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.932 | 0.934 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.932 | 0.934 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.932 | 0.934 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.906 | 0.913 | 0.10 (0.10) | 0.006 | 0.000 | 0.012 | 0.485 |
| seq_len_lr_xfer | 0.906 | 0.913 | 0.20 (0.20) | 0.006 | 0.000 | 0.012 | 0.485 |
| seq_len_lr_xfer | 0.906 | 0.913 | 0.30 (0.30) | 0.006 | 0.000 | 0.012 | 0.485 |
| seq_len_lr_xfer | 0.906 | 0.913 | half_base (0.47) | 0.006 | 0.000 | 0.012 | 0.485 |

Figures: `figures/`.
