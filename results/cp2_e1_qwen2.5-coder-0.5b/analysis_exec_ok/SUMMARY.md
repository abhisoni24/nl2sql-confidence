# cp2_e1_qwen2.5-coder-0.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-0.5B-Instruct` (rev `ea3f2471`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 45.5% | 38.0% | 7.6 | 127 | 55 | 9.76e-08 |
| keyword_carrier | 399 | 63.2% | 62.4% | 0.8 | 25 | 22 | 0.771 |
| column_synonym | 563 | 36.8% | 25.4% | 11.4 | 86 | 22 | 3.99e-10 |
| column_carrier | 579 | 50.3% | 40.1% | 10.2 | 109 | 50 | 3.31e-06 |
| column_attribute | 119 | 50.4% | 40.3% | 10.1 | 21 | 9 | 0.0428 |
| column_value | 304 | 53.6% | 35.9% | 17.8 | 60 | 6 | 2.73e-12 |
| value_synonym | 506 | 33.2% | 17.8% | 15.4 | 96 | 18 | 4.72e-14 |
| multitype | 1351 | 45.0% | 30.3% | 14.7 | 272 | 74 | 9.85e-28 |
| others | 2819 | 48.9% | 42.5% | 6.4 | 344 | 163 | 6.44e-16 |
| **pooled** | 7593 | 46.9% | 37.4% | 9.5 | 1140 | 419 | 4.16e-77 |

Pooled drop 95% CI: [7.0, 12.1] pts (1020 distinct clean questions). Identical SQL for both twins in 31.9% of pairs. No closing fence (cap or loop guard): clean 1.0%, perturbed 1.0%. Execution errors: clean 36.1%, perturbed 37.1%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.671 [0.630, 0.713] | 0.633 [0.607, 0.662] |
| p_min | 0.735 [0.693, 0.772] | 0.713 [0.687, 0.737] |
| seq_logprob | 0.822 [0.786, 0.853] | 0.803 [0.778, 0.828] |
| neg_entropy | 0.640 [0.597, 0.682] | 0.613 [0.585, 0.644] |
| p_gm_platt | 0.656 [0.615, 0.698] | 0.617 [0.591, 0.647] |
| seq_platt | 0.817 [0.778, 0.848] | 0.800 [0.774, 0.825] |
| seq_len_lr | 0.821 [0.783, 0.852] | 0.802 [0.775, 0.826] |
| probe_lr | 0.755 [0.716, 0.793] | 0.744 [0.719, 0.771] |
| probe_mlp | 0.765 [0.726, 0.800] | 0.737 [0.709, 0.766] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.867 | 0.469 | 0.397 | 0.394 |
| p_gm | perturbed | 0.855 | 0.374 | 0.481 | 0.457 |
| p_gm_platt | clean | 0.475 | 0.469 | 0.037 | 0.232 |
| p_gm_platt | perturbed | 0.444 | 0.374 | 0.072 | 0.232 |
| seq_platt | clean | 0.471 | 0.469 | 0.045 | 0.174 |
| seq_platt | perturbed | 0.418 | 0.374 | 0.053 | 0.178 |
| seq_len_lr | clean | 0.472 | 0.469 | 0.050 | 0.173 |
| seq_len_lr | perturbed | 0.415 | 0.374 | 0.051 | 0.177 |
| probe_lr | clean | 0.415 | 0.469 | 0.183 | 0.239 |
| probe_lr | perturbed | 0.345 | 0.374 | 0.175 | 0.231 |
| probe_mlp | clean | 0.470 | 0.469 | 0.069 | 0.202 |
| probe_mlp | perturbed | 0.424 | 0.374 | 0.086 | 0.207 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 3562 clean-correct pairs, 1140 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0124 | -0.0273 | 0.587 [0.549, 0.624] | 0.611 | 0.0000 | 0.310 |
| p_min | -0.0239 | -0.0589 | 0.589 [0.553, 0.623] | 0.685 | 0.0000 | 0.326 |
| seq_logprob | -0.2902 | -1.9444 | 0.701 [0.657, 0.744] | 0.754 | 0.0000 | 0.232 |
| neg_entropy | -0.0341 | -0.0731 | 0.600 [0.562, 0.635] | 0.599 | 0.0000 | 0.277 |
| p_gm_platt | -0.0388 | -0.0705 | 0.576 [0.538, 0.613] | 0.606 | 0.0000 | 0.310 |
| seq_platt | -0.0359 | -0.1903 | 0.696 [0.652, 0.739] | 0.751 | 0.0000 | 0.232 |
| seq_len_lr | -0.0408 | -0.2013 | 0.699 [0.655, 0.742] | 0.755 | 0.0000 | 0.222 |
| probe_lr | -0.0621 | -0.2502 | 0.678 [0.641, 0.715] | 0.698 | 0.0000 | 0.185 |
| probe_mlp | -0.0392 | -0.1807 | 0.709 [0.668, 0.747] | 0.689 | 0.0000 | 0.179 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.42, R→W 8.91; flip AUROC from length increase alone 0.645 [0.601, 0.692].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 434 | 127 | 0.585 | 0.354 |
| keyword_carrier | 252 | 25 | 0.813 | 0.120 |
| column_synonym | 207 | 86 | 0.511 | 0.337 |
| column_carrier | 291 | 109 | 0.552 | 0.239 |
| column_attribute | 60 | 21 | 0.621 | 0.143 |
| column_value | 163 | 60 | 0.512 | 0.400 |
| value_synonym | 168 | 96 | 0.570 | 0.271 |
| multitype | 608 | 272 | 0.544 | 0.309 |
| others | 1379 | 344 | 0.594 | 0.328 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.513, 0.652] | [0.633, 0.785] | [0.627, 0.772] | [0.560, 0.713] |
| keyword_carrier | [0.704, 0.914] | [0.712, 0.935] | [0.741, 0.942] | [0.748, 0.947] |
| column_synonym | [0.406, 0.617] | [0.694, 0.877] | [0.680, 0.875] | [0.589, 0.772] |
| column_carrier | [0.472, 0.635] | [0.631, 0.803] | [0.614, 0.790] | [0.597, 0.771] |
| column_attribute | [0.463, 0.789] | [0.331, 0.797] | [0.340, 0.800] | [0.451, 0.854] |
| column_value | [0.385, 0.643] | [0.394, 0.746] | [0.374, 0.729] | [0.449, 0.738] |
| value_synonym | [0.449, 0.695] | [0.457, 0.701] | [0.470, 0.707] | [0.479, 0.729] |
| multitype | [0.483, 0.612] | [0.631, 0.770] | [0.620, 0.761] | [0.598, 0.715] |
| others | [0.541, 0.642] | [0.636, 0.742] | [0.642, 0.748] | [0.605, 0.704] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (2472 clean-correct pairs, 413 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.587 | 0.601 [0.564, 0.638] | 0.582 |
| p_min | 0.589 | 0.521 [0.483, 0.555] | 0.526 |
| seq_logprob | 0.701 | 0.624 [0.587, 0.663] | 0.591 |
| neg_entropy | 0.600 | 0.627 [0.591, 0.663] | 0.636 |
| p_gm_platt | 0.576 | 0.589 [0.551, 0.627] | 0.579 |
| seq_platt | 0.696 | 0.641 [0.603, 0.683] | 0.589 |
| seq_len_lr | 0.699 | 0.642 [0.604, 0.683] | 0.592 |
| probe_lr | 0.678 | 0.630 [0.591, 0.670] | 0.641 |
| probe_mlp | 0.709 | 0.615 [0.572, 0.658] | 0.676 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.527, perturbed 0.626. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.403 | 0.533 | 0.10 (0.10) | 0.021 | 0.095 | 0.013 | 0.412 |
| p_gm | 0.403 | 0.533 | 0.20 (0.20) | 0.059 | 0.200 | 0.032 | 0.393 |
| p_gm | 0.403 | 0.533 | 0.30 (0.30) | 0.122 | 0.298 | 0.076 | 0.447 |
| p_gm | 0.403 | 0.533 | half_base (0.26) | 0.098 | 0.260 | 0.061 | 0.430 |
| p_min | 0.353 | 0.473 | 0.10 (0.10) | 0.001 | 0.000 | 0.000 | 1.000 |
| p_min | 0.353 | 0.473 | 0.20 (0.20) | 0.157 | 0.200 | 0.107 | 0.307 |
| p_min | 0.353 | 0.473 | 0.30 (0.30) | 0.367 | 0.299 | 0.297 | 0.370 |
| p_min | 0.353 | 0.473 | half_base (0.26) | 0.306 | 0.263 | 0.235 | 0.331 |
| seq_logprob | 0.295 | 0.418 | 0.10 (0.10) | 0.003 | 0.000 | 0.001 | 0.222 |
| seq_logprob | 0.295 | 0.418 | 0.20 (0.20) | 0.340 | 0.199 | 0.254 | 0.301 |
| seq_logprob | 0.295 | 0.418 | 0.30 (0.30) | 0.541 | 0.299 | 0.464 | 0.394 |
| seq_logprob | 0.295 | 0.418 | half_base (0.26) | 0.493 | 0.262 | 0.411 | 0.360 |
| neg_entropy | 0.427 | 0.552 | 0.10 (0.10) | 0.015 | 0.067 | 0.007 | 0.321 |
| neg_entropy | 0.427 | 0.552 | 0.20 (0.20) | 0.044 | 0.200 | 0.022 | 0.400 |
| neg_entropy | 0.427 | 0.552 | 0.30 (0.30) | 0.063 | 0.297 | 0.032 | 0.488 |
| neg_entropy | 0.427 | 0.552 | half_base (0.26) | 0.056 | 0.263 | 0.031 | 0.474 |
| p_gm_platt | 0.416 | 0.542 | 0.10 (0.10) | 0.029 | 0.100 | 0.019 | 0.364 |
| p_gm_platt | 0.416 | 0.542 | 0.20 (0.20) | 0.044 | 0.200 | 0.028 | 0.402 |
| p_gm_platt | 0.416 | 0.542 | 0.30 (0.30) | 0.119 | 0.298 | 0.080 | 0.482 |
| p_gm_platt | 0.416 | 0.542 | half_base (0.26) | 0.068 | 0.261 | 0.043 | 0.420 |
| seq_platt | 0.302 | 0.425 | 0.10 (0.10) | 0.002 | 0.000 | 0.000 | 0.667 |
| seq_platt | 0.302 | 0.425 | 0.20 (0.20) | 0.322 | 0.198 | 0.245 | 0.299 |
| seq_platt | 0.302 | 0.425 | 0.30 (0.30) | 0.536 | 0.300 | 0.464 | 0.397 |
| seq_platt | 0.302 | 0.425 | half_base (0.26) | 0.489 | 0.263 | 0.416 | 0.368 |
| seq_len_lr | 0.303 | 0.426 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.303 | 0.426 | 0.20 (0.20) | 0.341 | 0.198 | 0.253 | 0.299 |
| seq_len_lr | 0.303 | 0.426 | 0.30 (0.30) | 0.543 | 0.300 | 0.458 | 0.387 |
| seq_len_lr | 0.303 | 0.426 | half_base (0.26) | 0.483 | 0.264 | 0.399 | 0.350 |
| probe_lr | 0.327 | 0.439 | 0.10 (0.10) | 0.078 | 0.100 | 0.050 | 0.177 |
| probe_lr | 0.327 | 0.439 | 0.20 (0.20) | 0.144 | 0.197 | 0.093 | 0.255 |
| probe_lr | 0.327 | 0.439 | 0.30 (0.30) | 0.420 | 0.299 | 0.330 | 0.397 |
| probe_lr | 0.327 | 0.439 | half_base (0.26) | 0.227 | 0.263 | 0.163 | 0.323 |
| probe_mlp | 0.313 | 0.438 | 0.10 (0.10) | 0.082 | 0.095 | 0.044 | 0.159 |
| probe_mlp | 0.313 | 0.438 | 0.20 (0.20) | 0.225 | 0.200 | 0.174 | 0.318 |
| probe_mlp | 0.313 | 0.438 | 0.30 (0.30) | 0.438 | 0.300 | 0.381 | 0.411 |
| probe_mlp | 0.313 | 0.438 | half_base (0.26) | 0.358 | 0.263 | 0.293 | 0.377 |

Figures: `figures/`.
