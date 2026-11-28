# cp3_ft_std_adv_qwen2.5-coder-1.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 0.8% | 1.1% | -0.4 | 0 | 7 | 0.0156 |
| advising_boolean | 375 | 9.9% | 8.0% | 1.9 | 33 | 26 | 0.435 |
| advising_count | 315 | 28.9% | 21.3% | 7.6 | 37 | 13 | 0.000936 |
| **pooled** | 2647 | 5.4% | 4.5% | 0.9 | 70 | 46 | 0.0323 |

Pooled drop 95% CI: [-1.4, 3.6] pts (176 distinct clean questions). Identical SQL for both twins in 12.0% of pairs. No closing fence (cap or loop guard): clean 6.5%, perturbed 5.0%. Execution errors: clean 36.5%, perturbed 35.7%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.631 [0.408, 0.811] | 0.528 [0.381, 0.678] |
| p_min | 0.701 [0.510, 0.853] | 0.691 [0.557, 0.795] |
| seq_logprob | 0.582 [0.392, 0.759] | 0.671 [0.518, 0.778] |
| neg_entropy | 0.572 [0.348, 0.758] | 0.506 [0.353, 0.656] |
| p_gm_platt | 0.575 [0.336, 0.770] | 0.493 [0.369, 0.618] |
| seq_platt | 0.558 [0.402, 0.724] | 0.643 [0.494, 0.752] |
| seq_len_lr | 0.531 [0.364, 0.751] | 0.656 [0.506, 0.763] |
| probe_lr | 0.732 [0.468, 0.946] | 0.888 [0.817, 0.946] |
| probe_mlp | 0.674 [0.431, 0.891] | 0.820 [0.697, 0.918] |
| probe_lr_xfer | 0.674 [0.466, 0.877] | 0.745 [0.616, 0.845] |
| p_gm_platt_xfer | 0.631 [0.408, 0.811] | 0.528 [0.381, 0.678] |
| seq_len_lr_xfer | 0.583 [0.394, 0.759] | 0.669 [0.518, 0.777] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.917 | 0.054 | 0.863 | 0.797 |
| p_gm | perturbed | 0.916 | 0.045 | 0.871 | 0.803 |
| p_gm_platt | clean | 0.046 | 0.054 | 0.008 | 0.051 |
| p_gm_platt | perturbed | 0.046 | 0.045 | 0.001 | 0.043 |
| seq_platt | clean | 0.044 | 0.054 | 0.012 | 0.052 |
| seq_platt | perturbed | 0.046 | 0.045 | 0.008 | 0.043 |
| seq_len_lr | clean | 0.043 | 0.054 | 0.025 | 0.052 |
| seq_len_lr | perturbed | 0.045 | 0.045 | 0.016 | 0.043 |
| probe_lr | clean | 0.037 | 0.054 | 0.050 | 0.050 |
| probe_lr | perturbed | 0.038 | 0.045 | 0.026 | 0.034 |
| probe_mlp | clean | 0.036 | 0.054 | 0.040 | 0.049 |
| probe_mlp | perturbed | 0.035 | 0.045 | 0.019 | 0.037 |
| probe_lr_xfer | clean | 0.314 | 0.054 | 0.268 | 0.195 |
| probe_lr_xfer | perturbed | 0.325 | 0.045 | 0.280 | 0.189 |
| p_gm_platt_xfer | clean | 0.565 | 0.054 | 0.511 | 0.323 |
| p_gm_platt_xfer | perturbed | 0.564 | 0.045 | 0.519 | 0.328 |
| seq_len_lr_xfer | clean | 0.184 | 0.054 | 0.154 | 0.117 |
| seq_len_lr_xfer | perturbed | 0.195 | 0.045 | 0.151 | 0.107 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 143 clean-correct pairs, 70 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | 0.0061 | -0.0115 | 0.650 [0.472, 0.761] | 0.602 | 0.0019 | 0.329 |
| p_min | -0.0127 | -0.0656 | 0.637 [0.458, 0.798] | 0.815 | 0.0046 | 0.257 |
| seq_logprob | -0.0407 | -0.0856 | 0.474 [0.203, 0.734] | 0.754 | 0.5954 | 0.543 |
| neg_entropy | 0.0290 | -0.0020 | 0.611 [0.417, 0.726] | 0.551 | 0.0224 | 0.543 |
| p_gm_platt | 0.0017 | -0.0038 | 0.653 [0.439, 0.774] | 0.440 | 0.0016 | 0.329 |
| seq_platt | 0.0020 | 0.0055 | 0.485 [0.230, 0.718] | 0.725 | 0.7574 | 0.543 |
| seq_len_lr | 0.0008 | 0.0085 | 0.460 [0.200, 0.727] | 0.757 | 0.4135 | 0.529 |
| probe_lr | 0.1343 | -0.0507 | 0.707 [0.510, 0.885] | 0.817 | 0.0000 | 0.386 |
| probe_mlp | 0.0700 | -0.0006 | 0.642 [0.383, 0.847] | 0.760 | 0.0033 | 0.486 |
| probe_lr_xfer | 0.0263 | -0.0558 | 0.515 [0.326, 0.781] | 0.820 | 0.7574 | 0.529 |
| p_gm_platt_xfer | 0.0128 | -0.0486 | 0.650 [0.464, 0.768] | 0.602 | 0.0020 | 0.329 |
| seq_len_lr_xfer | 0.0250 | 0.0571 | 0.469 [0.230, 0.687] | 0.752 | 0.5195 | 0.543 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.88, R→W -15.21; flip AUROC from length increase alone 0.307 [0.102, 0.540].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 15 | 0 | n/a | n/a |
| advising_boolean | 37 | 33 | 0.614 | 0.152 |
| advising_count | 91 | 37 | 0.603 | 0.486 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [n/a, n/a] | [n/a, n/a] | [n/a, n/a] | [n/a, n/a] |
| advising_boolean | [0.614, 0.692] | [0.311, 0.654] | [0.303, 0.692] | [0.773, 0.808] |
| advising_count | [0.351, 0.741] | [0.287, 0.765] | [0.273, 0.793] | [0.429, 0.866] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (51 clean-correct pairs, 11 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.650 | 0.607 [0.424, 0.724] | 0.700 |
| p_min | 0.637 | 0.701 [0.563, 0.813] | 0.764 |
| seq_logprob | 0.474 | 0.599 [0.393, 0.760] | 0.664 |
| neg_entropy | 0.611 | 0.543 [0.346, 0.691] | 0.632 |
| p_gm_platt | 0.653 | 0.615 [0.413, 0.749] | 0.714 |
| seq_platt | 0.485 | 0.571 [0.372, 0.699] | 0.698 |
| seq_len_lr | 0.460 | 0.669 [0.405, 0.789] | 0.705 |
| probe_lr | 0.707 | 0.727 [0.521, 0.899] | 0.634 |
| probe_mlp | 0.642 | 0.688 [0.433, 0.882] | 0.618 |
| probe_lr_xfer | 0.515 | 0.550 [0.389, 0.778] | 0.232 |
| p_gm_platt_xfer | 0.650 | 0.608 [0.419, 0.730] | 0.693 |
| seq_len_lr_xfer | 0.469 | 0.592 [0.392, 0.726] | 0.659 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.943, perturbed 0.955. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.913 | 0.944 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.913 | 0.944 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.913 | 0.944 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.913 | 0.944 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.898 | 0.918 | 0.10 (0.10) | 0.006 | 0.000 | 0.008 | 0.750 |
| p_min | 0.898 | 0.918 | 0.20 (0.20) | 0.006 | 0.000 | 0.008 | 0.750 |
| p_min | 0.898 | 0.918 | 0.30 (0.30) | 0.006 | 0.000 | 0.008 | 0.750 |
| p_min | 0.898 | 0.918 | half_base (0.47) | 0.006 | 0.000 | 0.008 | 0.750 |
| seq_logprob | 0.915 | 0.920 | 0.10 (0.10) | 0.006 | 0.000 | 0.007 | 0.526 |
| seq_logprob | 0.915 | 0.920 | 0.20 (0.20) | 0.006 | 0.000 | 0.007 | 0.526 |
| seq_logprob | 0.915 | 0.920 | 0.30 (0.30) | 0.006 | 0.000 | 0.007 | 0.526 |
| seq_logprob | 0.915 | 0.920 | half_base (0.47) | 0.006 | 0.000 | 0.007 | 0.526 |
| neg_entropy | 0.928 | 0.948 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.928 | 0.948 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.928 | 0.948 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.928 | 0.948 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.931 | 0.957 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.931 | 0.957 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.931 | 0.957 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.931 | 0.957 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.937 | 0.937 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.937 | 0.937 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.937 | 0.937 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.937 | 0.937 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.936 | 0.935 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.936 | 0.935 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.936 | 0.935 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.936 | 0.935 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.864 | 0.862 | 0.10 (0.10) | 0.011 | 0.000 | 0.008 | 0.136 |
| probe_lr | 0.864 | 0.862 | 0.20 (0.20) | 0.011 | 0.000 | 0.008 | 0.136 |
| probe_lr | 0.864 | 0.862 | 0.30 (0.30) | 0.011 | 0.000 | 0.008 | 0.136 |
| probe_lr | 0.864 | 0.862 | half_base (0.47) | 0.017 | 0.333 | 0.008 | 0.136 |
| probe_mlp | 0.884 | 0.882 | 0.10 (0.10) | 0.006 | 0.000 | 0.007 | 0.211 |
| probe_mlp | 0.884 | 0.882 | 0.20 (0.20) | 0.006 | 0.000 | 0.007 | 0.211 |
| probe_mlp | 0.884 | 0.882 | 0.30 (0.30) | 0.006 | 0.000 | 0.007 | 0.211 |
| probe_mlp | 0.884 | 0.882 | half_base (0.47) | 0.006 | 0.000 | 0.007 | 0.211 |
| probe_lr_xfer | 0.882 | 0.896 | 0.10 (0.10) | 0.011 | 0.000 | 0.006 | 0.188 |
| probe_lr_xfer | 0.882 | 0.896 | 0.20 (0.20) | 0.011 | 0.000 | 0.006 | 0.188 |
| probe_lr_xfer | 0.882 | 0.896 | 0.30 (0.30) | 0.011 | 0.000 | 0.006 | 0.188 |
| probe_lr_xfer | 0.882 | 0.896 | half_base (0.47) | 0.017 | 0.333 | 0.012 | 0.419 |
| p_gm_platt_xfer | 0.913 | 0.944 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.913 | 0.944 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.913 | 0.944 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.913 | 0.944 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.915 | 0.920 | 0.10 (0.10) | 0.006 | 0.000 | 0.007 | 0.526 |
| seq_len_lr_xfer | 0.915 | 0.920 | 0.20 (0.20) | 0.006 | 0.000 | 0.007 | 0.526 |
| seq_len_lr_xfer | 0.915 | 0.920 | 0.30 (0.30) | 0.006 | 0.000 | 0.007 | 0.526 |
| seq_len_lr_xfer | 0.915 | 0.920 | half_base (0.47) | 0.006 | 0.000 | 0.007 | 0.526 |

Figures: `figures/`.
