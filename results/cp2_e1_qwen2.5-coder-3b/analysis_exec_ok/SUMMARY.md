# cp2_e1_qwen2.5-coder-3b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-3B-Instruct` (rev `488639f1`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 62.3% | 55.0% | 7.3 | 105 | 35 | 2.56e-09 |
| keyword_carrier | 399 | 83.0% | 78.9% | 4.0 | 24 | 8 | 0.007 |
| column_synonym | 563 | 56.7% | 42.1% | 14.6 | 107 | 25 | 2.8e-13 |
| column_carrier | 579 | 71.5% | 63.4% | 8.1 | 86 | 39 | 3.18e-05 |
| column_attribute | 119 | 55.5% | 47.1% | 8.4 | 22 | 12 | 0.121 |
| column_value | 304 | 71.7% | 50.0% | 21.7 | 75 | 9 | 4.31e-14 |
| value_synonym | 506 | 64.0% | 43.9% | 20.2 | 110 | 8 | 4.74e-24 |
| multitype | 1351 | 66.2% | 48.9% | 17.3 | 279 | 45 | 2.23e-42 |
| others | 2819 | 69.6% | 63.7% | 5.9 | 294 | 127 | 2.41e-16 |
| **pooled** | 7593 | 67.5% | 57.0% | 10.5 | 1102 | 308 | 6.95e-105 |

Pooled drop 95% CI: [8.2, 12.7] pts (1020 distinct clean questions). Identical SQL for both twins in 44.6% of pairs. No closing fence (cap or loop guard): clean 0.1%, perturbed 0.0%. Execution errors: clean 12.2%, perturbed 13.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.663 [0.620, 0.709] | 0.647 [0.620, 0.673] |
| p_min | 0.708 [0.668, 0.746] | 0.696 [0.672, 0.722] |
| seq_logprob | 0.805 [0.767, 0.837] | 0.772 [0.745, 0.797] |
| neg_entropy | 0.647 [0.605, 0.691] | 0.634 [0.608, 0.661] |
| p_gm_platt | 0.636 [0.593, 0.678] | 0.627 [0.600, 0.653] |
| seq_platt | 0.799 [0.759, 0.832] | 0.769 [0.741, 0.793] |
| seq_len_lr | 0.800 [0.763, 0.831] | 0.766 [0.738, 0.790] |
| probe_lr | 0.828 [0.798, 0.857] | 0.791 [0.769, 0.813] |
| probe_mlp | 0.835 [0.805, 0.864] | 0.785 [0.763, 0.807] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.932 | 0.675 | 0.257 | 0.279 |
| p_gm | perturbed | 0.922 | 0.570 | 0.352 | 0.362 |
| p_gm_platt | clean | 0.679 | 0.675 | 0.030 | 0.210 |
| p_gm_platt | perturbed | 0.645 | 0.570 | 0.091 | 0.240 |
| seq_platt | clean | 0.669 | 0.675 | 0.050 | 0.166 |
| seq_platt | perturbed | 0.623 | 0.570 | 0.057 | 0.195 |
| seq_len_lr | clean | 0.667 | 0.675 | 0.044 | 0.165 |
| seq_len_lr | perturbed | 0.631 | 0.570 | 0.061 | 0.196 |
| probe_lr | clean | 0.690 | 0.675 | 0.117 | 0.173 |
| probe_lr | perturbed | 0.619 | 0.570 | 0.150 | 0.209 |
| probe_mlp | clean | 0.692 | 0.675 | 0.075 | 0.155 |
| probe_mlp | perturbed | 0.640 | 0.570 | 0.101 | 0.199 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5123 clean-correct pairs, 1102 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0079 | -0.0242 | 0.632 [0.592, 0.676] | 0.646 | 0.0000 | 0.281 |
| p_min | -0.0224 | -0.0637 | 0.571 [0.527, 0.610] | 0.670 | 0.0000 | 0.368 |
| seq_logprob | -0.1890 | -1.2693 | 0.703 [0.661, 0.744] | 0.712 | 0.0000 | 0.244 |
| neg_entropy | -0.0204 | -0.0576 | 0.665 [0.628, 0.705] | 0.634 | 0.0000 | 0.201 |
| p_gm_platt | -0.0300 | -0.0829 | 0.627 [0.586, 0.671] | 0.640 | 0.0000 | 0.281 |
| seq_platt | -0.0233 | -0.1634 | 0.699 [0.660, 0.740] | 0.710 | 0.0000 | 0.244 |
| seq_len_lr | -0.0165 | -0.1427 | 0.688 [0.647, 0.727] | 0.697 | 0.0000 | 0.265 |
| probe_lr | -0.0507 | -0.2782 | 0.715 [0.678, 0.750] | 0.749 | 0.0000 | 0.192 |
| probe_mlp | -0.0392 | -0.1816 | 0.691 [0.658, 0.723] | 0.719 | 0.0000 | 0.203 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.03, R→W 5.61; flip AUROC from length increase alone 0.601 [0.557, 0.645].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 594 | 105 | 0.637 | 0.305 |
| keyword_carrier | 331 | 24 | 0.825 | 0.083 |
| column_synonym | 319 | 107 | 0.637 | 0.262 |
| column_carrier | 414 | 86 | 0.649 | 0.140 |
| column_attribute | 66 | 22 | 0.598 | 0.182 |
| column_value | 218 | 75 | 0.604 | 0.307 |
| value_synonym | 324 | 110 | 0.519 | 0.409 |
| multitype | 894 | 279 | 0.613 | 0.276 |
| others | 1963 | 294 | 0.637 | 0.296 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.561, 0.714] | [0.611, 0.778] | [0.601, 0.767] | [0.628, 0.779] |
| keyword_carrier | [0.645, 0.946] | [0.767, 0.966] | [0.687, 0.942] | [0.345, 0.868] |
| column_synonym | [0.558, 0.722] | [0.668, 0.837] | [0.641, 0.820] | [0.577, 0.770] |
| column_carrier | [0.567, 0.735] | [0.609, 0.781] | [0.575, 0.757] | [0.553, 0.782] |
| column_attribute | [0.408, 0.781] | [0.310, 0.767] | [0.383, 0.805] | [0.430, 0.848] |
| column_value | [0.491, 0.711] | [0.567, 0.803] | [0.541, 0.760] | [0.520, 0.756] |
| value_synonym | [0.401, 0.640] | [0.463, 0.705] | [0.457, 0.679] | [0.600, 0.785] |
| multitype | [0.546, 0.678] | [0.612, 0.746] | [0.605, 0.726] | [0.642, 0.752] |
| others | [0.585, 0.690] | [0.676, 0.777] | [0.668, 0.774] | [0.678, 0.778] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (3621 clean-correct pairs, 375 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.632 | 0.620 [0.579, 0.664] | 0.597 |
| p_min | 0.571 | 0.504 [0.463, 0.544] | 0.479 |
| seq_logprob | 0.703 | 0.666 [0.622, 0.710] | 0.633 |
| neg_entropy | 0.665 | 0.664 [0.627, 0.703] | 0.658 |
| p_gm_platt | 0.627 | 0.611 [0.571, 0.655] | 0.589 |
| seq_platt | 0.699 | 0.665 [0.625, 0.705] | 0.635 |
| seq_len_lr | 0.688 | 0.667 [0.626, 0.707] | 0.634 |
| probe_lr | 0.715 | 0.685 [0.647, 0.726] | 0.667 |
| probe_mlp | 0.691 | 0.649 [0.612, 0.687] | 0.666 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.325, perturbed 0.430. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.203 | 0.301 | 0.10 (0.10) | 0.157 | 0.100 | 0.109 | 0.170 |
| p_gm | 0.203 | 0.301 | 0.20 (0.20) | 0.444 | 0.199 | 0.341 | 0.260 |
| p_gm | 0.203 | 0.301 | 0.30 (0.30) | 0.864 | 0.300 | 0.809 | 0.400 |
| p_gm | 0.203 | 0.301 | half_base (0.16) | 0.263 | 0.160 | 0.189 | 0.216 |
| p_min | 0.171 | 0.280 | 0.10 (0.10) | 0.325 | 0.100 | 0.257 | 0.189 |
| p_min | 0.171 | 0.280 | 0.20 (0.20) | 0.576 | 0.199 | 0.487 | 0.284 |
| p_min | 0.171 | 0.280 | 0.30 (0.30) | 0.896 | 0.300 | 0.863 | 0.392 |
| p_min | 0.171 | 0.280 | half_base (0.16) | 0.474 | 0.161 | 0.402 | 0.257 |
| seq_logprob | 0.135 | 0.243 | 0.10 (0.10) | 0.462 | 0.100 | 0.393 | 0.204 |
| seq_logprob | 0.135 | 0.243 | 0.20 (0.20) | 0.707 | 0.200 | 0.631 | 0.277 |
| seq_logprob | 0.135 | 0.243 | 0.30 (0.30) | 0.961 | 0.300 | 0.932 | 0.395 |
| seq_logprob | 0.135 | 0.243 | half_base (0.16) | 0.620 | 0.161 | 0.537 | 0.243 |
| neg_entropy | 0.219 | 0.307 | 0.10 (0.10) | 0.130 | 0.098 | 0.069 | 0.090 |
| neg_entropy | 0.219 | 0.307 | 0.20 (0.20) | 0.355 | 0.199 | 0.255 | 0.248 |
| neg_entropy | 0.219 | 0.307 | 0.30 (0.30) | 0.834 | 0.300 | 0.766 | 0.391 |
| neg_entropy | 0.219 | 0.307 | half_base (0.16) | 0.264 | 0.160 | 0.174 | 0.194 |
| p_gm_platt | 0.215 | 0.313 | 0.10 (0.10) | 0.138 | 0.099 | 0.085 | 0.156 |
| p_gm_platt | 0.215 | 0.313 | 0.20 (0.20) | 0.399 | 0.199 | 0.306 | 0.260 |
| p_gm_platt | 0.215 | 0.313 | 0.30 (0.30) | 0.804 | 0.300 | 0.742 | 0.395 |
| p_gm_platt | 0.215 | 0.313 | half_base (0.16) | 0.206 | 0.162 | 0.144 | 0.217 |
| seq_platt | 0.140 | 0.251 | 0.10 (0.10) | 0.434 | 0.099 | 0.370 | 0.197 |
| seq_platt | 0.140 | 0.251 | 0.20 (0.20) | 0.699 | 0.199 | 0.620 | 0.276 |
| seq_platt | 0.140 | 0.251 | 0.30 (0.30) | 0.961 | 0.300 | 0.934 | 0.395 |
| seq_platt | 0.140 | 0.251 | half_base (0.16) | 0.623 | 0.162 | 0.539 | 0.247 |
| seq_len_lr | 0.139 | 0.253 | 0.10 (0.10) | 0.448 | 0.098 | 0.395 | 0.211 |
| seq_len_lr | 0.139 | 0.253 | 0.20 (0.20) | 0.708 | 0.199 | 0.641 | 0.279 |
| seq_len_lr | 0.139 | 0.253 | 0.30 (0.30) | 0.961 | 0.300 | 0.931 | 0.394 |
| seq_len_lr | 0.139 | 0.253 | half_base (0.16) | 0.617 | 0.162 | 0.536 | 0.247 |
| probe_lr | 0.129 | 0.226 | 0.10 (0.10) | 0.467 | 0.099 | 0.376 | 0.167 |
| probe_lr | 0.129 | 0.226 | 0.20 (0.20) | 0.741 | 0.200 | 0.676 | 0.287 |
| probe_lr | 0.129 | 0.226 | 0.30 (0.30) | 0.959 | 0.300 | 0.935 | 0.399 |
| probe_lr | 0.129 | 0.226 | half_base (0.16) | 0.636 | 0.162 | 0.554 | 0.233 |
| probe_mlp | 0.126 | 0.224 | 0.10 (0.10) | 0.550 | 0.100 | 0.476 | 0.201 |
| probe_mlp | 0.126 | 0.224 | 0.20 (0.20) | 0.719 | 0.199 | 0.648 | 0.279 |
| probe_mlp | 0.126 | 0.224 | 0.30 (0.30) | 0.949 | 0.300 | 0.918 | 0.397 |
| probe_mlp | 0.126 | 0.224 | half_base (0.16) | 0.667 | 0.162 | 0.593 | 0.247 |

Figures: `figures/`.
