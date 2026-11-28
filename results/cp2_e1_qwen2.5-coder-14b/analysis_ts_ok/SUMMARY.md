# cp2_e1_qwen2.5-coder-14b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-14B-Instruct` (rev `aedcc2d4`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 69.7% | 57.8% | 11.9 | 131 | 18 | 2.28e-22 |
| keyword_carrier | 399 | 84.2% | 78.9% | 5.3 | 28 | 7 | 0.000508 |
| column_synonym | 563 | 71.2% | 54.5% | 16.7 | 109 | 15 | 8.67e-19 |
| column_carrier | 579 | 72.4% | 58.7% | 13.6 | 90 | 11 | 1.42e-16 |
| column_attribute | 119 | 79.8% | 53.8% | 26.1 | 35 | 4 | 3.35e-07 |
| column_value | 304 | 76.0% | 48.4% | 27.6 | 89 | 5 | 5.86e-21 |
| value_synonym | 506 | 69.6% | 44.1% | 25.5 | 134 | 5 | 1.2e-33 |
| multitype | 1351 | 73.4% | 50.6% | 22.8 | 332 | 24 | 1.84e-70 |
| others | 2819 | 72.8% | 65.7% | 7.1 | 267 | 67 | 2.1e-29 |
| **pooled** | 7593 | 73.0% | 59.0% | 13.9 | 1215 | 156 | 1.48e-203 |

Pooled drop 95% CI: [11.9, 16.1] pts (1020 distinct clean questions). Identical SQL for both twins in 52.8% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.0%. Execution errors: clean 0.4%, perturbed 0.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.633 [0.587, 0.680] | 0.634 [0.604, 0.663] |
| p_min | 0.663 [0.620, 0.705] | 0.654 [0.628, 0.683] |
| seq_logprob | 0.748 [0.705, 0.792] | 0.731 [0.702, 0.759] |
| neg_entropy | 0.666 [0.616, 0.712] | 0.666 [0.635, 0.693] |
| p_gm_platt | 0.611 [0.564, 0.656] | 0.617 [0.586, 0.647] |
| seq_platt | 0.741 [0.697, 0.785] | 0.725 [0.695, 0.754] |
| seq_len_lr | 0.751 [0.707, 0.794] | 0.725 [0.694, 0.753] |
| probe_lr | 0.758 [0.717, 0.798] | 0.746 [0.722, 0.770] |
| probe_mlp | 0.717 [0.665, 0.760] | 0.716 [0.682, 0.746] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.963 | 0.730 | 0.233 | 0.248 |
| p_gm | perturbed | 0.959 | 0.590 | 0.368 | 0.372 |
| p_gm_platt | clean | 0.816 | 0.730 | 0.087 | 0.198 |
| p_gm_platt | perturbed | 0.806 | 0.590 | 0.215 | 0.279 |
| seq_platt | clean | 0.814 | 0.730 | 0.096 | 0.178 |
| seq_platt | perturbed | 0.799 | 0.590 | 0.209 | 0.254 |
| seq_len_lr | clean | 0.815 | 0.730 | 0.088 | 0.177 |
| seq_len_lr | perturbed | 0.805 | 0.590 | 0.215 | 0.257 |
| probe_lr | clean | 0.831 | 0.730 | 0.160 | 0.194 |
| probe_lr | perturbed | 0.771 | 0.590 | 0.220 | 0.262 |
| probe_mlp | clean | 0.854 | 0.730 | 0.133 | 0.194 |
| probe_mlp | perturbed | 0.807 | 0.590 | 0.220 | 0.265 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5542 clean-correct pairs, 1215 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0031 | -0.0131 | 0.604 [0.559, 0.646] | 0.656 | 0.0000 | 0.355 |
| p_min | -0.0123 | -0.0422 | 0.544 [0.504, 0.588] | 0.633 | 0.0000 | 0.411 |
| seq_logprob | -0.0607 | -0.4380 | 0.637 [0.593, 0.685] | 0.690 | 0.0000 | 0.327 |
| neg_entropy | -0.0082 | -0.0298 | 0.626 [0.584, 0.668] | 0.681 | 0.0000 | 0.307 |
| p_gm_platt | -0.0084 | -0.0267 | 0.589 [0.546, 0.632] | 0.645 | 0.0000 | 0.355 |
| seq_platt | -0.0061 | -0.0588 | 0.640 [0.597, 0.685] | 0.684 | 0.0000 | 0.327 |
| seq_len_lr | -0.0040 | -0.0427 | 0.636 [0.595, 0.680] | 0.660 | 0.0000 | 0.333 |
| probe_lr | -0.0325 | -0.1794 | 0.715 [0.678, 0.749] | 0.727 | 0.0000 | 0.186 |
| probe_mlp | -0.0303 | -0.1283 | 0.704 [0.667, 0.739] | 0.713 | 0.0000 | 0.190 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.20, R→W 1.78; flip AUROC from length increase alone 0.557 [0.511, 0.603].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 664 | 131 | 0.650 | 0.298 |
| keyword_carrier | 336 | 28 | 0.681 | 0.286 |
| column_synonym | 401 | 109 | 0.584 | 0.321 |
| column_carrier | 419 | 90 | 0.613 | 0.378 |
| column_attribute | 95 | 35 | 0.610 | 0.314 |
| column_value | 231 | 89 | 0.500 | 0.461 |
| value_synonym | 352 | 134 | 0.538 | 0.418 |
| multitype | 992 | 332 | 0.616 | 0.340 |
| others | 2052 | 267 | 0.605 | 0.352 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.572, 0.723] | [0.652, 0.789] | [0.658, 0.801] | [0.615, 0.763] |
| keyword_carrier | [0.573, 0.798] | [0.505, 0.852] | [0.486, 0.879] | [0.339, 0.711] |
| column_synonym | [0.498, 0.667] | [0.505, 0.693] | [0.520, 0.693] | [0.552, 0.727] |
| column_carrier | [0.501, 0.711] | [0.488, 0.698] | [0.467, 0.668] | [0.568, 0.753] |
| column_attribute | [0.404, 0.788] | [0.410, 0.794] | [0.420, 0.762] | [0.638, 0.885] |
| column_value | [0.361, 0.654] | [0.397, 0.662] | [0.381, 0.645] | [0.540, 0.763] |
| value_synonym | [0.434, 0.637] | [0.501, 0.696] | [0.493, 0.685] | [0.641, 0.823] |
| multitype | [0.551, 0.681] | [0.584, 0.719] | [0.576, 0.703] | [0.652, 0.758] |
| others | [0.548, 0.657] | [0.574, 0.680] | [0.596, 0.699] | [0.662, 0.763] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4361 clean-correct pairs, 497 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.604 | 0.595 [0.551, 0.639] | 0.550 |
| p_min | 0.544 | 0.523 [0.481, 0.570] | 0.488 |
| seq_logprob | 0.637 | 0.627 [0.585, 0.669] | 0.567 |
| neg_entropy | 0.626 | 0.616 [0.574, 0.657] | 0.597 |
| p_gm_platt | 0.589 | 0.574 [0.531, 0.617] | 0.533 |
| seq_platt | 0.640 | 0.625 [0.583, 0.662] | 0.573 |
| seq_len_lr | 0.636 | 0.616 [0.574, 0.653] | 0.565 |
| probe_lr | 0.715 | 0.678 [0.638, 0.714] | 0.760 |
| probe_mlp | 0.704 | 0.690 [0.651, 0.728] | 0.750 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.269, perturbed 0.410. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.175 | 0.301 | 0.10 (0.10) | 0.216 | 0.100 | 0.164 | 0.208 |
| p_gm | 0.175 | 0.301 | 0.20 (0.20) | 0.542 | 0.199 | 0.462 | 0.316 |
| p_gm | 0.175 | 0.301 | 0.30 (0.30) | 1.000 | 0.269 | 0.998 | 0.409 |
| p_gm | 0.175 | 0.301 | half_base (0.13) | 0.282 | 0.132 | 0.213 | 0.237 |
| p_min | 0.160 | 0.290 | 0.10 (0.10) | 0.316 | 0.099 | 0.262 | 0.232 |
| p_min | 0.160 | 0.290 | 0.20 (0.20) | 0.648 | 0.200 | 0.616 | 0.329 |
| p_min | 0.160 | 0.290 | 0.30 (0.30) | 1.000 | 0.269 | 0.999 | 0.409 |
| p_min | 0.160 | 0.290 | half_base (0.13) | 0.426 | 0.133 | 0.388 | 0.266 |
| seq_logprob | 0.131 | 0.252 | 0.10 (0.10) | 0.462 | 0.100 | 0.390 | 0.208 |
| seq_logprob | 0.131 | 0.252 | 0.20 (0.20) | 0.805 | 0.200 | 0.765 | 0.324 |
| seq_logprob | 0.131 | 0.252 | 0.30 (0.30) | 1.000 | 0.269 | 0.998 | 0.408 |
| seq_logprob | 0.131 | 0.252 | half_base (0.13) | 0.560 | 0.133 | 0.504 | 0.244 |
| neg_entropy | 0.169 | 0.287 | 0.10 (0.10) | 0.171 | 0.098 | 0.114 | 0.205 |
| neg_entropy | 0.169 | 0.287 | 0.20 (0.20) | 0.642 | 0.200 | 0.551 | 0.308 |
| neg_entropy | 0.169 | 0.287 | 0.30 (0.30) | 1.000 | 0.269 | 0.998 | 0.409 |
| neg_entropy | 0.169 | 0.287 | half_base (0.13) | 0.302 | 0.133 | 0.213 | 0.236 |
| p_gm_platt | 0.186 | 0.310 | 0.10 (0.10) | 0.190 | 0.098 | 0.142 | 0.208 |
| p_gm_platt | 0.186 | 0.310 | 0.20 (0.20) | 0.511 | 0.200 | 0.452 | 0.325 |
| p_gm_platt | 0.186 | 0.310 | 0.30 (0.30) | 1.000 | 0.269 | 0.999 | 0.409 |
| p_gm_platt | 0.186 | 0.310 | half_base (0.13) | 0.221 | 0.133 | 0.162 | 0.219 |
| seq_platt | 0.136 | 0.260 | 0.10 (0.10) | 0.403 | 0.100 | 0.332 | 0.203 |
| seq_platt | 0.136 | 0.260 | 0.20 (0.20) | 0.800 | 0.200 | 0.763 | 0.323 |
| seq_platt | 0.136 | 0.260 | 0.30 (0.30) | 1.000 | 0.269 | 0.996 | 0.408 |
| seq_platt | 0.136 | 0.260 | half_base (0.13) | 0.540 | 0.134 | 0.480 | 0.245 |
| seq_len_lr | 0.136 | 0.265 | 0.10 (0.10) | 0.507 | 0.099 | 0.455 | 0.226 |
| seq_len_lr | 0.136 | 0.265 | 0.20 (0.20) | 0.776 | 0.199 | 0.741 | 0.319 |
| seq_len_lr | 0.136 | 0.265 | 0.30 (0.30) | 1.000 | 0.269 | 0.995 | 0.407 |
| seq_len_lr | 0.136 | 0.265 | half_base (0.13) | 0.608 | 0.134 | 0.567 | 0.265 |
| probe_lr | 0.131 | 0.234 | 0.10 (0.10) | 0.422 | 0.100 | 0.322 | 0.159 |
| probe_lr | 0.131 | 0.234 | 0.20 (0.20) | 0.805 | 0.200 | 0.746 | 0.321 |
| probe_lr | 0.131 | 0.234 | 0.30 (0.30) | 1.000 | 0.269 | 0.999 | 0.409 |
| probe_lr | 0.131 | 0.234 | half_base (0.13) | 0.556 | 0.134 | 0.444 | 0.214 |
| probe_mlp | 0.133 | 0.241 | 0.10 (0.10) | 0.355 | 0.099 | 0.282 | 0.171 |
| probe_mlp | 0.133 | 0.241 | 0.20 (0.20) | 0.762 | 0.199 | 0.678 | 0.311 |
| probe_mlp | 0.133 | 0.241 | 0.30 (0.30) | 1.000 | 0.269 | 0.998 | 0.409 |
| probe_mlp | 0.133 | 0.241 | half_base (0.13) | 0.528 | 0.134 | 0.427 | 0.232 |

Figures: `figures/`.
