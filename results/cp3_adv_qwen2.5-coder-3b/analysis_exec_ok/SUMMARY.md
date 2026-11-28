# cp3_adv_qwen2.5-coder-3b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-3B-Instruct` (rev `488639f1`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 0.8% | 1.1% | -0.4 | 0 | 7 | 0.0156 |
| advising_boolean | 375 | 24.8% | 29.9% | -5.1 | 21 | 40 | 0.0204 |
| advising_count | 315 | 21.3% | 24.8% | -3.5 | 18 | 29 | 0.144 |
| **pooled** | 2647 | 6.6% | 8.0% | -1.4 | 39 | 76 | 0.000717 |

Pooled drop 95% CI: [-3.6, 0.6] pts (176 distinct clean questions). Identical SQL for both twins in 9.5% of pairs. No closing fence (cap or loop guard): clean 3.6%, perturbed 4.2%. Execution errors: clean 47.8%, perturbed 50.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.426 [0.232, 0.622] | 0.585 [0.425, 0.729] |
| p_min | 0.470 [0.319, 0.620] | 0.580 [0.482, 0.673] |
| seq_logprob | 0.713 [0.555, 0.854] | 0.680 [0.574, 0.769] |
| neg_entropy | 0.432 [0.226, 0.627] | 0.565 [0.408, 0.713] |
| p_gm_platt | 0.428 [0.228, 0.627] | 0.554 [0.399, 0.703] |
| seq_platt | 0.698 [0.517, 0.858] | 0.664 [0.554, 0.762] |
| seq_len_lr | 0.717 [0.544, 0.876] | 0.638 [0.533, 0.735] |
| probe_lr | 0.916 [0.823, 0.984] | 0.866 [0.807, 0.912] |
| probe_mlp | 0.686 [0.525, 0.828] | 0.743 [0.661, 0.818] |
| probe_lr_xfer | 0.712 [0.536, 0.868] | 0.703 [0.566, 0.822] |
| p_gm_platt_xfer | 0.426 [0.232, 0.622] | 0.585 [0.425, 0.729] |
| seq_len_lr_xfer | 0.730 [0.576, 0.874] | 0.681 [0.578, 0.768] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.854 | 0.066 | 0.788 | 0.687 |
| p_gm | perturbed | 0.859 | 0.080 | 0.779 | 0.681 |
| p_gm_platt | clean | 0.077 | 0.066 | 0.011 | 0.063 |
| p_gm_platt | perturbed | 0.079 | 0.080 | 0.013 | 0.073 |
| seq_platt | clean | 0.078 | 0.066 | 0.023 | 0.059 |
| seq_platt | perturbed | 0.079 | 0.080 | 0.015 | 0.071 |
| seq_len_lr | clean | 0.078 | 0.066 | 0.017 | 0.059 |
| seq_len_lr | perturbed | 0.078 | 0.080 | 0.023 | 0.071 |
| probe_lr | clean | 0.047 | 0.066 | 0.040 | 0.044 |
| probe_lr | perturbed | 0.056 | 0.080 | 0.049 | 0.065 |
| probe_mlp | clean | 0.073 | 0.066 | 0.060 | 0.068 |
| probe_mlp | perturbed | 0.074 | 0.080 | 0.047 | 0.075 |
| probe_lr_xfer | clean | 0.244 | 0.066 | 0.184 | 0.142 |
| probe_lr_xfer | perturbed | 0.260 | 0.080 | 0.194 | 0.149 |
| p_gm_platt_xfer | clean | 0.448 | 0.066 | 0.382 | 0.220 |
| p_gm_platt_xfer | perturbed | 0.457 | 0.080 | 0.379 | 0.220 |
| seq_len_lr_xfer | clean | 0.081 | 0.066 | 0.062 | 0.068 |
| seq_len_lr_xfer | perturbed | 0.090 | 0.080 | 0.067 | 0.083 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 175 clean-correct pairs, 39 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | 0.0245 | 0.0140 | 0.590 [0.415, 0.739] | 0.642 | 0.0889 | 0.436 |
| p_min | 0.0800 | -0.0120 | 0.698 [0.578, 0.815] | 0.665 | 0.0002 | 0.308 |
| seq_logprob | 0.0583 | -2.8328 | 0.749 [0.652, 0.863] | 0.785 | 0.0000 | 0.154 |
| neg_entropy | 0.0540 | 0.0337 | 0.606 [0.406, 0.752] | 0.614 | 0.0441 | 0.487 |
| p_gm_platt | 0.0160 | 0.0003 | 0.610 [0.458, 0.757] | 0.601 | 0.0358 | 0.436 |
| seq_platt | 0.0067 | -0.0278 | 0.756 [0.653, 0.875] | 0.776 | 0.0000 | 0.154 |
| seq_len_lr | -0.0009 | -0.0350 | 0.739 [0.636, 0.859] | 0.740 | 0.0000 | 0.179 |
| probe_lr | 0.0168 | -0.1547 | 0.676 [0.530, 0.829] | 0.839 | 0.0008 | 0.077 |
| probe_mlp | 0.0202 | -0.0949 | 0.660 [0.506, 0.815] | 0.754 | 0.0024 | 0.513 |
| probe_lr_xfer | 0.0765 | -0.1389 | 0.791 [0.659, 0.881] | 0.727 | 0.0000 | 0.179 |
| p_gm_platt_xfer | 0.0686 | 0.0146 | 0.616 [0.457, 0.758] | 0.642 | 0.0281 | 0.436 |
| seq_len_lr_xfer | 0.0217 | -0.0577 | 0.727 [0.617, 0.846] | 0.784 | 0.0000 | 0.154 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 5.53, R→W 18.13; flip AUROC from length increase alone 0.635 [0.515, 0.783].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 15 | 0 | n/a | n/a |
| advising_boolean | 93 | 21 | 0.496 | 0.476 |
| advising_count | 67 | 18 | 0.658 | 0.389 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [n/a, n/a] | [n/a, n/a] | [n/a, n/a] | [n/a, n/a] |
| advising_boolean | [0.250, 0.657] | [0.589, 0.824] | [0.555, 0.843] | [0.531, 0.839] |
| advising_count | [0.363, 0.924] | [0.624, 1.000] | [0.563, 0.988] | [0.347, 0.972] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (65 clean-correct pairs, 8 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.590 | 0.644 [0.495, 0.788] | 0.792 |
| p_min | 0.698 | 0.666 [0.534, 0.786] | 0.754 |
| seq_logprob | 0.749 | 0.621 [0.465, 0.767] | 0.827 |
| neg_entropy | 0.606 | 0.677 [0.499, 0.812] | 0.886 |
| p_gm_platt | 0.610 | 0.666 [0.532, 0.799] | 0.682 |
| seq_platt | 0.756 | 0.678 [0.535, 0.799] | 0.814 |
| seq_len_lr | 0.739 | 0.726 [0.603, 0.828] | 0.853 |
| probe_lr | 0.676 | 0.641 [0.459, 0.803] | 0.362 |
| probe_mlp | 0.660 | 0.599 [0.428, 0.764] | 0.515 |
| probe_lr_xfer | 0.791 | 0.758 [0.592, 0.857] | 0.952 |
| p_gm_platt_xfer | 0.616 | 0.666 [0.523, 0.797] | 0.743 |
| seq_len_lr_xfer | 0.727 | 0.609 [0.460, 0.736] | 0.737 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.932, perturbed 0.920. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.929 | 0.864 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.929 | 0.864 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.929 | 0.864 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.929 | 0.864 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.946 | 0.890 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.946 | 0.890 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.946 | 0.890 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.946 | 0.890 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.864 | 0.855 | 0.10 (0.10) | 0.011 | 0.000 | 0.015 | 0.375 |
| seq_logprob | 0.864 | 0.855 | 0.20 (0.20) | 0.011 | 0.000 | 0.015 | 0.375 |
| seq_logprob | 0.864 | 0.855 | 0.30 (0.30) | 0.011 | 0.000 | 0.015 | 0.375 |
| seq_logprob | 0.864 | 0.855 | half_base (0.47) | 0.017 | 0.333 | 0.021 | 0.436 |
| neg_entropy | 0.935 | 0.872 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.935 | 0.872 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.935 | 0.872 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.935 | 0.872 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.928 | 0.877 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.928 | 0.877 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.928 | 0.877 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.928 | 0.877 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.866 | 0.859 | 0.10 (0.10) | 0.011 | 0.000 | 0.016 | 0.349 |
| seq_platt | 0.866 | 0.859 | 0.20 (0.20) | 0.011 | 0.000 | 0.016 | 0.349 |
| seq_platt | 0.866 | 0.859 | 0.30 (0.30) | 0.011 | 0.000 | 0.016 | 0.349 |
| seq_platt | 0.866 | 0.859 | half_base (0.47) | 0.017 | 0.333 | 0.023 | 0.426 |
| seq_len_lr | 0.864 | 0.871 | 0.10 (0.10) | 0.006 | 0.000 | 0.012 | 0.545 |
| seq_len_lr | 0.864 | 0.871 | 0.20 (0.20) | 0.006 | 0.000 | 0.012 | 0.545 |
| seq_len_lr | 0.864 | 0.871 | 0.30 (0.30) | 0.006 | 0.000 | 0.012 | 0.545 |
| seq_len_lr | 0.864 | 0.871 | half_base (0.47) | 0.006 | 0.000 | 0.012 | 0.545 |
| probe_lr | 0.803 | 0.802 | 0.10 (0.10) | 0.011 | 0.000 | 0.000 | 1.000 |
| probe_lr | 0.803 | 0.802 | 0.20 (0.20) | 0.011 | 0.000 | 0.000 | 1.000 |
| probe_lr | 0.803 | 0.802 | 0.30 (0.30) | 0.011 | 0.000 | 0.000 | 1.000 |
| probe_lr | 0.803 | 0.802 | half_base (0.47) | 0.091 | 0.438 | 0.093 | 0.628 |
| probe_mlp | 0.885 | 0.856 | 0.10 (0.10) | 0.006 | 0.000 | 0.002 | 0.833 |
| probe_mlp | 0.885 | 0.856 | 0.20 (0.20) | 0.006 | 0.000 | 0.002 | 0.833 |
| probe_mlp | 0.885 | 0.856 | 0.30 (0.30) | 0.006 | 0.000 | 0.002 | 0.833 |
| probe_mlp | 0.885 | 0.856 | half_base (0.47) | 0.006 | 0.000 | 0.002 | 0.833 |
| probe_lr_xfer | 0.866 | 0.833 | 0.10 (0.10) | 0.006 | 0.000 | 0.005 | 0.000 |
| probe_lr_xfer | 0.866 | 0.833 | 0.20 (0.20) | 0.006 | 0.000 | 0.005 | 0.000 |
| probe_lr_xfer | 0.866 | 0.833 | 0.30 (0.30) | 0.006 | 0.000 | 0.005 | 0.000 |
| probe_lr_xfer | 0.866 | 0.833 | half_base (0.47) | 0.006 | 0.000 | 0.005 | 0.000 |
| p_gm_platt_xfer | 0.929 | 0.864 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.929 | 0.864 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.929 | 0.864 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.929 | 0.864 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.864 | 0.860 | 0.10 (0.10) | 0.006 | 0.000 | 0.009 | 0.320 |
| seq_len_lr_xfer | 0.864 | 0.860 | 0.20 (0.20) | 0.006 | 0.000 | 0.009 | 0.320 |
| seq_len_lr_xfer | 0.864 | 0.860 | 0.30 (0.30) | 0.006 | 0.000 | 0.009 | 0.320 |
| seq_len_lr_xfer | 0.864 | 0.860 | half_base (0.47) | 0.006 | 0.000 | 0.009 | 0.320 |

Figures: `figures/`.
