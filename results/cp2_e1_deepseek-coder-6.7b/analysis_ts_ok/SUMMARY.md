# cp2_e1_deepseek-coder-6.7b: auto-generated results summary (label `ts_ok`)

Model `deepseek-ai/deepseek-coder-6.7b-instruct` (rev `e5d64add`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 45.8% | 38.4% | 7.3 | 122 | 52 | 1.15e-07 |
| keyword_carrier | 399 | 69.4% | 66.9% | 2.5 | 25 | 15 | 0.154 |
| column_synonym | 563 | 47.4% | 33.7% | 13.7 | 106 | 29 | 1.66e-11 |
| column_carrier | 579 | 61.1% | 29.7% | 31.4 | 193 | 11 | 4e-44 |
| column_attribute | 119 | 55.5% | 26.9% | 28.6 | 36 | 2 | 5.4e-09 |
| column_value | 304 | 69.7% | 35.5% | 34.2 | 109 | 5 | 1.48e-26 |
| value_synonym | 506 | 56.9% | 33.2% | 23.7 | 138 | 18 | 4.24e-24 |
| multitype | 1351 | 55.7% | 33.7% | 22.0 | 348 | 51 | 1.85e-55 |
| others | 2819 | 58.3% | 49.7% | 8.6 | 350 | 108 | 7.46e-31 |
| **pooled** | 7593 | 56.6% | 41.6% | 15.0 | 1427 | 291 | 1.13e-179 |

Pooled drop 95% CI: [12.5, 17.8] pts (1020 distinct clean questions). Identical SQL for both twins in 36.3% of pairs. No closing fence (cap or loop guard): clean 0.1%, perturbed 0.3%. Execution errors: clean 3.9%, perturbed 4.1%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.548 [0.506, 0.592] | 0.566 [0.538, 0.595] |
| p_min | 0.638 [0.600, 0.676] | 0.616 [0.592, 0.642] |
| seq_logprob | 0.799 [0.765, 0.832] | 0.789 [0.767, 0.809] |
| neg_entropy | 0.563 [0.522, 0.603] | 0.574 [0.546, 0.602] |
| p_gm_platt | 0.492 [0.451, 0.535] | 0.526 [0.498, 0.555] |
| seq_platt | 0.793 [0.757, 0.825] | 0.784 [0.762, 0.805] |
| seq_len_lr | 0.804 [0.769, 0.835] | 0.790 [0.766, 0.813] |
| probe_lr | 0.822 [0.792, 0.851] | 0.829 [0.810, 0.849] |
| probe_mlp | 0.785 [0.751, 0.814] | 0.783 [0.758, 0.806] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.947 | 0.566 | 0.381 | 0.390 |
| p_gm | perturbed | 0.942 | 0.416 | 0.526 | 0.518 |
| p_gm_platt | clean | 0.646 | 0.566 | 0.083 | 0.256 |
| p_gm_platt | perturbed | 0.639 | 0.416 | 0.223 | 0.293 |
| seq_platt | clean | 0.638 | 0.566 | 0.122 | 0.200 |
| seq_platt | perturbed | 0.592 | 0.416 | 0.179 | 0.226 |
| seq_len_lr | clean | 0.638 | 0.566 | 0.091 | 0.188 |
| seq_len_lr | perturbed | 0.600 | 0.416 | 0.184 | 0.221 |
| probe_lr | clean | 0.646 | 0.566 | 0.159 | 0.201 |
| probe_lr | perturbed | 0.537 | 0.416 | 0.170 | 0.209 |
| probe_mlp | clean | 0.651 | 0.566 | 0.124 | 0.205 |
| probe_mlp | perturbed | 0.585 | 0.416 | 0.175 | 0.230 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 4295 clean-correct pairs, 1427 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0037 | -0.0104 | 0.577 [0.542, 0.608] | 0.621 | 0.0000 | 0.359 |
| p_min | -0.0157 | -0.0400 | 0.563 [0.525, 0.599] | 0.623 | 0.0000 | 0.397 |
| seq_logprob | -0.1088 | -1.0689 | 0.714 [0.678, 0.747] | 0.758 | 0.0000 | 0.224 |
| neg_entropy | -0.0085 | -0.0220 | 0.591 [0.558, 0.623] | 0.616 | 0.0000 | 0.315 |
| p_gm_platt | -0.0061 | -0.0151 | 0.573 [0.538, 0.604] | 0.605 | 0.0000 | 0.359 |
| seq_platt | -0.0132 | -0.1471 | 0.715 [0.678, 0.749] | 0.754 | 0.0000 | 0.224 |
| seq_len_lr | -0.0072 | -0.1385 | 0.716 [0.678, 0.752] | 0.728 | 0.0000 | 0.247 |
| probe_lr | -0.0459 | -0.3829 | 0.805 [0.776, 0.833] | 0.820 | 0.0000 | 0.119 |
| probe_mlp | -0.0310 | -0.2154 | 0.754 [0.721, 0.787] | 0.759 | 0.0000 | 0.155 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.28, R→W 11.08; flip AUROC from length increase alone 0.671 [0.628, 0.715].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 436 | 122 | 0.534 | 0.418 |
| keyword_carrier | 277 | 25 | 0.670 | 0.240 |
| column_synonym | 267 | 106 | 0.527 | 0.349 |
| column_carrier | 354 | 193 | 0.540 | 0.311 |
| column_attribute | 66 | 36 | 0.408 | 0.639 |
| column_value | 212 | 109 | 0.721 | 0.239 |
| value_synonym | 288 | 138 | 0.534 | 0.457 |
| multitype | 752 | 348 | 0.586 | 0.342 |
| others | 1643 | 350 | 0.570 | 0.363 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.459, 0.610] | [0.613, 0.761] | [0.629, 0.778] | [0.687, 0.810] |
| keyword_carrier | [0.480, 0.829] | [0.580, 0.932] | [0.452, 0.877] | [0.588, 0.905] |
| column_synonym | [0.451, 0.602] | [0.665, 0.822] | [0.697, 0.858] | [0.691, 0.830] |
| column_carrier | [0.463, 0.623] | [0.609, 0.746] | [0.642, 0.776] | [0.719, 0.837] |
| column_attribute | [0.263, 0.591] | [0.359, 0.720] | [0.396, 0.760] | [0.504, 0.861] |
| column_value | [0.639, 0.799] | [0.589, 0.803] | [0.457, 0.758] | [0.496, 0.779] |
| value_synonym | [0.436, 0.629] | [0.568, 0.754] | [0.578, 0.757] | [0.746, 0.889] |
| multitype | [0.534, 0.639] | [0.661, 0.769] | [0.658, 0.767] | [0.736, 0.829] |
| others | [0.524, 0.615] | [0.685, 0.775] | [0.704, 0.796] | [0.791, 0.867] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (2510 clean-correct pairs, 251 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.577 | 0.608 [0.574, 0.639] | 0.628 |
| p_min | 0.563 | 0.532 [0.493, 0.568] | 0.522 |
| seq_logprob | 0.714 | 0.646 [0.612, 0.678] | 0.636 |
| neg_entropy | 0.591 | 0.625 [0.591, 0.657] | 0.646 |
| p_gm_platt | 0.573 | 0.614 [0.580, 0.644] | 0.608 |
| seq_platt | 0.715 | 0.644 [0.609, 0.677] | 0.642 |
| seq_len_lr | 0.716 | 0.656 [0.619, 0.690] | 0.621 |
| probe_lr | 0.805 | 0.749 [0.716, 0.782] | 0.731 |
| probe_mlp | 0.754 | 0.683 [0.646, 0.720] | 0.625 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.435, perturbed 0.584. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.382 | 0.518 | 0.10 (0.10) | 0.018 | 0.056 | 0.008 | 0.246 |
| p_gm | 0.382 | 0.518 | 0.20 (0.20) | 0.029 | 0.200 | 0.018 | 0.381 |
| p_gm | 0.382 | 0.518 | 0.30 (0.30) | 0.118 | 0.300 | 0.080 | 0.431 |
| p_gm | 0.382 | 0.518 | half_base (0.22) | 0.029 | 0.200 | 0.018 | 0.381 |
| p_min | 0.321 | 0.486 | 0.10 (0.10) | 0.062 | 0.095 | 0.042 | 0.317 |
| p_min | 0.321 | 0.486 | 0.20 (0.20) | 0.100 | 0.196 | 0.075 | 0.400 |
| p_min | 0.321 | 0.486 | 0.30 (0.30) | 0.327 | 0.299 | 0.289 | 0.465 |
| p_min | 0.321 | 0.486 | half_base (0.22) | 0.158 | 0.217 | 0.129 | 0.416 |
| seq_logprob | 0.211 | 0.356 | 0.10 (0.10) | 0.298 | 0.099 | 0.217 | 0.210 |
| seq_logprob | 0.211 | 0.356 | 0.20 (0.20) | 0.476 | 0.200 | 0.401 | 0.322 |
| seq_logprob | 0.211 | 0.356 | 0.30 (0.30) | 0.668 | 0.300 | 0.586 | 0.424 |
| seq_logprob | 0.211 | 0.356 | half_base (0.22) | 0.506 | 0.217 | 0.432 | 0.342 |
| neg_entropy | 0.385 | 0.518 | 0.10 (0.10) | 0.003 | 0.000 | 0.001 | 0.000 |
| neg_entropy | 0.385 | 0.518 | 0.20 (0.20) | 0.011 | 0.182 | 0.006 | 0.500 |
| neg_entropy | 0.385 | 0.518 | 0.30 (0.30) | 0.030 | 0.290 | 0.019 | 0.374 |
| neg_entropy | 0.385 | 0.518 | half_base (0.22) | 0.019 | 0.211 | 0.011 | 0.390 |
| p_gm_platt | 0.451 | 0.567 | 0.10 (0.10) | 0.001 | 0.000 | 0.000 | n/a |
| p_gm_platt | 0.451 | 0.567 | 0.20 (0.20) | 0.001 | 0.000 | 0.000 | n/a |
| p_gm_platt | 0.451 | 0.567 | 0.30 (0.30) | 0.001 | 0.000 | 0.000 | n/a |
| p_gm_platt | 0.451 | 0.567 | half_base (0.22) | 0.001 | 0.000 | 0.000 | n/a |
| seq_platt | 0.217 | 0.362 | 0.10 (0.10) | 0.275 | 0.100 | 0.203 | 0.218 |
| seq_platt | 0.217 | 0.362 | 0.20 (0.20) | 0.476 | 0.200 | 0.402 | 0.326 |
| seq_platt | 0.217 | 0.362 | 0.30 (0.30) | 0.651 | 0.300 | 0.573 | 0.420 |
| seq_platt | 0.217 | 0.362 | half_base (0.22) | 0.497 | 0.217 | 0.421 | 0.336 |
| seq_len_lr | 0.215 | 0.364 | 0.10 (0.10) | 0.250 | 0.098 | 0.195 | 0.246 |
| seq_len_lr | 0.215 | 0.364 | 0.20 (0.20) | 0.474 | 0.199 | 0.417 | 0.327 |
| seq_len_lr | 0.215 | 0.364 | 0.30 (0.30) | 0.693 | 0.300 | 0.617 | 0.423 |
| seq_len_lr | 0.215 | 0.364 | half_base (0.22) | 0.528 | 0.217 | 0.470 | 0.350 |
| probe_lr | 0.211 | 0.328 | 0.10 (0.10) | 0.278 | 0.099 | 0.195 | 0.133 |
| probe_lr | 0.211 | 0.328 | 0.20 (0.20) | 0.458 | 0.199 | 0.331 | 0.242 |
| probe_lr | 0.211 | 0.328 | 0.30 (0.30) | 0.687 | 0.300 | 0.566 | 0.388 |
| probe_lr | 0.211 | 0.328 | half_base (0.22) | 0.516 | 0.217 | 0.393 | 0.286 |
| probe_mlp | 0.224 | 0.358 | 0.10 (0.10) | 0.227 | 0.099 | 0.161 | 0.166 |
| probe_mlp | 0.224 | 0.358 | 0.20 (0.20) | 0.422 | 0.200 | 0.333 | 0.305 |
| probe_mlp | 0.224 | 0.358 | 0.30 (0.30) | 0.690 | 0.300 | 0.607 | 0.432 |
| probe_mlp | 0.224 | 0.358 | half_base (0.22) | 0.453 | 0.216 | 0.364 | 0.317 |

Figures: `figures/`.
