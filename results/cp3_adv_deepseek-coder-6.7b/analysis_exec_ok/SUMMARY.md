# cp3_adv_deepseek-coder-6.7b: auto-generated results summary (label `exec_ok`)

Model `deepseek-ai/deepseek-coder-6.7b-instruct` (rev `e5d64add`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 3.1% | 2.4% | 0.7 | 30 | 16 | 0.0541 |
| advising_boolean | 375 | 21.6% | 23.7% | -2.1 | 39 | 47 | 0.451 |
| advising_count | 315 | 39.4% | 32.4% | 7.0 | 28 | 6 | 0.000195 |
| **pooled** | 2647 | 10.0% | 9.0% | 1.1 | 97 | 69 | 0.0358 |

Pooled drop 95% CI: [-1.5, 3.9] pts (176 distinct clean questions). Identical SQL for both twins in 7.3% of pairs. No closing fence (cap or loop guard): clean 23.9%, perturbed 26.2%. Execution errors: clean 27.3%, perturbed 31.1%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.671 [0.528, 0.804] | 0.664 [0.566, 0.754] |
| p_min | 0.609 [0.484, 0.746] | 0.666 [0.587, 0.737] |
| seq_logprob | 0.677 [0.566, 0.792] | 0.731 [0.651, 0.802] |
| neg_entropy | 0.677 [0.529, 0.819] | 0.664 [0.562, 0.755] |
| p_gm_platt | 0.656 [0.510, 0.790] | 0.647 [0.545, 0.741] |
| seq_platt | 0.665 [0.554, 0.783] | 0.724 [0.643, 0.797] |
| seq_len_lr | 0.669 [0.557, 0.787] | 0.716 [0.634, 0.789] |
| probe_lr | 0.891 [0.823, 0.948] | 0.903 [0.862, 0.938] |
| probe_mlp | 0.819 [0.718, 0.898] | 0.801 [0.726, 0.871] |
| probe_lr_xfer | 0.759 [0.662, 0.854] | 0.790 [0.719, 0.850] |
| p_gm_platt_xfer | 0.671 [0.528, 0.804] | 0.664 [0.566, 0.754] |
| seq_len_lr_xfer | 0.637 [0.528, 0.755] | 0.700 [0.623, 0.776] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.936 | 0.100 | 0.835 | 0.786 |
| p_gm | perturbed | 0.937 | 0.090 | 0.847 | 0.797 |
| p_gm_platt | clean | 0.089 | 0.100 | 0.017 | 0.089 |
| p_gm_platt | perturbed | 0.091 | 0.090 | 0.020 | 0.081 |
| seq_platt | clean | 0.096 | 0.100 | 0.041 | 0.089 |
| seq_platt | perturbed | 0.091 | 0.090 | 0.018 | 0.077 |
| seq_len_lr | clean | 0.093 | 0.100 | 0.029 | 0.088 |
| seq_len_lr | perturbed | 0.090 | 0.090 | 0.013 | 0.078 |
| probe_lr | clean | 0.075 | 0.100 | 0.063 | 0.069 |
| probe_lr | perturbed | 0.073 | 0.090 | 0.049 | 0.069 |
| probe_mlp | clean | 0.139 | 0.100 | 0.074 | 0.092 |
| probe_mlp | perturbed | 0.119 | 0.090 | 0.053 | 0.078 |
| probe_lr_xfer | clean | 0.058 | 0.100 | 0.084 | 0.098 |
| probe_lr_xfer | perturbed | 0.062 | 0.090 | 0.061 | 0.082 |
| p_gm_platt_xfer | clean | 0.626 | 0.100 | 0.526 | 0.365 |
| p_gm_platt_xfer | perturbed | 0.628 | 0.090 | 0.538 | 0.369 |
| seq_len_lr_xfer | clean | 0.136 | 0.100 | 0.105 | 0.111 |
| seq_len_lr_xfer | perturbed | 0.120 | 0.090 | 0.061 | 0.089 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 266 clean-correct pairs, 97 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0008 | -0.0106 | 0.586 [0.422, 0.754] | 0.743 | 0.0195 | 0.433 |
| p_min | 0.0127 | -0.0871 | 0.753 [0.650, 0.841] | 0.742 | 0.0000 | 0.278 |
| seq_logprob | 0.3050 | -3.0056 | 0.753 [0.624, 0.858] | 0.769 | 0.0000 | 0.289 |
| neg_entropy | -0.0032 | -0.0197 | 0.567 [0.386, 0.729] | 0.740 | 0.0688 | 0.402 |
| p_gm_platt | 0.0011 | -0.0176 | 0.610 [0.464, 0.739] | 0.739 | 0.0029 | 0.433 |
| seq_platt | 0.0136 | -0.0563 | 0.752 [0.635, 0.856] | 0.768 | 0.0000 | 0.289 |
| seq_len_lr | 0.0114 | -0.0467 | 0.738 [0.632, 0.829] | 0.775 | 0.0000 | 0.268 |
| probe_lr | -0.0517 | -0.2981 | 0.676 [0.544, 0.800] | 0.793 | 0.0000 | 0.206 |
| probe_mlp | -0.0228 | -0.1900 | 0.714 [0.563, 0.858] | 0.693 | 0.0000 | 0.258 |
| probe_lr_xfer | 0.0055 | -0.0566 | 0.647 [0.547, 0.756] | 0.786 | 0.0001 | 0.247 |
| p_gm_platt_xfer | 0.0002 | -0.0145 | 0.603 [0.441, 0.756] | 0.743 | 0.0050 | 0.433 |
| seq_len_lr_xfer | 0.0239 | -0.1309 | 0.717 [0.585, 0.832] | 0.719 | 0.0000 | 0.309 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -7.89, R→W 18.54; flip AUROC from length increase alone 0.670 [0.512, 0.789].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 61 | 30 | 0.448 | 0.633 |
| advising_boolean | 81 | 39 | 0.740 | 0.256 |
| advising_count | 124 | 28 | 0.552 | 0.464 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [0.217, 0.823] | [0.809, 0.974] | [0.750, 0.907] | [0.640, 0.958] |
| advising_boolean | [0.556, 0.900] | [0.434, 0.847] | [0.425, 0.798] | [0.766, 0.974] |
| advising_count | [0.319, 0.855] | [0.280, 0.860] | [0.395, 0.913] | [0.401, 0.799] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (60 clean-correct pairs, 5 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.586 | 0.736 [0.618, 0.844] | 0.422 |
| p_min | 0.753 | 0.744 [0.642, 0.835] | 0.825 |
| seq_logprob | 0.753 | 0.672 [0.516, 0.807] | 0.491 |
| neg_entropy | 0.567 | 0.724 [0.591, 0.834] | 0.400 |
| p_gm_platt | 0.610 | 0.723 [0.611, 0.822] | 0.513 |
| seq_platt | 0.752 | 0.728 [0.626, 0.827] | 0.502 |
| seq_len_lr | 0.738 | 0.685 [0.566, 0.804] | 0.535 |
| probe_lr | 0.676 | 0.681 [0.553, 0.802] | 0.742 |
| probe_mlp | 0.714 | 0.684 [0.504, 0.841] | 0.924 |
| probe_lr_xfer | 0.647 | 0.547 [0.435, 0.674] | 0.382 |
| p_gm_platt_xfer | 0.603 | 0.740 [0.627, 0.844] | 0.444 |
| seq_len_lr_xfer | 0.717 | 0.655 [0.514, 0.811] | 0.553 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.892, perturbed 0.910. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.860 | 0.872 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.860 | 0.872 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.860 | 0.872 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.860 | 0.872 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.862 | 0.863 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.862 | 0.863 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.862 | 0.863 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.862 | 0.863 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.834 | 0.835 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.834 | 0.835 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.834 | 0.835 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.834 | 0.835 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.856 | 0.869 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.856 | 0.869 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.856 | 0.869 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.856 | 0.869 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.858 | 0.878 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.858 | 0.878 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.858 | 0.878 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.858 | 0.878 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.838 | 0.839 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.838 | 0.839 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.838 | 0.839 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.838 | 0.839 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.850 | 0.853 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.850 | 0.853 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.850 | 0.853 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.850 | 0.853 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.733 | 0.771 | 0.10 (0.10) | 0.006 | 0.000 | 0.010 | 0.423 |
| probe_lr | 0.733 | 0.771 | 0.20 (0.20) | 0.006 | 0.000 | 0.010 | 0.423 |
| probe_lr | 0.733 | 0.771 | 0.30 (0.30) | 0.040 | 0.286 | 0.042 | 0.500 |
| probe_lr | 0.733 | 0.771 | half_base (0.45) | 0.108 | 0.421 | 0.095 | 0.524 |
| probe_mlp | 0.784 | 0.803 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.784 | 0.803 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.784 | 0.803 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.784 | 0.803 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.815 | 0.818 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.815 | 0.818 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.815 | 0.818 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.815 | 0.818 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.860 | 0.872 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.860 | 0.872 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.860 | 0.872 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.860 | 0.872 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.845 | 0.846 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.845 | 0.846 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.845 | 0.846 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.845 | 0.846 | half_base (0.45) | 0.000 | n/a | 0.000 | n/a |

Figures: `figures/`.
