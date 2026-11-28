# cp3_adv_qwen2.5-coder-14b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-14B-Instruct` (rev `aedcc2d4`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 3.6% | 4.1% | -0.5 | 8 | 18 | 0.0755 |
| advising_boolean | 375 | 61.9% | 53.9% | 8.0 | 52 | 22 | 0.000643 |
| advising_count | 315 | 39.0% | 35.2% | 3.8 | 12 | 0 | 0.000488 |
| **pooled** | 2647 | 16.1% | 14.8% | 1.2 | 72 | 40 | 0.00322 |

Pooled drop 95% CI: [-0.9, 3.4] pts (176 distinct clean questions). Identical SQL for both twins in 18.3% of pairs. No closing fence (cap or loop guard): clean 1.5%, perturbed 2.5%. Execution errors: clean 5.7%, perturbed 6.8%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.612 [0.510, 0.718] | 0.616 [0.514, 0.718] |
| p_min | 0.690 [0.567, 0.797] | 0.690 [0.587, 0.777] |
| seq_logprob | 0.554 [0.455, 0.656] | 0.583 [0.494, 0.668] |
| neg_entropy | 0.609 [0.508, 0.713] | 0.612 [0.513, 0.714] |
| p_gm_platt | 0.586 [0.472, 0.695] | 0.595 [0.490, 0.701] |
| seq_platt | 0.542 [0.446, 0.642] | 0.568 [0.477, 0.661] |
| seq_len_lr | 0.527 [0.437, 0.619] | 0.530 [0.438, 0.616] |
| probe_lr | 0.847 [0.759, 0.923] | 0.867 [0.802, 0.922] |
| probe_mlp | 0.795 [0.704, 0.877] | 0.799 [0.718, 0.869] |
| probe_lr_xfer | 0.524 [0.413, 0.644] | 0.540 [0.440, 0.631] |
| p_gm_platt_xfer | 0.612 [0.510, 0.718] | 0.616 [0.514, 0.718] |
| seq_len_lr_xfer | 0.532 [0.433, 0.634] | 0.562 [0.477, 0.650] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.939 | 0.161 | 0.778 | 0.738 |
| p_gm | perturbed | 0.939 | 0.148 | 0.790 | 0.749 |
| p_gm_platt | clean | 0.147 | 0.161 | 0.032 | 0.135 |
| p_gm_platt | perturbed | 0.149 | 0.148 | 0.024 | 0.125 |
| seq_platt | clean | 0.148 | 0.161 | 0.059 | 0.134 |
| seq_platt | perturbed | 0.150 | 0.148 | 0.002 | 0.125 |
| seq_len_lr | clean | 0.146 | 0.161 | 0.071 | 0.136 |
| seq_len_lr | perturbed | 0.147 | 0.148 | 0.029 | 0.128 |
| probe_lr | clean | 0.122 | 0.161 | 0.104 | 0.100 |
| probe_lr | perturbed | 0.113 | 0.148 | 0.079 | 0.096 |
| probe_mlp | clean | 0.214 | 0.161 | 0.112 | 0.135 |
| probe_mlp | perturbed | 0.197 | 0.148 | 0.095 | 0.126 |
| probe_lr_xfer | clean | 0.383 | 0.161 | 0.284 | 0.267 |
| probe_lr_xfer | perturbed | 0.404 | 0.148 | 0.299 | 0.277 |
| p_gm_platt_xfer | clean | 0.762 | 0.161 | 0.601 | 0.494 |
| p_gm_platt_xfer | perturbed | 0.763 | 0.148 | 0.614 | 0.502 |
| seq_len_lr_xfer | clean | 0.342 | 0.161 | 0.219 | 0.220 |
| seq_len_lr_xfer | perturbed | 0.351 | 0.148 | 0.217 | 0.213 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 425 clean-correct pairs, 72 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0018 | 0.0046 | 0.411 [0.264, 0.551] | 0.557 | 0.0171 | 0.611 |
| p_min | 0.0135 | -0.0165 | 0.589 [0.457, 0.703] | 0.678 | 0.0174 | 0.417 |
| seq_logprob | -0.1139 | -0.2923 | 0.521 [0.370, 0.689] | 0.629 | 0.5693 | 0.458 |
| neg_entropy | -0.0021 | 0.0119 | 0.460 [0.273, 0.604] | 0.545 | 0.2803 | 0.556 |
| p_gm_platt | 0.0027 | 0.0125 | 0.379 [0.255, 0.500] | 0.523 | 0.0012 | 0.611 |
| seq_platt | -0.0009 | -0.0041 | 0.519 [0.373, 0.680] | 0.608 | 0.6196 | 0.458 |
| seq_len_lr | -0.0033 | -0.0005 | 0.483 [0.344, 0.630] | 0.571 | 0.6580 | 0.458 |
| probe_lr | -0.0011 | -0.3523 | 0.728 [0.596, 0.898] | 0.847 | 0.0000 | 0.306 |
| probe_mlp | -0.0303 | -0.2224 | 0.717 [0.558, 0.892] | 0.708 | 0.0000 | 0.292 |
| probe_lr_xfer | 0.0160 | -0.0374 | 0.598 [0.465, 0.764] | 0.722 | 0.0091 | 0.375 |
| p_gm_platt_xfer | -0.0008 | 0.0097 | 0.400 [0.261, 0.532] | 0.557 | 0.0072 | 0.611 |
| seq_len_lr_xfer | 0.0100 | -0.0176 | 0.529 [0.394, 0.705] | 0.648 | 0.4344 | 0.500 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -2.58, R→W 9.08; flip AUROC from length increase alone 0.623 [0.486, 0.817].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 70 | 8 | 0.248 | 0.750 |
| advising_boolean | 232 | 52 | 0.330 | 0.712 |
| advising_count | 123 | 12 | 0.725 | 0.083 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [0.035, 0.682] | [0.000, 0.972] | [0.000, 0.906] | [0.278, 1.000] |
| advising_boolean | [0.201, 0.441] | [0.329, 0.689] | [0.285, 0.629] | [0.554, 0.959] |
| advising_count | [0.616, 0.873] | [0.642, 0.914] | [0.546, 0.913] | [0.088, 1.000] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (176 clean-correct pairs, 10 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.411 | 0.470 [0.320, 0.624] | 0.328 |
| p_min | 0.589 | 0.552 [0.421, 0.678] | 0.630 |
| seq_logprob | 0.521 | 0.452 [0.308, 0.593] | 0.295 |
| neg_entropy | 0.460 | 0.521 [0.343, 0.666] | 0.340 |
| p_gm_platt | 0.379 | 0.411 [0.283, 0.544] | 0.336 |
| seq_platt | 0.519 | 0.456 [0.318, 0.587] | 0.301 |
| seq_len_lr | 0.483 | 0.464 [0.327, 0.603] | 0.333 |
| probe_lr | 0.728 | 0.723 [0.585, 0.901] | 0.705 |
| probe_mlp | 0.717 | 0.717 [0.557, 0.892] | 0.703 |
| probe_lr_xfer | 0.598 | 0.549 [0.423, 0.694] | 0.611 |
| p_gm_platt_xfer | 0.400 | 0.445 [0.307, 0.585] | 0.338 |
| seq_len_lr_xfer | 0.529 | 0.443 [0.305, 0.571] | 0.284 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.830, perturbed 0.852. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.800 | 0.801 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.800 | 0.801 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.800 | 0.801 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.800 | 0.801 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.734 | 0.755 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.734 | 0.755 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.734 | 0.755 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.734 | 0.755 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.808 | 0.804 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.808 | 0.804 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.808 | 0.804 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.808 | 0.804 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.801 | 0.807 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.801 | 0.807 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.801 | 0.807 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.801 | 0.807 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.808 | 0.809 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.808 | 0.809 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.808 | 0.809 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.808 | 0.809 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.815 | 0.820 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.815 | 0.820 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.815 | 0.820 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.815 | 0.820 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.843 | 0.850 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.843 | 0.850 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.843 | 0.850 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.843 | 0.850 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.629 | 0.657 | 0.10 (0.10) | 0.011 | 0.000 | 0.004 | 0.000 |
| probe_lr | 0.629 | 0.657 | 0.20 (0.20) | 0.091 | 0.188 | 0.081 | 0.274 |
| probe_lr | 0.629 | 0.657 | 0.30 (0.30) | 0.114 | 0.300 | 0.094 | 0.321 |
| probe_lr | 0.629 | 0.657 | half_base (0.41) | 0.199 | 0.400 | 0.195 | 0.488 |
| probe_mlp | 0.693 | 0.708 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.693 | 0.708 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.693 | 0.708 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.693 | 0.708 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.789 | 0.813 | 0.10 (0.10) | 0.011 | 0.000 | 0.009 | 0.000 |
| probe_lr_xfer | 0.789 | 0.813 | 0.20 (0.20) | 0.011 | 0.000 | 0.009 | 0.000 |
| probe_lr_xfer | 0.789 | 0.813 | 0.30 (0.30) | 0.011 | 0.000 | 0.009 | 0.000 |
| probe_lr_xfer | 0.789 | 0.813 | half_base (0.41) | 0.017 | 0.333 | 0.013 | 0.235 |
| p_gm_platt_xfer | 0.800 | 0.801 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.800 | 0.801 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.800 | 0.801 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.800 | 0.801 | half_base (0.41) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.804 | 0.809 | 0.10 (0.10) | 0.006 | 0.000 | 0.007 | 0.000 |
| seq_len_lr_xfer | 0.804 | 0.809 | 0.20 (0.20) | 0.006 | 0.000 | 0.007 | 0.000 |
| seq_len_lr_xfer | 0.804 | 0.809 | 0.30 (0.30) | 0.006 | 0.000 | 0.007 | 0.000 |
| seq_len_lr_xfer | 0.804 | 0.809 | half_base (0.41) | 0.017 | 0.333 | 0.023 | 0.500 |

Figures: `figures/`.
