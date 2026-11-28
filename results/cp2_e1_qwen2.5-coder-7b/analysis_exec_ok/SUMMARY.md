# cp2_e1_qwen2.5-coder-7b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-7B-Instruct` (rev `c03e6d35`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 72.4% | 63.4% | 9.0 | 116 | 30 | 3.92e-13 |
| keyword_carrier | 399 | 83.7% | 80.7% | 3.0 | 21 | 9 | 0.0428 |
| column_synonym | 563 | 68.0% | 54.2% | 13.9 | 102 | 24 | 1.21e-12 |
| column_carrier | 579 | 87.2% | 74.3% | 13.0 | 85 | 10 | 5.76e-16 |
| column_attribute | 119 | 70.6% | 69.7% | 0.8 | 19 | 18 | 1 |
| column_value | 304 | 79.6% | 59.5% | 20.1 | 68 | 7 | 1.17e-13 |
| value_synonym | 506 | 71.5% | 50.0% | 21.5 | 118 | 9 | 2.25e-25 |
| multitype | 1351 | 76.1% | 59.1% | 17.0 | 279 | 49 | 3.16e-40 |
| others | 2819 | 79.9% | 73.0% | 7.0 | 272 | 76 | 5.27e-27 |
| **pooled** | 7593 | 77.5% | 66.3% | 11.2 | 1080 | 232 | 5.66e-131 |

Pooled drop 95% CI: [8.7, 13.2] pts (1020 distinct clean questions). Identical SQL for both twins in 49.4% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.0%. Execution errors: clean 3.9%, perturbed 3.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.708 [0.659, 0.751] | 0.634 [0.606, 0.663] |
| p_min | 0.699 [0.657, 0.736] | 0.659 [0.630, 0.687] |
| seq_logprob | 0.809 [0.768, 0.846] | 0.733 [0.703, 0.762] |
| neg_entropy | 0.715 [0.667, 0.759] | 0.648 [0.620, 0.676] |
| p_gm_platt | 0.682 [0.635, 0.726] | 0.621 [0.593, 0.651] |
| seq_platt | 0.794 [0.749, 0.834] | 0.724 [0.693, 0.754] |
| seq_len_lr | 0.797 [0.754, 0.837] | 0.727 [0.693, 0.758] |
| probe_lr | 0.839 [0.808, 0.871] | 0.763 [0.738, 0.788] |
| probe_mlp | 0.799 [0.760, 0.833] | 0.725 [0.695, 0.752] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.961 | 0.775 | 0.186 | 0.203 |
| p_gm | perturbed | 0.955 | 0.663 | 0.292 | 0.304 |
| p_gm_platt | clean | 0.796 | 0.775 | 0.049 | 0.164 |
| p_gm_platt | perturbed | 0.778 | 0.663 | 0.115 | 0.228 |
| seq_platt | clean | 0.780 | 0.775 | 0.022 | 0.132 |
| seq_platt | perturbed | 0.751 | 0.663 | 0.095 | 0.197 |
| seq_len_lr | clean | 0.781 | 0.775 | 0.034 | 0.132 |
| seq_len_lr | perturbed | 0.759 | 0.663 | 0.097 | 0.197 |
| probe_lr | clean | 0.801 | 0.775 | 0.095 | 0.137 |
| probe_lr | perturbed | 0.728 | 0.663 | 0.165 | 0.212 |
| probe_mlp | clean | 0.752 | 0.775 | 0.055 | 0.145 |
| probe_mlp | perturbed | 0.703 | 0.663 | 0.100 | 0.207 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5881 clean-correct pairs, 1080 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0046 | -0.0183 | 0.651 [0.617, 0.685] | 0.629 | 0.0000 | 0.251 |
| p_min | -0.0261 | -0.0855 | 0.604 [0.566, 0.641] | 0.639 | 0.0000 | 0.302 |
| seq_logprob | -0.1214 | -0.7639 | 0.695 [0.660, 0.729] | 0.682 | 0.0000 | 0.226 |
| neg_entropy | -0.0106 | -0.0399 | 0.681 [0.649, 0.714] | 0.646 | 0.0000 | 0.211 |
| p_gm_platt | -0.0161 | -0.0586 | 0.649 [0.614, 0.683] | 0.626 | 0.0000 | 0.251 |
| seq_platt | -0.0168 | -0.1298 | 0.691 [0.656, 0.724] | 0.677 | 0.0000 | 0.226 |
| seq_len_lr | -0.0122 | -0.1101 | 0.685 [0.647, 0.720] | 0.667 | 0.0000 | 0.231 |
| probe_lr | -0.0439 | -0.2510 | 0.723 [0.688, 0.756] | 0.725 | 0.0000 | 0.160 |
| probe_mlp | -0.0399 | -0.1334 | 0.673 [0.633, 0.711] | 0.682 | 0.0000 | 0.191 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.46, R→W 4.69; flip AUROC from length increase alone 0.607 [0.564, 0.648].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 690 | 116 | 0.654 | 0.233 |
| keyword_carrier | 334 | 21 | 0.714 | 0.238 |
| column_synonym | 383 | 102 | 0.568 | 0.265 |
| column_carrier | 505 | 85 | 0.631 | 0.247 |
| column_attribute | 84 | 19 | 0.599 | 0.211 |
| column_value | 242 | 68 | 0.640 | 0.309 |
| value_synonym | 362 | 118 | 0.632 | 0.263 |
| multitype | 1028 | 279 | 0.659 | 0.201 |
| others | 2253 | 272 | 0.657 | 0.290 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.583, 0.724] | [0.610, 0.754] | [0.611, 0.766] | [0.724, 0.842] |
| keyword_carrier | [0.549, 0.840] | [0.720, 0.906] | [0.554, 0.931] | [0.448, 0.893] |
| column_synonym | [0.493, 0.646] | [0.590, 0.741] | [0.589, 0.744] | [0.566, 0.720] |
| column_carrier | [0.546, 0.724] | [0.612, 0.787] | [0.593, 0.766] | [0.697, 0.812] |
| column_attribute | [0.420, 0.790] | [0.519, 0.837] | [0.601, 0.885] | [0.526, 0.798] |
| column_value | [0.531, 0.777] | [0.600, 0.799] | [0.578, 0.776] | [0.579, 0.780] |
| value_synonym | [0.541, 0.725] | [0.547, 0.717] | [0.530, 0.700] | [0.511, 0.747] |
| multitype | [0.606, 0.713] | [0.645, 0.751] | [0.620, 0.732] | [0.625, 0.728] |
| others | [0.604, 0.709] | [0.636, 0.759] | [0.638, 0.754] | [0.680, 0.788] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4414 clean-correct pairs, 413 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.651 | 0.636 [0.601, 0.672] | 0.654 |
| p_min | 0.604 | 0.564 [0.524, 0.603] | 0.576 |
| seq_logprob | 0.695 | 0.679 [0.646, 0.714] | 0.654 |
| neg_entropy | 0.681 | 0.667 [0.633, 0.699] | 0.695 |
| p_gm_platt | 0.649 | 0.627 [0.591, 0.663] | 0.658 |
| seq_platt | 0.691 | 0.671 [0.638, 0.705] | 0.642 |
| seq_len_lr | 0.685 | 0.657 [0.622, 0.692] | 0.634 |
| probe_lr | 0.723 | 0.675 [0.638, 0.711] | 0.726 |
| probe_mlp | 0.673 | 0.625 [0.587, 0.663] | 0.654 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.208, perturbed 0.337. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.120 | 0.236 | 0.10 (0.10) | 0.402 | 0.100 | 0.341 | 0.203 |
| p_gm | 0.120 | 0.236 | 0.20 (0.20) | 0.948 | 0.200 | 0.934 | 0.324 |
| p_gm | 0.120 | 0.236 | 0.30 (0.30) | 1.000 | 0.208 | 1.000 | 0.337 |
| p_gm | 0.120 | 0.236 | half_base (0.10) | 0.411 | 0.103 | 0.346 | 0.204 |
| p_min | 0.107 | 0.226 | 0.10 (0.10) | 0.474 | 0.099 | 0.400 | 0.201 |
| p_min | 0.107 | 0.226 | 0.20 (0.20) | 0.931 | 0.200 | 0.908 | 0.320 |
| p_min | 0.107 | 0.226 | 0.30 (0.30) | 1.000 | 0.208 | 0.998 | 0.337 |
| p_min | 0.107 | 0.226 | half_base (0.10) | 0.485 | 0.103 | 0.413 | 0.205 |
| seq_logprob | 0.084 | 0.198 | 0.10 (0.10) | 0.650 | 0.100 | 0.571 | 0.200 |
| seq_logprob | 0.084 | 0.198 | 0.20 (0.20) | 0.990 | 0.200 | 0.985 | 0.328 |
| seq_logprob | 0.084 | 0.198 | 0.30 (0.30) | 1.000 | 0.208 | 1.000 | 0.337 |
| seq_logprob | 0.084 | 0.198 | half_base (0.10) | 0.655 | 0.103 | 0.576 | 0.200 |
| neg_entropy | 0.122 | 0.230 | 0.10 (0.10) | 0.301 | 0.098 | 0.237 | 0.181 |
| neg_entropy | 0.122 | 0.230 | 0.20 (0.20) | 0.966 | 0.200 | 0.947 | 0.323 |
| neg_entropy | 0.122 | 0.230 | 0.30 (0.30) | 1.000 | 0.208 | 0.994 | 0.335 |
| neg_entropy | 0.122 | 0.230 | half_base (0.10) | 0.323 | 0.103 | 0.253 | 0.182 |
| p_gm_platt | 0.130 | 0.245 | 0.10 (0.10) | 0.236 | 0.100 | 0.194 | 0.188 |
| p_gm_platt | 0.130 | 0.245 | 0.20 (0.20) | 0.944 | 0.199 | 0.938 | 0.329 |
| p_gm_platt | 0.130 | 0.245 | 0.30 (0.30) | 1.000 | 0.208 | 1.000 | 0.337 |
| p_gm_platt | 0.130 | 0.245 | half_base (0.10) | 0.270 | 0.102 | 0.223 | 0.199 |
| seq_platt | 0.094 | 0.208 | 0.10 (0.10) | 0.638 | 0.100 | 0.557 | 0.203 |
| seq_platt | 0.094 | 0.208 | 0.20 (0.20) | 0.990 | 0.200 | 0.986 | 0.328 |
| seq_platt | 0.094 | 0.208 | 0.30 (0.30) | 1.000 | 0.208 | 1.000 | 0.337 |
| seq_platt | 0.094 | 0.208 | half_base (0.10) | 0.648 | 0.103 | 0.564 | 0.206 |
| seq_len_lr | 0.087 | 0.210 | 0.10 (0.10) | 0.612 | 0.099 | 0.542 | 0.196 |
| seq_len_lr | 0.087 | 0.210 | 0.20 (0.20) | 0.990 | 0.200 | 0.984 | 0.328 |
| seq_len_lr | 0.087 | 0.210 | 0.30 (0.30) | 1.000 | 0.208 | 1.000 | 0.337 |
| seq_len_lr | 0.087 | 0.210 | half_base (0.10) | 0.624 | 0.104 | 0.554 | 0.198 |
| probe_lr | 0.078 | 0.171 | 0.10 (0.10) | 0.712 | 0.099 | 0.612 | 0.198 |
| probe_lr | 0.078 | 0.171 | 0.20 (0.20) | 0.986 | 0.200 | 0.974 | 0.325 |
| probe_lr | 0.078 | 0.171 | 0.30 (0.30) | 1.000 | 0.208 | 0.997 | 0.336 |
| probe_lr | 0.078 | 0.171 | half_base (0.10) | 0.726 | 0.104 | 0.628 | 0.202 |
| probe_mlp | 0.078 | 0.182 | 0.10 (0.10) | 0.693 | 0.099 | 0.613 | 0.223 |
| probe_mlp | 0.078 | 0.182 | 0.20 (0.20) | 0.982 | 0.200 | 0.965 | 0.326 |
| probe_mlp | 0.078 | 0.182 | 0.30 (0.30) | 1.000 | 0.208 | 0.998 | 0.336 |
| probe_mlp | 0.078 | 0.182 | half_base (0.10) | 0.701 | 0.103 | 0.618 | 0.223 |

Figures: `figures/`.
