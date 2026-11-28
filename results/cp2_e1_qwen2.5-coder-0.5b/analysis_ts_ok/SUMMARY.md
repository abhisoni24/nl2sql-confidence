# cp2_e1_qwen2.5-coder-0.5b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-0.5B-Instruct` (rev `ea3f2471`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 40.4% | 31.8% | 8.6 | 124 | 42 | 1.36e-10 |
| keyword_carrier | 399 | 54.6% | 52.9% | 1.8 | 23 | 16 | 0.337 |
| column_synonym | 563 | 28.1% | 18.5% | 9.6 | 75 | 21 | 2.71e-08 |
| column_carrier | 579 | 42.7% | 31.4% | 11.2 | 102 | 37 | 3.22e-08 |
| column_attribute | 119 | 42.0% | 30.3% | 11.8 | 18 | 4 | 0.00434 |
| column_value | 304 | 30.3% | 16.1% | 14.1 | 48 | 5 | 7.08e-10 |
| value_synonym | 506 | 28.9% | 13.6% | 15.2 | 92 | 15 | 1.11e-14 |
| multitype | 1351 | 38.9% | 23.9% | 15.0 | 263 | 60 | 1.86e-31 |
| others | 2819 | 41.3% | 34.8% | 6.4 | 309 | 128 | 2.36e-18 |
| **pooled** | 7593 | 39.3% | 29.8% | 9.6 | 1054 | 328 | 5.52e-89 |

Pooled drop 95% CI: [7.1, 12.0] pts (1020 distinct clean questions). Identical SQL for both twins in 31.9% of pairs. No closing fence (cap or loop guard): clean 1.0%, perturbed 1.0%. Execution errors: clean 36.1%, perturbed 37.1%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.666 [0.624, 0.707] | 0.624 [0.596, 0.654] |
| p_min | 0.746 [0.703, 0.784] | 0.716 [0.686, 0.744] |
| seq_logprob | 0.839 [0.805, 0.867] | 0.818 [0.793, 0.841] |
| neg_entropy | 0.648 [0.605, 0.688] | 0.615 [0.587, 0.646] |
| p_gm_platt | 0.656 [0.614, 0.698] | 0.616 [0.588, 0.646] |
| seq_platt | 0.832 [0.798, 0.862] | 0.814 [0.788, 0.838] |
| seq_len_lr | 0.833 [0.799, 0.864] | 0.813 [0.788, 0.836] |
| probe_lr | 0.775 [0.736, 0.813] | 0.770 [0.742, 0.796] |
| probe_mlp | 0.805 [0.768, 0.838] | 0.792 [0.765, 0.816] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.867 | 0.393 | 0.473 | 0.451 |
| p_gm | perturbed | 0.855 | 0.298 | 0.558 | 0.513 |
| p_gm_platt | clean | 0.475 | 0.393 | 0.083 | 0.229 |
| p_gm_platt | perturbed | 0.444 | 0.298 | 0.147 | 0.226 |
| seq_platt | clean | 0.471 | 0.393 | 0.080 | 0.170 |
| seq_platt | perturbed | 0.418 | 0.298 | 0.120 | 0.175 |
| seq_len_lr | clean | 0.472 | 0.393 | 0.087 | 0.171 |
| seq_len_lr | perturbed | 0.415 | 0.298 | 0.118 | 0.175 |
| probe_lr | clean | 0.415 | 0.393 | 0.154 | 0.215 |
| probe_lr | perturbed | 0.345 | 0.298 | 0.149 | 0.204 |
| probe_mlp | clean | 0.470 | 0.393 | 0.088 | 0.182 |
| probe_mlp | perturbed | 0.424 | 0.298 | 0.126 | 0.185 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 2985 clean-correct pairs, 1054 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0113 | -0.0310 | 0.616 [0.577, 0.658] | 0.600 | 0.0000 | 0.284 |
| p_min | -0.0208 | -0.0701 | 0.622 [0.584, 0.660] | 0.689 | 0.0000 | 0.299 |
| seq_logprob | -0.2303 | -1.9333 | 0.737 [0.696, 0.780] | 0.768 | 0.0000 | 0.195 |
| neg_entropy | -0.0316 | -0.0824 | 0.625 [0.587, 0.663] | 0.596 | 0.0000 | 0.256 |
| p_gm_platt | -0.0365 | -0.0809 | 0.608 [0.569, 0.651] | 0.602 | 0.0000 | 0.284 |
| seq_platt | -0.0291 | -0.2097 | 0.736 [0.696, 0.778] | 0.764 | 0.0000 | 0.195 |
| seq_len_lr | -0.0332 | -0.2209 | 0.740 [0.700, 0.782] | 0.764 | 0.0000 | 0.186 |
| probe_lr | -0.0598 | -0.2661 | 0.699 [0.663, 0.739] | 0.720 | 0.0000 | 0.157 |
| probe_mlp | -0.0297 | -0.2094 | 0.767 [0.734, 0.803] | 0.737 | 0.0000 | 0.129 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.34, R→W 8.39; flip AUROC from length increase alone 0.656 [0.609, 0.707].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 385 | 124 | 0.603 | 0.355 |
| keyword_carrier | 218 | 23 | 0.841 | 0.087 |
| column_synonym | 158 | 75 | 0.547 | 0.267 |
| column_carrier | 247 | 102 | 0.616 | 0.176 |
| column_attribute | 50 | 18 | 0.576 | 0.222 |
| column_value | 92 | 48 | 0.602 | 0.354 |
| value_synonym | 146 | 92 | 0.548 | 0.283 |
| multitype | 526 | 263 | 0.564 | 0.278 |
| others | 1163 | 309 | 0.618 | 0.307 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.527, 0.669] | [0.638, 0.792] | [0.645, 0.796] | [0.545, 0.702] |
| keyword_carrier | [0.743, 0.930] | [0.715, 0.941] | [0.738, 0.955] | [0.739, 0.967] |
| column_synonym | [0.435, 0.665] | [0.714, 0.896] | [0.704, 0.891] | [0.571, 0.772] |
| column_carrier | [0.517, 0.711] | [0.693, 0.857] | [0.684, 0.845] | [0.663, 0.820] |
| column_attribute | [0.394, 0.765] | [0.397, 0.854] | [0.405, 0.859] | [0.449, 0.840] |
| column_value | [0.403, 0.772] | [0.458, 0.833] | [0.470, 0.843] | [0.440, 0.769] |
| value_synonym | [0.410, 0.690] | [0.466, 0.725] | [0.487, 0.735] | [0.475, 0.749] |
| multitype | [0.497, 0.631] | [0.619, 0.768] | [0.619, 0.766] | [0.584, 0.730] |
| others | [0.559, 0.674] | [0.704, 0.808] | [0.709, 0.813] | [0.632, 0.731] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (2140 clean-correct pairs, 430 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.616 | 0.632 [0.594, 0.675] | 0.611 |
| p_min | 0.622 | 0.552 [0.513, 0.587] | 0.555 |
| seq_logprob | 0.737 | 0.637 [0.600, 0.675] | 0.627 |
| neg_entropy | 0.625 | 0.655 [0.618, 0.692] | 0.662 |
| p_gm_platt | 0.608 | 0.623 [0.584, 0.666] | 0.609 |
| seq_platt | 0.736 | 0.688 [0.649, 0.729] | 0.630 |
| seq_len_lr | 0.740 | 0.687 [0.649, 0.729] | 0.632 |
| probe_lr | 0.699 | 0.651 [0.612, 0.694] | 0.656 |
| probe_mlp | 0.767 | 0.666 [0.624, 0.705] | 0.720 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.600, perturbed 0.702. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.483 | 0.624 | 0.10 (0.10) | 0.002 | 0.000 | 0.001 | 0.500 |
| p_gm | 0.483 | 0.624 | 0.20 (0.20) | 0.035 | 0.194 | 0.020 | 0.474 |
| p_gm | 0.483 | 0.624 | 0.30 (0.30) | 0.089 | 0.297 | 0.048 | 0.508 |
| p_gm | 0.483 | 0.624 | half_base (0.30) | 0.089 | 0.297 | 0.048 | 0.508 |
| p_min | 0.418 | 0.560 | 0.10 (0.10) | 0.001 | 0.000 | 0.000 | 1.000 |
| p_min | 0.418 | 0.560 | 0.20 (0.20) | 0.006 | 0.167 | 0.007 | 0.556 |
| p_min | 0.418 | 0.560 | 0.30 (0.30) | 0.279 | 0.298 | 0.214 | 0.427 |
| p_min | 0.418 | 0.560 | half_base (0.30) | 0.279 | 0.298 | 0.214 | 0.427 |
| seq_logprob | 0.351 | 0.497 | 0.10 (0.10) | 0.003 | 0.000 | 0.001 | 0.222 |
| seq_logprob | 0.351 | 0.497 | 0.20 (0.20) | 0.266 | 0.199 | 0.189 | 0.347 |
| seq_logprob | 0.351 | 0.497 | 0.30 (0.30) | 0.439 | 0.299 | 0.348 | 0.408 |
| seq_logprob | 0.351 | 0.497 | half_base (0.30) | 0.439 | 0.299 | 0.348 | 0.408 |
| neg_entropy | 0.499 | 0.636 | 0.10 (0.10) | 0.015 | 0.067 | 0.007 | 0.377 |
| neg_entropy | 0.499 | 0.636 | 0.20 (0.20) | 0.017 | 0.176 | 0.007 | 0.364 |
| neg_entropy | 0.499 | 0.636 | 0.30 (0.30) | 0.044 | 0.289 | 0.022 | 0.512 |
| neg_entropy | 0.499 | 0.636 | half_base (0.30) | 0.044 | 0.289 | 0.022 | 0.512 |
| p_gm_platt | 0.491 | 0.627 | 0.10 (0.10) | 0.010 | 0.100 | 0.004 | 0.429 |
| p_gm_platt | 0.491 | 0.627 | 0.20 (0.20) | 0.037 | 0.184 | 0.024 | 0.453 |
| p_gm_platt | 0.491 | 0.627 | 0.30 (0.30) | 0.059 | 0.300 | 0.035 | 0.475 |
| p_gm_platt | 0.491 | 0.627 | half_base (0.30) | 0.059 | 0.300 | 0.035 | 0.475 |
| seq_platt | 0.361 | 0.505 | 0.10 (0.10) | 0.002 | 0.000 | 0.000 | 0.667 |
| seq_platt | 0.361 | 0.505 | 0.20 (0.20) | 0.248 | 0.198 | 0.175 | 0.354 |
| seq_platt | 0.361 | 0.505 | 0.30 (0.30) | 0.438 | 0.300 | 0.346 | 0.413 |
| seq_platt | 0.361 | 0.505 | half_base (0.30) | 0.438 | 0.300 | 0.346 | 0.413 |
| seq_len_lr | 0.366 | 0.512 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.366 | 0.512 | 0.20 (0.20) | 0.257 | 0.198 | 0.178 | 0.348 |
| seq_len_lr | 0.366 | 0.512 | 0.30 (0.30) | 0.442 | 0.299 | 0.353 | 0.413 |
| seq_len_lr | 0.366 | 0.512 | half_base (0.30) | 0.442 | 0.299 | 0.353 | 0.413 |
| probe_lr | 0.380 | 0.510 | 0.10 (0.10) | 0.065 | 0.091 | 0.036 | 0.182 |
| probe_lr | 0.380 | 0.510 | 0.20 (0.20) | 0.143 | 0.199 | 0.093 | 0.306 |
| probe_lr | 0.380 | 0.510 | 0.30 (0.30) | 0.242 | 0.300 | 0.173 | 0.390 |
| probe_lr | 0.380 | 0.510 | half_base (0.30) | 0.242 | 0.300 | 0.173 | 0.390 |
| probe_mlp | 0.358 | 0.498 | 0.10 (0.10) | 0.054 | 0.091 | 0.028 | 0.158 |
| probe_mlp | 0.358 | 0.498 | 0.20 (0.20) | 0.201 | 0.200 | 0.153 | 0.362 |
| probe_mlp | 0.358 | 0.498 | 0.30 (0.30) | 0.376 | 0.299 | 0.320 | 0.439 |
| probe_mlp | 0.358 | 0.498 | half_base (0.30) | 0.376 | 0.299 | 0.320 | 0.439 |

Figures: `figures/`.
