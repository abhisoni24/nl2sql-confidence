# cp2_e1_qwen2.5-coder-1.5b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 50.6% | 42.9% | 7.7 | 115 | 42 | 4.85e-09 |
| keyword_carrier | 399 | 71.7% | 65.7% | 6.0 | 32 | 8 | 0.000182 |
| column_synonym | 563 | 45.5% | 32.5% | 13.0 | 100 | 27 | 4.73e-11 |
| column_carrier | 579 | 47.0% | 39.4% | 7.6 | 83 | 39 | 8.41e-05 |
| column_attribute | 119 | 26.9% | 29.4% | -2.5 | 9 | 12 | 0.664 |
| column_value | 304 | 38.8% | 23.0% | 15.8 | 60 | 12 | 8.06e-09 |
| value_synonym | 506 | 46.6% | 31.8% | 14.8 | 93 | 18 | 2.26e-13 |
| multitype | 1351 | 44.3% | 32.0% | 12.3 | 238 | 72 | 6.82e-22 |
| others | 2819 | 55.8% | 48.2% | 7.7 | 315 | 99 | 2.52e-27 |
| **pooled** | 7593 | 50.8% | 41.3% | 9.4 | 1045 | 329 | 5.14e-87 |

Pooled drop 95% CI: [7.2, 11.7] pts (1020 distinct clean questions). Identical SQL for both twins in 44.5% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.1%. Execution errors: clean 20.3%, perturbed 21.2%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.598 [0.553, 0.639] | 0.592 [0.560, 0.620] |
| p_min | 0.740 [0.702, 0.774] | 0.708 [0.680, 0.734] |
| seq_logprob | 0.831 [0.802, 0.858] | 0.803 [0.781, 0.825] |
| neg_entropy | 0.539 [0.494, 0.579] | 0.535 [0.505, 0.563] |
| p_gm_platt | 0.578 [0.535, 0.616] | 0.579 [0.548, 0.606] |
| seq_platt | 0.826 [0.797, 0.854] | 0.800 [0.776, 0.822] |
| seq_len_lr | 0.825 [0.797, 0.854] | 0.798 [0.774, 0.820] |
| probe_lr | 0.804 [0.771, 0.835] | 0.778 [0.751, 0.800] |
| probe_mlp | 0.837 [0.810, 0.865] | 0.808 [0.786, 0.829] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.904 | 0.508 | 0.396 | 0.402 |
| p_gm | perturbed | 0.895 | 0.413 | 0.481 | 0.470 |
| p_gm_platt | clean | 0.637 | 0.508 | 0.131 | 0.262 |
| p_gm_platt | perturbed | 0.618 | 0.413 | 0.208 | 0.281 |
| seq_platt | clean | 0.629 | 0.508 | 0.146 | 0.197 |
| seq_platt | perturbed | 0.586 | 0.413 | 0.173 | 0.216 |
| seq_len_lr | clean | 0.628 | 0.508 | 0.121 | 0.192 |
| seq_len_lr | perturbed | 0.594 | 0.413 | 0.181 | 0.216 |
| probe_lr | clean | 0.606 | 0.508 | 0.160 | 0.212 |
| probe_lr | perturbed | 0.542 | 0.413 | 0.194 | 0.235 |
| probe_mlp | clean | 0.612 | 0.508 | 0.109 | 0.178 |
| probe_mlp | perturbed | 0.572 | 0.413 | 0.162 | 0.204 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 3854 clean-correct pairs, 1045 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0089 | -0.0241 | 0.619 [0.578, 0.663] | 0.637 | 0.0000 | 0.262 |
| p_min | -0.0190 | -0.0797 | 0.609 [0.566, 0.648] | 0.709 | 0.0000 | 0.340 |
| seq_logprob | -0.1865 | -1.4132 | 0.708 [0.662, 0.750] | 0.751 | 0.0000 | 0.227 |
| neg_entropy | -0.0273 | -0.0644 | 0.615 [0.578, 0.654] | 0.599 | 0.0000 | 0.242 |
| p_gm_platt | -0.0179 | -0.0451 | 0.614 [0.572, 0.658] | 0.636 | 0.0000 | 0.262 |
| seq_platt | -0.0186 | -0.1499 | 0.710 [0.666, 0.754] | 0.745 | 0.0000 | 0.227 |
| seq_len_lr | -0.0126 | -0.1328 | 0.694 [0.648, 0.738] | 0.725 | 0.0000 | 0.249 |
| probe_lr | -0.0497 | -0.2424 | 0.715 [0.681, 0.748] | 0.716 | 0.0000 | 0.165 |
| probe_mlp | -0.0313 | -0.1778 | 0.726 [0.689, 0.759] | 0.739 | 0.0000 | 0.189 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.14, R→W 7.01; flip AUROC from length increase alone 0.636 [0.587, 0.680].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 482 | 115 | 0.624 | 0.296 |
| keyword_carrier | 286 | 32 | 0.769 | 0.094 |
| column_synonym | 256 | 100 | 0.597 | 0.230 |
| column_carrier | 272 | 83 | 0.629 | 0.217 |
| column_attribute | 32 | 9 | 0.667 | 0.222 |
| column_value | 118 | 60 | 0.533 | 0.267 |
| value_synonym | 236 | 93 | 0.584 | 0.258 |
| multitype | 598 | 238 | 0.581 | 0.282 |
| others | 1574 | 315 | 0.622 | 0.276 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.551, 0.698] | [0.598, 0.755] | [0.583, 0.736] | [0.709, 0.830] |
| keyword_carrier | [0.673, 0.871] | [0.439, 0.890] | [0.388, 0.880] | [0.529, 0.907] |
| column_synonym | [0.495, 0.691] | [0.737, 0.880] | [0.728, 0.878] | [0.592, 0.755] |
| column_carrier | [0.527, 0.730] | [0.695, 0.851] | [0.676, 0.840] | [0.649, 0.832] |
| column_attribute | [0.325, 0.933] | [0.700, 1.000] | [0.682, 1.000] | [0.400, 0.858] |
| column_value | [0.394, 0.688] | [0.583, 0.858] | [0.590, 0.881] | [0.621, 0.803] |
| value_synonym | [0.453, 0.706] | [0.507, 0.745] | [0.501, 0.734] | [0.482, 0.666] |
| multitype | [0.504, 0.651] | [0.627, 0.766] | [0.610, 0.756] | [0.635, 0.738] |
| others | [0.570, 0.672] | [0.614, 0.721] | [0.589, 0.704] | [0.627, 0.727] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (2888 clean-correct pairs, 418 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.619 | 0.630 [0.589, 0.674] | 0.586 |
| p_min | 0.609 | 0.547 [0.507, 0.588] | 0.514 |
| seq_logprob | 0.708 | 0.653 [0.611, 0.693] | 0.614 |
| neg_entropy | 0.615 | 0.662 [0.628, 0.701] | 0.644 |
| p_gm_platt | 0.614 | 0.626 [0.585, 0.669] | 0.577 |
| seq_platt | 0.710 | 0.660 [0.620, 0.701] | 0.621 |
| seq_len_lr | 0.694 | 0.664 [0.623, 0.704] | 0.619 |
| probe_lr | 0.715 | 0.644 [0.605, 0.682] | 0.631 |
| probe_mlp | 0.726 | 0.667 [0.627, 0.707] | 0.684 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.461, perturbed 0.587. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.365 | 0.485 | 0.10 (0.10) | 0.050 | 0.098 | 0.025 | 0.132 |
| p_gm | 0.365 | 0.485 | 0.20 (0.20) | 0.104 | 0.198 | 0.057 | 0.218 |
| p_gm | 0.365 | 0.485 | 0.30 (0.30) | 0.225 | 0.300 | 0.153 | 0.379 |
| p_gm | 0.365 | 0.485 | half_base (0.23) | 0.126 | 0.225 | 0.073 | 0.267 |
| p_min | 0.270 | 0.399 | 0.10 (0.10) | 0.197 | 0.100 | 0.145 | 0.192 |
| p_min | 0.270 | 0.399 | 0.20 (0.20) | 0.350 | 0.199 | 0.284 | 0.292 |
| p_min | 0.270 | 0.399 | 0.30 (0.30) | 0.514 | 0.300 | 0.430 | 0.405 |
| p_min | 0.270 | 0.399 | half_base (0.23) | 0.396 | 0.230 | 0.317 | 0.321 |
| seq_logprob | 0.227 | 0.348 | 0.10 (0.10) | 0.316 | 0.099 | 0.237 | 0.197 |
| seq_logprob | 0.227 | 0.348 | 0.20 (0.20) | 0.478 | 0.199 | 0.404 | 0.304 |
| seq_logprob | 0.227 | 0.348 | 0.30 (0.30) | 0.620 | 0.299 | 0.521 | 0.384 |
| seq_logprob | 0.227 | 0.348 | half_base (0.23) | 0.517 | 0.230 | 0.436 | 0.330 |
| neg_entropy | 0.416 | 0.546 | 0.10 (0.10) | 0.029 | 0.100 | 0.010 | 0.082 |
| neg_entropy | 0.416 | 0.546 | 0.20 (0.20) | 0.050 | 0.196 | 0.019 | 0.257 |
| neg_entropy | 0.416 | 0.546 | 0.30 (0.30) | 0.085 | 0.299 | 0.047 | 0.412 |
| neg_entropy | 0.416 | 0.546 | half_base (0.23) | 0.054 | 0.218 | 0.024 | 0.315 |
| p_gm_platt | 0.390 | 0.503 | 0.10 (0.10) | 0.016 | 0.062 | 0.005 | 0.027 |
| p_gm_platt | 0.390 | 0.503 | 0.20 (0.20) | 0.039 | 0.200 | 0.020 | 0.206 |
| p_gm_platt | 0.390 | 0.503 | 0.30 (0.30) | 0.187 | 0.298 | 0.129 | 0.396 |
| p_gm_platt | 0.390 | 0.503 | half_base (0.23) | 0.043 | 0.227 | 0.022 | 0.222 |
| seq_platt | 0.230 | 0.352 | 0.10 (0.10) | 0.278 | 0.099 | 0.202 | 0.188 |
| seq_platt | 0.230 | 0.352 | 0.20 (0.20) | 0.467 | 0.200 | 0.390 | 0.294 |
| seq_platt | 0.230 | 0.352 | 0.30 (0.30) | 0.620 | 0.299 | 0.520 | 0.386 |
| seq_platt | 0.230 | 0.352 | half_base (0.23) | 0.517 | 0.230 | 0.445 | 0.338 |
| seq_len_lr | 0.236 | 0.363 | 0.10 (0.10) | 0.217 | 0.100 | 0.159 | 0.210 |
| seq_len_lr | 0.236 | 0.363 | 0.20 (0.20) | 0.475 | 0.200 | 0.410 | 0.304 |
| seq_len_lr | 0.236 | 0.363 | 0.30 (0.30) | 0.635 | 0.299 | 0.554 | 0.400 |
| seq_len_lr | 0.236 | 0.363 | half_base (0.23) | 0.517 | 0.230 | 0.447 | 0.330 |
| probe_lr | 0.239 | 0.367 | 0.10 (0.10) | 0.183 | 0.096 | 0.103 | 0.150 |
| probe_lr | 0.239 | 0.367 | 0.20 (0.20) | 0.413 | 0.200 | 0.310 | 0.295 |
| probe_lr | 0.239 | 0.367 | 0.30 (0.30) | 0.637 | 0.300 | 0.544 | 0.400 |
| probe_lr | 0.239 | 0.367 | half_base (0.23) | 0.475 | 0.229 | 0.388 | 0.327 |
| probe_mlp | 0.217 | 0.346 | 0.10 (0.10) | 0.288 | 0.099 | 0.212 | 0.195 |
| probe_mlp | 0.217 | 0.346 | 0.20 (0.20) | 0.526 | 0.199 | 0.461 | 0.325 |
| probe_mlp | 0.217 | 0.346 | 0.30 (0.30) | 0.671 | 0.300 | 0.603 | 0.417 |
| probe_mlp | 0.217 | 0.346 | half_base (0.23) | 0.572 | 0.230 | 0.518 | 0.363 |

Figures: `figures/`.
