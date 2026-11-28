# cp2_e1_qwen2.5-coder-3b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-3B-Instruct` (rev `488639f1`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 56.2% | 48.2% | 8.1 | 105 | 28 | 1.12e-11 |
| keyword_carrier | 399 | 77.7% | 69.4% | 8.3 | 36 | 3 | 3.61e-08 |
| column_synonym | 563 | 49.2% | 36.4% | 12.8 | 99 | 27 | 7.47e-11 |
| column_carrier | 579 | 59.4% | 50.6% | 8.8 | 84 | 33 | 2.67e-06 |
| column_attribute | 119 | 47.1% | 37.0% | 10.1 | 19 | 7 | 0.029 |
| column_value | 304 | 63.8% | 36.8% | 27.0 | 90 | 8 | 1.09e-18 |
| value_synonym | 506 | 59.5% | 38.1% | 21.3 | 115 | 7 | 2.68e-26 |
| multitype | 1351 | 59.1% | 41.2% | 17.9 | 279 | 37 | 4.3e-47 |
| others | 2819 | 60.4% | 53.2% | 7.2 | 324 | 122 | 3.33e-22 |
| **pooled** | 7593 | 59.5% | 47.9% | 11.6 | 1151 | 272 | 9.81e-129 |

Pooled drop 95% CI: [9.4, 13.8] pts (1020 distinct clean questions). Identical SQL for both twins in 44.6% of pairs. No closing fence (cap or loop guard): clean 0.1%, perturbed 0.0%. Execution errors: clean 12.2%, perturbed 13.3%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.674 [0.633, 0.715] | 0.655 [0.627, 0.682] |
| p_min | 0.731 [0.692, 0.769] | 0.718 [0.693, 0.743] |
| seq_logprob | 0.842 [0.809, 0.871] | 0.804 [0.780, 0.825] |
| neg_entropy | 0.654 [0.614, 0.695] | 0.639 [0.611, 0.667] |
| p_gm_platt | 0.652 [0.613, 0.693] | 0.641 [0.613, 0.668] |
| seq_platt | 0.837 [0.802, 0.866] | 0.801 [0.777, 0.822] |
| seq_len_lr | 0.839 [0.805, 0.867] | 0.798 [0.774, 0.820] |
| probe_lr | 0.835 [0.805, 0.863] | 0.794 [0.772, 0.816] |
| probe_mlp | 0.858 [0.831, 0.885] | 0.807 [0.785, 0.828] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.932 | 0.595 | 0.336 | 0.346 |
| p_gm | perturbed | 0.922 | 0.479 | 0.443 | 0.438 |
| p_gm_platt | clean | 0.679 | 0.595 | 0.094 | 0.232 |
| p_gm_platt | perturbed | 0.645 | 0.479 | 0.167 | 0.261 |
| seq_platt | clean | 0.669 | 0.595 | 0.082 | 0.170 |
| seq_platt | perturbed | 0.623 | 0.479 | 0.144 | 0.206 |
| seq_len_lr | clean | 0.667 | 0.595 | 0.074 | 0.167 |
| seq_len_lr | perturbed | 0.631 | 0.479 | 0.152 | 0.207 |
| probe_lr | clean | 0.690 | 0.595 | 0.136 | 0.184 |
| probe_lr | perturbed | 0.619 | 0.479 | 0.184 | 0.229 |
| probe_mlp | clean | 0.692 | 0.595 | 0.097 | 0.159 |
| probe_mlp | perturbed | 0.640 | 0.479 | 0.161 | 0.209 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 4519 clean-correct pairs, 1151 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0075 | -0.0267 | 0.649 [0.605, 0.692] | 0.658 | 0.0000 | 0.264 |
| p_min | -0.0238 | -0.0660 | 0.569 [0.526, 0.609] | 0.682 | 0.0000 | 0.373 |
| seq_logprob | -0.1725 | -1.2569 | 0.728 [0.683, 0.769] | 0.737 | 0.0000 | 0.215 |
| neg_entropy | -0.0186 | -0.0650 | 0.680 [0.644, 0.715] | 0.645 | 0.0000 | 0.192 |
| p_gm_platt | -0.0297 | -0.0883 | 0.643 [0.599, 0.687] | 0.658 | 0.0000 | 0.264 |
| seq_platt | -0.0209 | -0.1679 | 0.731 [0.687, 0.771] | 0.735 | 0.0000 | 0.215 |
| seq_len_lr | -0.0158 | -0.1423 | 0.711 [0.668, 0.749] | 0.720 | 0.0000 | 0.241 |
| probe_lr | -0.0477 | -0.2933 | 0.730 [0.698, 0.763] | 0.744 | 0.0000 | 0.183 |
| probe_mlp | -0.0336 | -0.1985 | 0.704 [0.669, 0.738] | 0.727 | 0.0000 | 0.195 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.14, R→W 5.47; flip AUROC from length increase alone 0.605 [0.560, 0.652].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 536 | 105 | 0.623 | 0.314 |
| keyword_carrier | 310 | 36 | 0.814 | 0.111 |
| column_synonym | 277 | 99 | 0.675 | 0.222 |
| column_carrier | 344 | 84 | 0.665 | 0.119 |
| column_attribute | 56 | 19 | 0.637 | 0.158 |
| column_value | 194 | 90 | 0.664 | 0.278 |
| value_synonym | 301 | 115 | 0.550 | 0.400 |
| multitype | 799 | 279 | 0.635 | 0.269 |
| others | 1702 | 324 | 0.643 | 0.265 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.545, 0.704] | [0.597, 0.762] | [0.596, 0.762] | [0.641, 0.791] |
| keyword_carrier | [0.693, 0.914] | [0.796, 0.960] | [0.760, 0.949] | [0.478, 0.870] |
| column_synonym | [0.590, 0.754] | [0.705, 0.857] | [0.654, 0.833] | [0.599, 0.803] |
| column_carrier | [0.574, 0.757] | [0.656, 0.821] | [0.614, 0.789] | [0.590, 0.771] |
| column_attribute | [0.428, 0.846] | [0.436, 0.921] | [0.627, 0.956] | [0.595, 0.942] |
| column_value | [0.555, 0.753] | [0.525, 0.788] | [0.457, 0.732] | [0.596, 0.803] |
| value_synonym | [0.442, 0.677] | [0.469, 0.724] | [0.450, 0.679] | [0.613, 0.784] |
| multitype | [0.563, 0.710] | [0.630, 0.766] | [0.616, 0.744] | [0.669, 0.773] |
| others | [0.592, 0.695] | [0.722, 0.817] | [0.723, 0.822] | [0.677, 0.779] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (3294 clean-correct pairs, 416 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.649 | 0.634 [0.589, 0.677] | 0.605 |
| p_min | 0.569 | 0.505 [0.466, 0.547] | 0.482 |
| seq_logprob | 0.728 | 0.678 [0.630, 0.723] | 0.641 |
| neg_entropy | 0.680 | 0.679 [0.642, 0.714] | 0.669 |
| p_gm_platt | 0.643 | 0.625 [0.580, 0.669] | 0.596 |
| seq_platt | 0.731 | 0.681 [0.634, 0.722] | 0.649 |
| seq_len_lr | 0.711 | 0.675 [0.629, 0.717] | 0.648 |
| probe_lr | 0.730 | 0.704 [0.668, 0.743] | 0.661 |
| probe_mlp | 0.704 | 0.664 [0.623, 0.702] | 0.659 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.411, perturbed 0.521. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.260 | 0.373 | 0.10 (0.10) | 0.154 | 0.096 | 0.107 | 0.199 |
| p_gm | 0.260 | 0.373 | 0.20 (0.20) | 0.265 | 0.200 | 0.193 | 0.259 |
| p_gm | 0.260 | 0.373 | 0.30 (0.30) | 0.549 | 0.300 | 0.448 | 0.385 |
| p_gm | 0.260 | 0.373 | half_base (0.21) | 0.273 | 0.205 | 0.203 | 0.266 |
| p_min | 0.218 | 0.342 | 0.10 (0.10) | 0.288 | 0.099 | 0.231 | 0.211 |
| p_min | 0.218 | 0.342 | 0.20 (0.20) | 0.446 | 0.200 | 0.382 | 0.311 |
| p_min | 0.218 | 0.342 | 0.30 (0.30) | 0.691 | 0.299 | 0.602 | 0.403 |
| p_min | 0.218 | 0.342 | half_base (0.21) | 0.450 | 0.205 | 0.384 | 0.312 |
| seq_logprob | 0.173 | 0.296 | 0.10 (0.10) | 0.382 | 0.100 | 0.313 | 0.211 |
| seq_logprob | 0.173 | 0.296 | 0.20 (0.20) | 0.593 | 0.200 | 0.505 | 0.292 |
| seq_logprob | 0.173 | 0.296 | 0.30 (0.30) | 0.801 | 0.300 | 0.722 | 0.396 |
| seq_logprob | 0.173 | 0.296 | half_base (0.21) | 0.602 | 0.205 | 0.511 | 0.297 |
| neg_entropy | 0.279 | 0.383 | 0.10 (0.10) | 0.128 | 0.099 | 0.067 | 0.128 |
| neg_entropy | 0.279 | 0.383 | 0.20 (0.20) | 0.258 | 0.198 | 0.169 | 0.246 |
| neg_entropy | 0.279 | 0.383 | 0.30 (0.30) | 0.449 | 0.299 | 0.354 | 0.379 |
| neg_entropy | 0.279 | 0.383 | half_base (0.21) | 0.264 | 0.204 | 0.174 | 0.247 |
| p_gm_platt | 0.270 | 0.383 | 0.10 (0.10) | 0.133 | 0.096 | 0.082 | 0.167 |
| p_gm_platt | 0.270 | 0.383 | 0.20 (0.20) | 0.206 | 0.200 | 0.144 | 0.259 |
| p_gm_platt | 0.270 | 0.383 | 0.30 (0.30) | 0.511 | 0.299 | 0.405 | 0.380 |
| p_gm_platt | 0.270 | 0.383 | half_base (0.21) | 0.211 | 0.205 | 0.146 | 0.259 |
| seq_platt | 0.178 | 0.304 | 0.10 (0.10) | 0.375 | 0.099 | 0.297 | 0.211 |
| seq_platt | 0.178 | 0.304 | 0.20 (0.20) | 0.581 | 0.199 | 0.496 | 0.290 |
| seq_platt | 0.178 | 0.304 | 0.30 (0.30) | 0.798 | 0.300 | 0.727 | 0.398 |
| seq_platt | 0.178 | 0.304 | half_base (0.21) | 0.590 | 0.204 | 0.504 | 0.294 |
| seq_len_lr | 0.176 | 0.306 | 0.10 (0.10) | 0.378 | 0.098 | 0.325 | 0.226 |
| seq_len_lr | 0.176 | 0.306 | 0.20 (0.20) | 0.585 | 0.199 | 0.506 | 0.295 |
| seq_len_lr | 0.176 | 0.306 | 0.30 (0.30) | 0.786 | 0.299 | 0.735 | 0.397 |
| seq_len_lr | 0.176 | 0.306 | half_base (0.21) | 0.604 | 0.205 | 0.524 | 0.306 |
| probe_lr | 0.189 | 0.304 | 0.10 (0.10) | 0.346 | 0.099 | 0.266 | 0.190 |
| probe_lr | 0.189 | 0.304 | 0.20 (0.20) | 0.545 | 0.200 | 0.454 | 0.277 |
| probe_lr | 0.189 | 0.304 | 0.30 (0.30) | 0.775 | 0.300 | 0.708 | 0.390 |
| probe_lr | 0.189 | 0.304 | half_base (0.21) | 0.560 | 0.205 | 0.473 | 0.284 |
| probe_mlp | 0.175 | 0.293 | 0.10 (0.10) | 0.398 | 0.099 | 0.321 | 0.213 |
| probe_mlp | 0.175 | 0.293 | 0.20 (0.20) | 0.624 | 0.200 | 0.555 | 0.303 |
| probe_mlp | 0.175 | 0.293 | 0.30 (0.30) | 0.784 | 0.300 | 0.721 | 0.393 |
| probe_mlp | 0.175 | 0.293 | half_base (0.21) | 0.630 | 0.205 | 0.559 | 0.305 |

Figures: `figures/`.
