# cp3_adv_deepseek-coder-6.7b: auto-generated results summary (label `ts_ok`)

Model `deepseek-ai/deepseek-coder-6.7b-instruct` (rev `e5d64add`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 1.9% | 2.0% | -0.2 | 13 | 16 | 0.711 |
| advising_boolean | 375 | 21.6% | 22.9% | -1.3 | 41 | 46 | 0.668 |
| advising_count | 315 | 31.1% | 27.6% | 3.5 | 15 | 4 | 0.0192 |
| **pooled** | 2647 | 8.2% | 8.0% | 0.1 | 69 | 66 | 0.863 |

Pooled drop 95% CI: [-2.1, 2.5] pts (176 distinct clean questions). Identical SQL for both twins in 7.3% of pairs. No closing fence (cap or loop guard): clean 23.9%, perturbed 26.2%. Execution errors: clean 27.3%, perturbed 31.1%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.778 [0.677, 0.866] | 0.701 [0.596, 0.788] |
| p_min | 0.637 [0.526, 0.761] | 0.689 [0.611, 0.757] |
| seq_logprob | 0.678 [0.563, 0.795] | 0.744 [0.667, 0.815] |
| neg_entropy | 0.784 [0.672, 0.881] | 0.702 [0.593, 0.792] |
| p_gm_platt | 0.767 [0.667, 0.856] | 0.685 [0.579, 0.775] |
| seq_platt | 0.665 [0.552, 0.784] | 0.738 [0.660, 0.811] |
| seq_len_lr | 0.694 [0.583, 0.806] | 0.733 [0.655, 0.806] |
| probe_lr | 0.911 [0.846, 0.966] | 0.912 [0.870, 0.949] |
| probe_mlp | 0.805 [0.692, 0.895] | 0.802 [0.715, 0.874] |
| probe_lr_xfer | 0.758 [0.660, 0.850] | 0.799 [0.732, 0.856] |
| p_gm_platt_xfer | 0.778 [0.677, 0.866] | 0.701 [0.596, 0.788] |
| seq_len_lr_xfer | 0.616 [0.494, 0.734] | 0.706 [0.626, 0.784] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.936 | 0.082 | 0.854 | 0.802 |
| p_gm | perturbed | 0.937 | 0.080 | 0.856 | 0.805 |
| p_gm_platt | clean | 0.089 | 0.082 | 0.028 | 0.072 |
| p_gm_platt | perturbed | 0.091 | 0.080 | 0.028 | 0.073 |
| seq_platt | clean | 0.096 | 0.082 | 0.040 | 0.076 |
| seq_platt | perturbed | 0.091 | 0.080 | 0.013 | 0.070 |
| seq_len_lr | clean | 0.093 | 0.082 | 0.028 | 0.073 |
| seq_len_lr | perturbed | 0.090 | 0.080 | 0.010 | 0.071 |
| probe_lr | clean | 0.075 | 0.082 | 0.046 | 0.057 |
| probe_lr | perturbed | 0.073 | 0.080 | 0.043 | 0.063 |
| probe_mlp | clean | 0.139 | 0.082 | 0.085 | 0.089 |
| probe_mlp | perturbed | 0.119 | 0.080 | 0.056 | 0.074 |
| probe_lr_xfer | clean | 0.058 | 0.082 | 0.076 | 0.084 |
| probe_lr_xfer | perturbed | 0.062 | 0.080 | 0.057 | 0.076 |
| p_gm_platt_xfer | clean | 0.626 | 0.082 | 0.545 | 0.368 |
| p_gm_platt_xfer | perturbed | 0.628 | 0.080 | 0.547 | 0.371 |
| seq_len_lr_xfer | clean | 0.136 | 0.082 | 0.114 | 0.108 |
| seq_len_lr_xfer | perturbed | 0.120 | 0.080 | 0.063 | 0.085 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 216 clean-correct pairs, 69 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0015 | -0.0203 | 0.780 [0.659, 0.874] | 0.750 | 0.0000 | 0.174 |
| p_min | 0.0145 | -0.0838 | 0.766 [0.652, 0.867] | 0.710 | 0.0000 | 0.275 |
| seq_logprob | 0.3480 | -3.1879 | 0.768 [0.644, 0.872] | 0.807 | 0.0000 | 0.275 |
| neg_entropy | -0.0044 | -0.0405 | 0.752 [0.636, 0.844] | 0.759 | 0.0000 | 0.174 |
| p_gm_platt | 0.0012 | -0.0338 | 0.747 [0.635, 0.842] | 0.745 | 0.0000 | 0.174 |
| seq_platt | 0.0155 | -0.0448 | 0.765 [0.636, 0.872] | 0.810 | 0.0000 | 0.275 |
| seq_len_lr | 0.0129 | -0.0540 | 0.779 [0.652, 0.886] | 0.805 | 0.0000 | 0.232 |
| probe_lr | -0.0540 | -0.3890 | 0.733 [0.599, 0.867] | 0.785 | 0.0000 | 0.174 |
| probe_mlp | -0.0237 | -0.1749 | 0.711 [0.534, 0.875] | 0.727 | 0.0000 | 0.261 |
| probe_lr_xfer | 0.0094 | -0.0634 | 0.636 [0.532, 0.773] | 0.800 | 0.0013 | 0.261 |
| p_gm_platt_xfer | -0.0003 | -0.0297 | 0.775 [0.654, 0.866] | 0.750 | 0.0000 | 0.174 |
| seq_len_lr_xfer | 0.0293 | -0.0482 | 0.702 [0.549, 0.837] | 0.757 | 0.0000 | 0.304 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -8.46, R→W 10.96; flip AUROC from length increase alone 0.628 [0.443, 0.786].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 37 | 13 | 0.843 | 0.154 |
| advising_boolean | 81 | 41 | 0.757 | 0.244 |
| advising_count | 98 | 15 | 0.812 | 0.000 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [0.556, 0.843] | [0.556, 0.939] | [0.611, 0.924] | [0.806, 1.000] |
| advising_boolean | [0.590, 0.904] | [0.467, 0.847] | [0.450, 0.820] | [0.778, 0.972] |
| advising_count | [0.676, 0.904] | [0.694, 0.988] | [0.718, 0.988] | [0.341, 0.864] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (48 clean-correct pairs, 3 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.780 | 0.808 [0.679, 0.916] | 0.830 |
| p_min | 0.766 | 0.761 [0.650, 0.865] | 0.822 |
| seq_logprob | 0.768 | 0.800 [0.681, 0.889] | 0.844 |
| neg_entropy | 0.752 | 0.792 [0.643, 0.907] | 0.911 |
| p_gm_platt | 0.747 | 0.779 [0.664, 0.874] | 0.867 |
| seq_platt | 0.765 | 0.786 [0.675, 0.886] | 0.837 |
| seq_len_lr | 0.779 | 0.780 [0.660, 0.880] | 0.852 |
| probe_lr | 0.733 | 0.734 [0.599, 0.867] | 0.807 |
| probe_mlp | 0.711 | 0.690 [0.486, 0.870] | 0.919 |
| probe_lr_xfer | 0.636 | 0.550 [0.416, 0.711] | 0.570 |
| p_gm_platt_xfer | 0.775 | 0.811 [0.686, 0.911] | 0.837 |
| seq_len_lr_xfer | 0.702 | 0.663 [0.532, 0.821] | 0.815 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.915, perturbed 0.920. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.867 | 0.877 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.867 | 0.877 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.867 | 0.877 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.867 | 0.877 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.893 | 0.872 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.893 | 0.872 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.893 | 0.872 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.893 | 0.872 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.884 | 0.850 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.884 | 0.850 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.884 | 0.850 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.884 | 0.850 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.864 | 0.873 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.864 | 0.873 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.864 | 0.873 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.864 | 0.873 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.864 | 0.883 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.864 | 0.883 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.864 | 0.883 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.864 | 0.883 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.886 | 0.855 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.886 | 0.855 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.886 | 0.855 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.886 | 0.855 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.876 | 0.864 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.876 | 0.864 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.876 | 0.864 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.876 | 0.864 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.767 | 0.788 | 0.10 (0.10) | 0.006 | 0.000 | 0.010 | 0.423 |
| probe_lr | 0.767 | 0.788 | 0.20 (0.20) | 0.006 | 0.000 | 0.010 | 0.423 |
| probe_lr | 0.767 | 0.788 | 0.30 (0.30) | 0.040 | 0.286 | 0.042 | 0.527 |
| probe_lr | 0.767 | 0.788 | half_base (0.46) | 0.102 | 0.444 | 0.083 | 0.527 |
| probe_mlp | 0.834 | 0.821 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.834 | 0.821 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.834 | 0.821 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.834 | 0.821 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.856 | 0.833 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.856 | 0.833 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.856 | 0.833 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.856 | 0.833 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.867 | 0.877 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.867 | 0.877 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.867 | 0.877 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.867 | 0.877 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.901 | 0.863 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.901 | 0.863 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.901 | 0.863 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.901 | 0.863 | half_base (0.46) | 0.000 | n/a | 0.000 | n/a |

Figures: `figures/`.
