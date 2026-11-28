# cp2_e1_deepseek-coder-6.7b: auto-generated results summary (label `exec_ok`)

Model `deepseek-ai/deepseek-coder-6.7b-instruct` (rev `e5d64add`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 51.2% | 45.2% | 6.0 | 115 | 58 | 1.75e-05 |
| keyword_carrier | 399 | 77.7% | 76.2% | 1.5 | 20 | 14 | 0.392 |
| column_synonym | 563 | 53.5% | 38.5% | 14.9 | 110 | 26 | 1.71e-13 |
| column_carrier | 579 | 71.8% | 40.1% | 31.8 | 197 | 13 | 2.21e-43 |
| column_attribute | 119 | 57.1% | 36.1% | 21.0 | 28 | 3 | 4.65e-06 |
| column_value | 304 | 75.7% | 53.6% | 22.0 | 74 | 7 | 3.17e-15 |
| value_synonym | 506 | 60.3% | 39.9% | 20.4 | 123 | 20 | 2.78e-19 |
| multitype | 1351 | 60.3% | 40.4% | 19.8 | 322 | 54 | 1.42e-47 |
| others | 2819 | 67.8% | 59.9% | 7.8 | 340 | 119 | 1.05e-25 |
| **pooled** | 7593 | 63.8% | 50.4% | 13.4 | 1329 | 314 | 2.07e-148 |

Pooled drop 95% CI: [11.0, 15.9] pts (1020 distinct clean questions). Identical SQL for both twins in 36.3% of pairs. No closing fence (cap or loop guard): clean 0.1%, perturbed 0.3%. Execution errors: clean 3.9%, perturbed 4.1%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.564 [0.520, 0.608] | 0.581 [0.553, 0.610] |
| p_min | 0.652 [0.613, 0.693] | 0.629 [0.605, 0.653] |
| seq_logprob | 0.788 [0.752, 0.820] | 0.766 [0.744, 0.787] |
| neg_entropy | 0.571 [0.528, 0.614] | 0.583 [0.553, 0.612] |
| p_gm_platt | 0.490 [0.446, 0.534] | 0.529 [0.502, 0.558] |
| seq_platt | 0.781 [0.744, 0.813] | 0.762 [0.740, 0.783] |
| seq_len_lr | 0.783 [0.745, 0.816] | 0.759 [0.733, 0.781] |
| probe_lr | 0.832 [0.802, 0.863] | 0.822 [0.803, 0.843] |
| probe_mlp | 0.779 [0.745, 0.812] | 0.763 [0.739, 0.787] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.947 | 0.638 | 0.309 | 0.325 |
| p_gm | perturbed | 0.942 | 0.504 | 0.438 | 0.439 |
| p_gm_platt | clean | 0.646 | 0.638 | 0.047 | 0.234 |
| p_gm_platt | perturbed | 0.639 | 0.504 | 0.135 | 0.268 |
| seq_platt | clean | 0.638 | 0.638 | 0.071 | 0.187 |
| seq_platt | perturbed | 0.592 | 0.504 | 0.096 | 0.210 |
| seq_len_lr | clean | 0.638 | 0.638 | 0.062 | 0.181 |
| seq_len_lr | perturbed | 0.600 | 0.504 | 0.096 | 0.209 |
| probe_lr | clean | 0.646 | 0.638 | 0.122 | 0.177 |
| probe_lr | perturbed | 0.537 | 0.504 | 0.143 | 0.197 |
| probe_mlp | clean | 0.651 | 0.638 | 0.111 | 0.193 |
| probe_mlp | perturbed | 0.585 | 0.504 | 0.130 | 0.220 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 4842 clean-correct pairs, 1329 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0040 | -0.0098 | 0.570 [0.534, 0.602] | 0.631 | 0.0000 | 0.366 |
| p_min | -0.0179 | -0.0315 | 0.540 [0.501, 0.576] | 0.632 | 0.0000 | 0.418 |
| seq_logprob | -0.1523 | -1.0824 | 0.695 [0.660, 0.728] | 0.736 | 0.0000 | 0.244 |
| neg_entropy | -0.0089 | -0.0210 | 0.587 [0.552, 0.619] | 0.624 | 0.0000 | 0.318 |
| p_gm_platt | -0.0062 | -0.0143 | 0.566 [0.531, 0.597] | 0.603 | 0.0000 | 0.366 |
| seq_platt | -0.0206 | -0.1468 | 0.692 [0.658, 0.725] | 0.733 | 0.0000 | 0.244 |
| seq_len_lr | -0.0140 | -0.1390 | 0.701 [0.668, 0.735] | 0.702 | 0.0000 | 0.251 |
| probe_lr | -0.0582 | -0.4002 | 0.805 [0.779, 0.834] | 0.804 | 0.0000 | 0.102 |
| probe_mlp | -0.0385 | -0.2238 | 0.754 [0.723, 0.786] | 0.736 | 0.0000 | 0.137 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.57, R→W 11.46; flip AUROC from length increase alone 0.663 [0.622, 0.705].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 488 | 115 | 0.555 | 0.400 |
| keyword_carrier | 310 | 20 | 0.605 | 0.300 |
| column_synonym | 301 | 110 | 0.518 | 0.391 |
| column_carrier | 416 | 197 | 0.559 | 0.294 |
| column_attribute | 68 | 28 | 0.454 | 0.607 |
| column_value | 230 | 74 | 0.626 | 0.257 |
| value_synonym | 305 | 123 | 0.498 | 0.496 |
| multitype | 814 | 322 | 0.574 | 0.348 |
| others | 1910 | 340 | 0.573 | 0.365 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.481, 0.624] | [0.601, 0.772] | [0.605, 0.776] | [0.707, 0.839] |
| keyword_carrier | [0.383, 0.792] | [0.473, 0.928] | [0.444, 0.911] | [0.525, 0.893] |
| column_synonym | [0.439, 0.597] | [0.621, 0.787] | [0.661, 0.811] | [0.622, 0.783] |
| column_carrier | [0.487, 0.633] | [0.586, 0.727] | [0.576, 0.715] | [0.704, 0.832] |
| column_attribute | [0.315, 0.635] | [0.322, 0.717] | [0.371, 0.737] | [0.432, 0.803] |
| column_value | [0.516, 0.729] | [0.632, 0.823] | [0.654, 0.848] | [0.628, 0.838] |
| value_synonym | [0.403, 0.600] | [0.538, 0.724] | [0.544, 0.723] | [0.720, 0.862] |
| multitype | [0.514, 0.635] | [0.613, 0.734] | [0.607, 0.723] | [0.711, 0.815] |
| others | [0.522, 0.619] | [0.669, 0.762] | [0.682, 0.776] | [0.805, 0.875] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (2805 clean-correct pairs, 230 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.570 | 0.597 [0.560, 0.629] | 0.644 |
| p_min | 0.540 | 0.511 [0.473, 0.545] | 0.538 |
| seq_logprob | 0.695 | 0.639 [0.604, 0.670] | 0.646 |
| neg_entropy | 0.587 | 0.617 [0.582, 0.648] | 0.656 |
| p_gm_platt | 0.566 | 0.602 [0.567, 0.632] | 0.624 |
| seq_platt | 0.692 | 0.634 [0.599, 0.668] | 0.650 |
| seq_len_lr | 0.701 | 0.641 [0.605, 0.677] | 0.627 |
| probe_lr | 0.805 | 0.748 [0.712, 0.784] | 0.785 |
| probe_mlp | 0.754 | 0.684 [0.650, 0.722] | 0.677 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.354, perturbed 0.496. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.306 | 0.428 | 0.10 (0.10) | 0.018 | 0.056 | 0.008 | 0.211 |
| p_gm | 0.306 | 0.428 | 0.20 (0.20) | 0.069 | 0.200 | 0.042 | 0.354 |
| p_gm | 0.306 | 0.428 | 0.30 (0.30) | 0.393 | 0.299 | 0.326 | 0.401 |
| p_gm | 0.306 | 0.428 | half_base (0.18) | 0.021 | 0.143 | 0.009 | 0.265 |
| p_min | 0.237 | 0.393 | 0.10 (0.10) | 0.070 | 0.099 | 0.048 | 0.253 |
| p_min | 0.237 | 0.393 | 0.20 (0.20) | 0.338 | 0.200 | 0.302 | 0.375 |
| p_min | 0.237 | 0.393 | 0.30 (0.30) | 0.735 | 0.300 | 0.700 | 0.440 |
| p_min | 0.237 | 0.393 | half_base (0.18) | 0.291 | 0.175 | 0.250 | 0.339 |
| seq_logprob | 0.162 | 0.291 | 0.10 (0.10) | 0.361 | 0.098 | 0.286 | 0.214 |
| seq_logprob | 0.162 | 0.291 | 0.20 (0.20) | 0.606 | 0.199 | 0.535 | 0.316 |
| seq_logprob | 0.162 | 0.291 | 0.30 (0.30) | 0.863 | 0.300 | 0.799 | 0.414 |
| seq_logprob | 0.162 | 0.291 | half_base (0.18) | 0.544 | 0.177 | 0.469 | 0.289 |
| neg_entropy | 0.315 | 0.431 | 0.10 (0.10) | 0.003 | 0.000 | 0.001 | 0.000 |
| neg_entropy | 0.315 | 0.431 | 0.20 (0.20) | 0.011 | 0.182 | 0.006 | 0.405 |
| neg_entropy | 0.315 | 0.431 | 0.30 (0.30) | 0.485 | 0.299 | 0.389 | 0.418 |
| neg_entropy | 0.315 | 0.431 | half_base (0.18) | 0.006 | 0.167 | 0.003 | 0.150 |
| p_gm_platt | 0.375 | 0.481 | 0.10 (0.10) | 0.001 | 0.000 | 0.000 | n/a |
| p_gm_platt | 0.375 | 0.481 | 0.20 (0.20) | 0.001 | 0.000 | 0.000 | n/a |
| p_gm_platt | 0.375 | 0.481 | 0.30 (0.30) | 0.001 | 0.000 | 0.000 | n/a |
| p_gm_platt | 0.375 | 0.481 | half_base (0.18) | 0.001 | 0.000 | 0.000 | n/a |
| seq_platt | 0.167 | 0.296 | 0.10 (0.10) | 0.333 | 0.100 | 0.261 | 0.213 |
| seq_platt | 0.167 | 0.296 | 0.20 (0.20) | 0.606 | 0.199 | 0.540 | 0.321 |
| seq_platt | 0.167 | 0.296 | 0.30 (0.30) | 0.863 | 0.300 | 0.800 | 0.415 |
| seq_platt | 0.167 | 0.296 | half_base (0.18) | 0.530 | 0.176 | 0.458 | 0.288 |
| seq_len_lr | 0.169 | 0.303 | 0.10 (0.10) | 0.304 | 0.100 | 0.249 | 0.233 |
| seq_len_lr | 0.169 | 0.303 | 0.20 (0.20) | 0.625 | 0.199 | 0.563 | 0.322 |
| seq_len_lr | 0.169 | 0.303 | 0.30 (0.30) | 0.871 | 0.300 | 0.815 | 0.416 |
| seq_len_lr | 0.169 | 0.303 | half_base (0.18) | 0.577 | 0.177 | 0.526 | 0.308 |
| probe_lr | 0.151 | 0.251 | 0.10 (0.10) | 0.359 | 0.098 | 0.243 | 0.121 |
| probe_lr | 0.151 | 0.251 | 0.20 (0.20) | 0.659 | 0.199 | 0.538 | 0.273 |
| probe_lr | 0.151 | 0.251 | 0.30 (0.30) | 0.902 | 0.300 | 0.836 | 0.420 |
| probe_lr | 0.151 | 0.251 | half_base (0.18) | 0.617 | 0.176 | 0.500 | 0.257 |
| probe_mlp | 0.166 | 0.287 | 0.10 (0.10) | 0.307 | 0.099 | 0.233 | 0.176 |
| probe_mlp | 0.166 | 0.287 | 0.20 (0.20) | 0.619 | 0.200 | 0.521 | 0.306 |
| probe_mlp | 0.166 | 0.287 | 0.30 (0.30) | 0.873 | 0.300 | 0.845 | 0.440 |
| probe_mlp | 0.166 | 0.287 | half_base (0.18) | 0.576 | 0.177 | 0.485 | 0.291 |

Figures: `figures/`.
