# cp3_ft_syn_adv_qwen2.5-coder-1.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 1.3% | 1.4% | -0.1 | 2 | 4 | 0.688 |
| advising_boolean | 375 | 17.6% | 14.1% | 3.5 | 47 | 34 | 0.182 |
| advising_count | 315 | 18.4% | 17.5% | 1.0 | 30 | 27 | 0.791 |
| **pooled** | 2647 | 5.7% | 5.1% | 0.5 | 79 | 65 | 0.279 |

Pooled drop 95% CI: [-2.0, 3.3] pts (176 distinct clean questions). Identical SQL for both twins in 13.9% of pairs. No closing fence (cap or loop guard): clean 4.1%, perturbed 4.9%. Execution errors: clean 36.6%, perturbed 34.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.445 [0.208, 0.724] | 0.495 [0.333, 0.644] |
| p_min | 0.591 [0.388, 0.821] | 0.632 [0.508, 0.738] |
| seq_logprob | 0.594 [0.376, 0.801] | 0.631 [0.487, 0.749] |
| neg_entropy | 0.433 [0.182, 0.721] | 0.487 [0.321, 0.640] |
| p_gm_platt | 0.347 [0.130, 0.562] | 0.334 [0.218, 0.463] |
| seq_platt | 0.552 [0.313, 0.773] | 0.595 [0.466, 0.698] |
| seq_len_lr | 0.621 [0.384, 0.848] | 0.650 [0.516, 0.764] |
| probe_lr | 0.763 [0.600, 0.918] | 0.898 [0.807, 0.958] |
| probe_mlp | 0.743 [0.587, 0.903] | 0.840 [0.758, 0.904] |
| probe_lr_xfer | 0.647 [0.382, 0.911] | 0.681 [0.515, 0.804] |
| p_gm_platt_xfer | 0.445 [0.208, 0.724] | 0.495 [0.333, 0.644] |
| seq_len_lr_xfer | 0.584 [0.381, 0.786] | 0.626 [0.483, 0.744] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.905 | 0.057 | 0.848 | 0.777 |
| p_gm | perturbed | 0.905 | 0.051 | 0.853 | 0.780 |
| p_gm_platt | clean | 0.051 | 0.057 | 0.005 | 0.054 |
| p_gm_platt | perturbed | 0.052 | 0.051 | 0.000 | 0.049 |
| seq_platt | clean | 0.050 | 0.057 | 0.016 | 0.054 |
| seq_platt | perturbed | 0.052 | 0.051 | 0.010 | 0.049 |
| seq_len_lr | clean | 0.048 | 0.057 | 0.012 | 0.053 |
| seq_len_lr | perturbed | 0.052 | 0.051 | 0.010 | 0.048 |
| probe_lr | clean | 0.039 | 0.057 | 0.061 | 0.055 |
| probe_lr | perturbed | 0.038 | 0.051 | 0.029 | 0.039 |
| probe_mlp | clean | 0.057 | 0.057 | 0.056 | 0.060 |
| probe_mlp | perturbed | 0.047 | 0.051 | 0.028 | 0.043 |
| probe_lr_xfer | clean | 0.144 | 0.057 | 0.095 | 0.077 |
| probe_lr_xfer | perturbed | 0.147 | 0.051 | 0.100 | 0.076 |
| p_gm_platt_xfer | clean | 0.485 | 0.057 | 0.431 | 0.262 |
| p_gm_platt_xfer | perturbed | 0.482 | 0.051 | 0.431 | 0.256 |
| seq_len_lr_xfer | clean | 0.168 | 0.057 | 0.126 | 0.105 |
| seq_len_lr_xfer | perturbed | 0.181 | 0.051 | 0.146 | 0.106 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 150 clean-correct pairs, 79 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0034 | 0.0342 | 0.268 [0.139, 0.515] | 0.712 | 0.0000 | 0.759 |
| p_min | 0.0047 | -0.0229 | 0.543 [0.406, 0.734] | 0.786 | 0.3663 | 0.456 |
| seq_logprob | -0.3157 | 0.6622 | 0.388 [0.248, 0.628] | 0.735 | 0.0185 | 0.595 |
| neg_entropy | -0.0089 | 0.0918 | 0.224 [0.098, 0.474] | 0.682 | 0.0000 | 0.835 |
| p_gm_platt | -0.0032 | 0.0052 | 0.227 [0.095, 0.482] | 0.341 | 0.0000 | 0.671 |
| seq_platt | -0.0024 | 0.0088 | 0.387 [0.245, 0.633] | 0.694 | 0.0168 | 0.595 |
| seq_len_lr | -0.0026 | -0.0045 | 0.520 [0.313, 0.803] | 0.650 | 0.6788 | 0.418 |
| probe_lr | 0.1681 | -0.1767 | 0.826 [0.637, 0.953] | 0.873 | 0.0000 | 0.177 |
| probe_mlp | 0.0676 | -0.1211 | 0.710 [0.480, 0.906] | 0.810 | 0.0000 | 0.342 |
| probe_lr_xfer | -0.0152 | -0.0957 | 0.493 [0.259, 0.766] | 0.728 | 0.8774 | 0.532 |
| p_gm_platt_xfer | 0.0030 | 0.0937 | 0.313 [0.156, 0.568] | 0.712 | 0.0001 | 0.759 |
| seq_len_lr_xfer | -0.0053 | 0.0376 | 0.412 [0.271, 0.622] | 0.735 | 0.0640 | 0.582 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -0.56, R→W 6.62; flip AUROC from length increase alone 0.700 [0.533, 0.875].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 26 | 2 | 1.000 | 0.000 |
| advising_boolean | 66 | 47 | 0.113 | 0.809 |
| advising_count | 58 | 30 | 0.371 | 0.733 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [1.000, 1.000] | [1.000, 1.000] | [1.000, 1.000] | [1.000, 1.000] |
| advising_boolean | [0.032, 0.268] | [0.173, 0.460] | [0.303, 0.656] | [0.741, 0.999] |
| advising_count | [0.200, 0.981] | [0.395, 0.991] | [0.316, 1.000] | [0.182, 0.947] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (46 clean-correct pairs, 3 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.268 | 0.317 [0.181, 0.578] | 0.349 |
| p_min | 0.543 | 0.515 [0.380, 0.702] | 0.481 |
| seq_logprob | 0.388 | 0.324 [0.189, 0.538] | 0.287 |
| neg_entropy | 0.224 | 0.302 [0.156, 0.557] | 0.388 |
| p_gm_platt | 0.227 | 0.233 [0.099, 0.489] | 0.411 |
| seq_platt | 0.387 | 0.316 [0.184, 0.515] | 0.287 |
| seq_len_lr | 0.520 | 0.385 [0.160, 0.651] | 0.442 |
| probe_lr | 0.826 | 0.710 [0.481, 0.922] | 0.667 |
| probe_mlp | 0.710 | 0.648 [0.382, 0.867] | 0.442 |
| probe_lr_xfer | 0.493 | 0.468 [0.244, 0.742] | 0.496 |
| p_gm_platt_xfer | 0.313 | 0.348 [0.194, 0.591] | 0.403 |
| seq_len_lr_xfer | 0.412 | 0.314 [0.161, 0.511] | 0.380 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.943, perturbed 0.949. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.932 | 0.934 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.932 | 0.934 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.932 | 0.934 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.932 | 0.934 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.904 | 0.913 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.904 | 0.913 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.904 | 0.913 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.904 | 0.913 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.899 | 0.912 | 0.10 (0.10) | 0.006 | 0.000 | 0.012 | 0.438 |
| seq_logprob | 0.899 | 0.912 | 0.20 (0.20) | 0.006 | 0.000 | 0.012 | 0.438 |
| seq_logprob | 0.899 | 0.912 | 0.30 (0.30) | 0.006 | 0.000 | 0.012 | 0.438 |
| seq_logprob | 0.899 | 0.912 | half_base (0.47) | 0.006 | 0.000 | 0.012 | 0.438 |
| neg_entropy | 0.939 | 0.936 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.939 | 0.936 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.939 | 0.936 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.939 | 0.936 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.959 | 0.970 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.959 | 0.970 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.959 | 0.970 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.959 | 0.970 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.924 | 0.938 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.924 | 0.938 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.924 | 0.938 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.924 | 0.938 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.909 | 0.926 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.909 | 0.926 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.909 | 0.926 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.909 | 0.926 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.867 | 0.846 | 0.10 (0.10) | 0.006 | 0.000 | 0.003 | 0.000 |
| probe_lr | 0.867 | 0.846 | 0.20 (0.20) | 0.006 | 0.000 | 0.003 | 0.000 |
| probe_lr | 0.867 | 0.846 | 0.30 (0.30) | 0.023 | 0.250 | 0.015 | 0.375 |
| probe_lr | 0.867 | 0.846 | half_base (0.47) | 0.028 | 0.400 | 0.022 | 0.373 |
| probe_mlp | 0.883 | 0.864 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.883 | 0.864 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.883 | 0.864 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.883 | 0.864 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.874 | 0.886 | 0.10 (0.10) | 0.006 | 0.000 | 0.004 | 0.000 |
| probe_lr_xfer | 0.874 | 0.886 | 0.20 (0.20) | 0.006 | 0.000 | 0.004 | 0.000 |
| probe_lr_xfer | 0.874 | 0.886 | 0.30 (0.30) | 0.006 | 0.000 | 0.004 | 0.000 |
| probe_lr_xfer | 0.874 | 0.886 | half_base (0.47) | 0.040 | 0.429 | 0.024 | 0.556 |
| p_gm_platt_xfer | 0.932 | 0.934 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.932 | 0.934 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.932 | 0.934 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.932 | 0.934 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.900 | 0.912 | 0.10 (0.10) | 0.006 | 0.000 | 0.012 | 0.485 |
| seq_len_lr_xfer | 0.900 | 0.912 | 0.20 (0.20) | 0.006 | 0.000 | 0.012 | 0.485 |
| seq_len_lr_xfer | 0.900 | 0.912 | 0.30 (0.30) | 0.006 | 0.000 | 0.012 | 0.485 |
| seq_len_lr_xfer | 0.900 | 0.912 | half_base (0.47) | 0.006 | 0.000 | 0.012 | 0.485 |

Figures: `figures/`.
