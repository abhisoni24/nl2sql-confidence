# cp3_adv_qwen2.5-coder-7b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-7B-Instruct` (rev `c03e6d35`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 1.2% | 1.8% | -0.6 | 11 | 23 | 0.0576 |
| advising_boolean | 375 | 21.3% | 30.1% | -8.8 | 29 | 62 | 0.000705 |
| advising_count | 315 | 22.2% | 20.3% | 1.9 | 27 | 21 | 0.471 |
| **pooled** | 2647 | 6.6% | 8.0% | -1.5 | 67 | 106 | 0.00374 |

Pooled drop 95% CI: [-4.4, 1.7] pts (176 distinct clean questions). Identical SQL for both twins in 11.6% of pairs. No closing fence (cap or loop guard): clean 3.8%, perturbed 4.4%. Execution errors: clean 29.8%, perturbed 31.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.677 [0.501, 0.833] | 0.763 [0.649, 0.860] |
| p_min | 0.629 [0.423, 0.822] | 0.714 [0.631, 0.782] |
| seq_logprob | 0.661 [0.501, 0.805] | 0.740 [0.663, 0.810] |
| neg_entropy | 0.636 [0.471, 0.783] | 0.752 [0.633, 0.854] |
| p_gm_platt | 0.671 [0.496, 0.821] | 0.753 [0.630, 0.854] |
| seq_platt | 0.653 [0.490, 0.801] | 0.730 [0.651, 0.802] |
| seq_len_lr | 0.645 [0.483, 0.782] | 0.733 [0.646, 0.811] |
| probe_lr | 0.720 [0.488, 0.913] | 0.829 [0.730, 0.903] |
| probe_mlp | 0.656 [0.473, 0.818] | 0.785 [0.692, 0.861] |
| probe_lr_xfer | 0.560 [0.362, 0.743] | 0.656 [0.539, 0.765] |
| p_gm_platt_xfer | 0.677 [0.501, 0.833] | 0.763 [0.649, 0.860] |
| seq_len_lr_xfer | 0.658 [0.492, 0.819] | 0.714 [0.635, 0.783] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.925 | 0.066 | 0.859 | 0.799 |
| p_gm | perturbed | 0.926 | 0.080 | 0.845 | 0.785 |
| p_gm_platt | clean | 0.089 | 0.066 | 0.023 | 0.064 |
| p_gm_platt | perturbed | 0.090 | 0.080 | 0.023 | 0.067 |
| seq_platt | clean | 0.089 | 0.066 | 0.035 | 0.062 |
| seq_platt | perturbed | 0.091 | 0.080 | 0.012 | 0.070 |
| seq_len_lr | clean | 0.089 | 0.066 | 0.025 | 0.064 |
| seq_len_lr | perturbed | 0.090 | 0.080 | 0.009 | 0.071 |
| probe_lr | clean | 0.068 | 0.066 | 0.065 | 0.067 |
| probe_lr | perturbed | 0.075 | 0.080 | 0.056 | 0.069 |
| probe_mlp | clean | 0.089 | 0.066 | 0.056 | 0.067 |
| probe_mlp | perturbed | 0.103 | 0.080 | 0.031 | 0.071 |
| probe_lr_xfer | clean | 0.061 | 0.066 | 0.084 | 0.082 |
| probe_lr_xfer | perturbed | 0.078 | 0.080 | 0.080 | 0.089 |
| p_gm_platt_xfer | clean | 0.691 | 0.066 | 0.625 | 0.453 |
| p_gm_platt_xfer | perturbed | 0.691 | 0.080 | 0.611 | 0.442 |
| seq_len_lr_xfer | clean | 0.187 | 0.066 | 0.148 | 0.119 |
| seq_len_lr_xfer | perturbed | 0.191 | 0.080 | 0.122 | 0.121 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 174 clean-correct pairs, 67 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | 0.0052 | 0.0080 | 0.510 [0.312, 0.791] | 0.839 | 0.8214 | 0.552 |
| p_min | 0.0340 | -0.0005 | 0.585 [0.438, 0.768] | 0.805 | 0.0596 | 0.597 |
| seq_logprob | 0.7641 | -0.9998 | 0.562 [0.333, 0.846] | 0.798 | 0.1726 | 0.582 |
| neg_entropy | 0.0162 | 0.0255 | 0.497 [0.308, 0.762] | 0.768 | 0.9458 | 0.642 |
| p_gm_platt | 0.0436 | -0.0088 | 0.606 [0.426, 0.799] | 0.832 | 0.0189 | 0.552 |
| seq_platt | 0.0154 | -0.0125 | 0.573 [0.354, 0.879] | 0.790 | 0.1058 | 0.582 |
| seq_len_lr | 0.0164 | -0.0175 | 0.577 [0.342, 0.880] | 0.862 | 0.0878 | 0.582 |
| probe_lr | -0.0201 | -0.1360 | 0.622 [0.441, 0.808] | 0.823 | 0.0067 | 0.299 |
| probe_mlp | 0.0543 | -0.0344 | 0.547 [0.321, 0.820] | 0.787 | 0.2973 | 0.627 |
| probe_lr_xfer | 0.0815 | 0.0027 | 0.575 [0.386, 0.770] | 0.695 | 0.0961 | 0.731 |
| p_gm_platt_xfer | 0.0164 | 0.0066 | 0.549 [0.353, 0.798] | 0.839 | 0.2790 | 0.552 |
| seq_len_lr_xfer | 0.0455 | -0.0427 | 0.566 [0.349, 0.832] | 0.771 | 0.1435 | 0.567 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -6.65, R→W 15.07; flip AUROC from length increase alone 0.604 [0.367, 0.864].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 24 | 11 | 0.112 | 0.909 |
| advising_boolean | 80 | 29 | 0.719 | 0.241 |
| advising_count | 70 | 27 | 0.325 | 0.741 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [0.100, 1.000] | [0.133, 1.000] | [0.126, 1.000] | [0.000, 1.000] |
| advising_boolean | [0.528, 0.892] | [0.472, 0.913] | [0.489, 0.915] | [0.496, 0.910] |
| advising_count | [0.048, 0.903] | [0.058, 0.991] | [0.065, 0.991] | [0.148, 0.974] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (52 clean-correct pairs, 1 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.510 | 0.547 [0.337, 0.850] | 0.000 |
| p_min | 0.585 | 0.582 [0.435, 0.763] | 0.235 |
| seq_logprob | 0.562 | 0.506 [0.261, 0.782] | 0.020 |
| neg_entropy | 0.497 | 0.532 [0.327, 0.822] | 0.000 |
| p_gm_platt | 0.606 | 0.614 [0.427, 0.814] | 0.333 |
| seq_platt | 0.573 | 0.550 [0.336, 0.837] | 0.020 |
| seq_len_lr | 0.577 | 0.575 [0.340, 0.837] | 0.039 |
| probe_lr | 0.622 | 0.607 [0.431, 0.797] | 0.490 |
| probe_mlp | 0.547 | 0.546 [0.325, 0.785] | 0.431 |
| probe_lr_xfer | 0.575 | 0.554 [0.363, 0.760] | 0.569 |
| p_gm_platt_xfer | 0.549 | 0.577 [0.372, 0.845] | 0.098 |
| seq_len_lr_xfer | 0.566 | 0.503 [0.308, 0.759] | 0.000 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.932, perturbed 0.920. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.888 | 0.837 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.888 | 0.837 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.888 | 0.837 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.888 | 0.837 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.865 | 0.845 | 0.10 (0.10) | 0.006 | 0.000 | 0.005 | 0.077 |
| p_min | 0.865 | 0.845 | 0.20 (0.20) | 0.006 | 0.000 | 0.005 | 0.077 |
| p_min | 0.865 | 0.845 | 0.30 (0.30) | 0.006 | 0.000 | 0.005 | 0.077 |
| p_min | 0.865 | 0.845 | half_base (0.47) | 0.017 | 0.333 | 0.024 | 0.594 |
| seq_logprob | 0.873 | 0.847 | 0.10 (0.10) | 0.006 | 0.000 | 0.005 | 0.143 |
| seq_logprob | 0.873 | 0.847 | 0.20 (0.20) | 0.006 | 0.000 | 0.005 | 0.143 |
| seq_logprob | 0.873 | 0.847 | 0.30 (0.30) | 0.006 | 0.000 | 0.005 | 0.143 |
| seq_logprob | 0.873 | 0.847 | half_base (0.47) | 0.017 | 0.333 | 0.019 | 0.551 |
| neg_entropy | 0.903 | 0.841 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.903 | 0.841 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.903 | 0.841 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.903 | 0.841 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.891 | 0.839 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.891 | 0.839 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.891 | 0.839 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.891 | 0.839 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.882 | 0.854 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.882 | 0.854 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.882 | 0.854 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.882 | 0.854 | half_base (0.47) | 0.017 | 0.333 | 0.016 | 0.405 |
| seq_len_lr | 0.896 | 0.863 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.896 | 0.863 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.896 | 0.863 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.896 | 0.863 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.855 | 0.813 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.855 | 0.813 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.855 | 0.813 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.855 | 0.813 | half_base (0.47) | 0.040 | 0.429 | 0.038 | 0.455 |
| probe_mlp | 0.886 | 0.829 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.886 | 0.829 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.886 | 0.829 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.886 | 0.829 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.904 | 0.864 | 0.10 (0.10) | 0.006 | 0.000 | 0.001 | 0.000 |
| probe_lr_xfer | 0.904 | 0.864 | 0.20 (0.20) | 0.006 | 0.000 | 0.001 | 0.000 |
| probe_lr_xfer | 0.904 | 0.864 | 0.30 (0.30) | 0.006 | 0.000 | 0.001 | 0.000 |
| probe_lr_xfer | 0.904 | 0.864 | half_base (0.47) | 0.006 | 0.000 | 0.001 | 0.000 |
| p_gm_platt_xfer | 0.888 | 0.837 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.888 | 0.837 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.888 | 0.837 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.888 | 0.837 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.875 | 0.858 | 0.10 (0.10) | 0.006 | 0.000 | 0.004 | 0.000 |
| seq_len_lr_xfer | 0.875 | 0.858 | 0.20 (0.20) | 0.006 | 0.000 | 0.004 | 0.000 |
| seq_len_lr_xfer | 0.875 | 0.858 | 0.30 (0.30) | 0.006 | 0.000 | 0.004 | 0.000 |
| seq_len_lr_xfer | 0.875 | 0.858 | half_base (0.47) | 0.006 | 0.000 | 0.004 | 0.000 |

Figures: `figures/`.
