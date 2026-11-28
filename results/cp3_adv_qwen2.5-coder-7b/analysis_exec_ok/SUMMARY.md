# cp3_adv_qwen2.5-coder-7b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-7B-Instruct` (rev `c03e6d35`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 1.2% | 2.6% | -1.4 | 11 | 38 | 0.000142 |
| advising_boolean | 375 | 21.3% | 30.1% | -8.8 | 29 | 62 | 0.000705 |
| advising_count | 315 | 32.4% | 24.1% | 8.3 | 37 | 11 | 0.000222 |
| **pooled** | 2647 | 7.8% | 9.1% | -1.3 | 77 | 111 | 0.0159 |

Pooled drop 95% CI: [-4.1, 1.7] pts (176 distinct clean questions). Identical SQL for both twins in 11.6% of pairs. No closing fence (cap or loop guard): clean 3.8%, perturbed 4.4%. Execution errors: clean 29.8%, perturbed 31.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.616 [0.447, 0.780] | 0.745 [0.641, 0.834] |
| p_min | 0.630 [0.463, 0.798] | 0.707 [0.626, 0.772] |
| seq_logprob | 0.625 [0.476, 0.760] | 0.743 [0.662, 0.816] |
| neg_entropy | 0.585 [0.422, 0.732] | 0.727 [0.618, 0.823] |
| p_gm_platt | 0.614 [0.441, 0.774] | 0.735 [0.622, 0.831] |
| seq_platt | 0.619 [0.473, 0.756] | 0.735 [0.654, 0.804] |
| seq_len_lr | 0.603 [0.458, 0.735] | 0.732 [0.648, 0.804] |
| probe_lr | 0.752 [0.555, 0.915] | 0.805 [0.707, 0.877] |
| probe_mlp | 0.671 [0.525, 0.807] | 0.780 [0.690, 0.851] |
| probe_lr_xfer | 0.507 [0.322, 0.690] | 0.642 [0.537, 0.744] |
| p_gm_platt_xfer | 0.616 [0.447, 0.780] | 0.745 [0.641, 0.834] |
| seq_len_lr_xfer | 0.623 [0.479, 0.771] | 0.720 [0.639, 0.788] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.925 | 0.078 | 0.847 | 0.789 |
| p_gm | perturbed | 0.926 | 0.091 | 0.835 | 0.776 |
| p_gm_platt | clean | 0.089 | 0.078 | 0.021 | 0.075 |
| p_gm_platt | perturbed | 0.090 | 0.091 | 0.018 | 0.075 |
| seq_platt | clean | 0.089 | 0.078 | 0.047 | 0.073 |
| seq_platt | perturbed | 0.091 | 0.091 | 0.007 | 0.077 |
| seq_len_lr | clean | 0.089 | 0.078 | 0.038 | 0.075 |
| seq_len_lr | perturbed | 0.090 | 0.091 | 0.007 | 0.078 |
| probe_lr | clean | 0.068 | 0.078 | 0.064 | 0.076 |
| probe_lr | perturbed | 0.075 | 0.091 | 0.063 | 0.077 |
| probe_mlp | clean | 0.089 | 0.078 | 0.056 | 0.076 |
| probe_mlp | perturbed | 0.103 | 0.091 | 0.031 | 0.076 |
| probe_lr_xfer | clean | 0.061 | 0.078 | 0.096 | 0.094 |
| probe_lr_xfer | perturbed | 0.078 | 0.091 | 0.087 | 0.097 |
| p_gm_platt_xfer | clean | 0.691 | 0.078 | 0.613 | 0.450 |
| p_gm_platt_xfer | perturbed | 0.691 | 0.091 | 0.601 | 0.438 |
| seq_len_lr_xfer | clean | 0.187 | 0.078 | 0.160 | 0.131 |
| seq_len_lr_xfer | perturbed | 0.191 | 0.091 | 0.118 | 0.122 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 206 clean-correct pairs, 77 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | 0.0043 | 0.0032 | 0.527 [0.334, 0.760] | 0.727 | 0.5189 | 0.519 |
| p_min | 0.0329 | -0.0076 | 0.598 [0.444, 0.769] | 0.784 | 0.0191 | 0.571 |
| seq_logprob | 0.7686 | -0.8675 | 0.567 [0.375, 0.798] | 0.741 | 0.1061 | 0.558 |
| neg_entropy | 0.0108 | 0.0120 | 0.497 [0.305, 0.713] | 0.670 | 0.9480 | 0.597 |
| p_gm_platt | 0.0359 | -0.0067 | 0.592 [0.402, 0.768] | 0.718 | 0.0266 | 0.519 |
| seq_platt | 0.0172 | -0.0088 | 0.570 [0.387, 0.796] | 0.736 | 0.0955 | 0.558 |
| seq_len_lr | 0.0156 | -0.0134 | 0.569 [0.365, 0.795] | 0.770 | 0.0994 | 0.571 |
| probe_lr | -0.0197 | -0.1016 | 0.577 [0.411, 0.740] | 0.799 | 0.0664 | 0.325 |
| probe_mlp | 0.0418 | -0.0330 | 0.545 [0.314, 0.780] | 0.753 | 0.2770 | 0.597 |
| probe_lr_xfer | 0.0683 | 0.0026 | 0.569 [0.387, 0.750] | 0.650 | 0.0999 | 0.701 |
| p_gm_platt_xfer | 0.0134 | 0.0001 | 0.555 [0.360, 0.767] | 0.727 | 0.1912 | 0.519 |
| seq_len_lr_xfer | 0.0621 | -0.0203 | 0.554 [0.364, 0.779] | 0.722 | 0.1954 | 0.545 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -6.68, R→W 13.25; flip AUROC from length increase alone 0.591 [0.393, 0.796].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 24 | 11 | 0.112 | 0.909 |
| advising_boolean | 80 | 29 | 0.719 | 0.241 |
| advising_count | 102 | 37 | 0.425 | 0.622 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [0.100, 1.000] | [0.133, 1.000] | [0.126, 1.000] | [0.000, 1.000] |
| advising_boolean | [0.528, 0.892] | [0.472, 0.913] | [0.489, 0.915] | [0.496, 0.910] |
| advising_count | [0.138, 0.793] | [0.181, 0.906] | [0.164, 0.907] | [0.258, 0.865] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (55 clean-correct pairs, 1 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.527 | 0.570 [0.369, 0.814] | 0.000 |
| p_min | 0.598 | 0.593 [0.440, 0.759] | 0.222 |
| seq_logprob | 0.567 | 0.527 [0.315, 0.768] | 0.019 |
| neg_entropy | 0.497 | 0.541 [0.327, 0.790] | 0.000 |
| p_gm_platt | 0.592 | 0.602 [0.409, 0.787] | 0.315 |
| seq_platt | 0.570 | 0.567 [0.378, 0.799] | 0.019 |
| seq_len_lr | 0.569 | 0.572 [0.355, 0.806] | 0.037 |
| probe_lr | 0.577 | 0.573 [0.401, 0.734] | 0.519 |
| probe_mlp | 0.545 | 0.553 [0.327, 0.778] | 0.407 |
| probe_lr_xfer | 0.569 | 0.533 [0.350, 0.702] | 0.593 |
| p_gm_platt_xfer | 0.555 | 0.586 [0.386, 0.809] | 0.093 |
| seq_len_lr_xfer | 0.554 | 0.522 [0.348, 0.716] | 0.000 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.920, perturbed 0.909. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.883 | 0.825 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.883 | 0.825 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.883 | 0.825 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.883 | 0.825 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.853 | 0.825 | 0.10 (0.10) | 0.006 | 0.000 | 0.005 | 0.077 |
| p_min | 0.853 | 0.825 | 0.20 (0.20) | 0.006 | 0.000 | 0.005 | 0.077 |
| p_min | 0.853 | 0.825 | 0.30 (0.30) | 0.006 | 0.000 | 0.005 | 0.077 |
| p_min | 0.853 | 0.825 | half_base (0.46) | 0.017 | 0.333 | 0.024 | 0.484 |
| seq_logprob | 0.866 | 0.825 | 0.10 (0.10) | 0.006 | 0.000 | 0.005 | 0.071 |
| seq_logprob | 0.866 | 0.825 | 0.20 (0.20) | 0.006 | 0.000 | 0.005 | 0.071 |
| seq_logprob | 0.866 | 0.825 | 0.30 (0.30) | 0.006 | 0.000 | 0.005 | 0.071 |
| seq_logprob | 0.866 | 0.825 | half_base (0.46) | 0.017 | 0.333 | 0.019 | 0.490 |
| neg_entropy | 0.898 | 0.831 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.898 | 0.831 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.898 | 0.831 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.898 | 0.831 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.886 | 0.827 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.886 | 0.827 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.886 | 0.827 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.886 | 0.827 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.875 | 0.829 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.875 | 0.829 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.875 | 0.829 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.875 | 0.829 | half_base (0.46) | 0.017 | 0.333 | 0.016 | 0.333 |
| seq_len_lr | 0.890 | 0.847 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.890 | 0.847 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.890 | 0.847 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.890 | 0.847 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.831 | 0.800 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.831 | 0.800 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.831 | 0.800 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.831 | 0.800 | half_base (0.46) | 0.040 | 0.429 | 0.038 | 0.446 |
| probe_mlp | 0.872 | 0.809 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.872 | 0.809 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.872 | 0.809 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.872 | 0.809 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.900 | 0.853 | 0.10 (0.10) | 0.006 | 0.000 | 0.001 | 0.000 |
| probe_lr_xfer | 0.900 | 0.853 | 0.20 (0.20) | 0.006 | 0.000 | 0.001 | 0.000 |
| probe_lr_xfer | 0.900 | 0.853 | 0.30 (0.30) | 0.006 | 0.000 | 0.001 | 0.000 |
| probe_lr_xfer | 0.900 | 0.853 | half_base (0.46) | 0.006 | 0.000 | 0.001 | 0.000 |
| p_gm_platt_xfer | 0.883 | 0.825 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.883 | 0.825 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.883 | 0.825 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.883 | 0.825 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.868 | 0.836 | 0.10 (0.10) | 0.006 | 0.000 | 0.004 | 0.000 |
| seq_len_lr_xfer | 0.868 | 0.836 | 0.20 (0.20) | 0.006 | 0.000 | 0.004 | 0.000 |
| seq_len_lr_xfer | 0.868 | 0.836 | 0.30 (0.30) | 0.006 | 0.000 | 0.004 | 0.000 |
| seq_len_lr_xfer | 0.868 | 0.836 | half_base (0.46) | 0.006 | 0.000 | 0.004 | 0.000 |

Figures: `figures/`.
