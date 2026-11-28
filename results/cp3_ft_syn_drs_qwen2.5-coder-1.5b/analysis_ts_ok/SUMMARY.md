# cp3_ft_syn_drs_qwen2.5-coder-1.5b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 62.7% | 53.8% | 8.9 | 121 | 36 | 6.01e-12 |
| keyword_carrier | 399 | 81.2% | 74.7% | 6.5 | 33 | 7 | 4.23e-05 |
| column_synonym | 563 | 59.3% | 46.5% | 12.8 | 88 | 16 | 3.18e-13 |
| column_carrier | 579 | 64.4% | 51.5% | 13.0 | 114 | 39 | 1.02e-09 |
| column_attribute | 119 | 49.6% | 40.3% | 9.2 | 17 | 6 | 0.0347 |
| column_value | 304 | 73.0% | 40.5% | 32.6 | 103 | 4 | 6.61e-26 |
| value_synonym | 506 | 60.5% | 38.7% | 21.7 | 128 | 18 | 1.24e-21 |
| multitype | 1351 | 62.8% | 44.1% | 18.7 | 307 | 54 | 4.38e-44 |
| others | 2819 | 67.5% | 61.3% | 6.2 | 306 | 132 | 5.35e-17 |
| **pooled** | 7593 | 65.4% | 53.5% | 11.9 | 1217 | 312 | 3.48e-126 |

Pooled drop 95% CI: [9.7, 14.4] pts (1020 distinct clean questions). Identical SQL for both twins in 50.1% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.1%. Execution errors: clean 8.3%, perturbed 9.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.723 [0.686, 0.762] | 0.702 [0.674, 0.729] |
| p_min | 0.748 [0.706, 0.785] | 0.722 [0.695, 0.743] |
| seq_logprob | 0.803 [0.767, 0.833] | 0.780 [0.755, 0.802] |
| neg_entropy | 0.729 [0.693, 0.769] | 0.710 [0.682, 0.738] |
| p_gm_platt | 0.704 [0.665, 0.743] | 0.690 [0.662, 0.717] |
| seq_platt | 0.794 [0.756, 0.826] | 0.774 [0.748, 0.796] |
| seq_len_lr | 0.788 [0.750, 0.823] | 0.768 [0.744, 0.790] |
| probe_lr | 0.707 [0.665, 0.748] | 0.710 [0.682, 0.738] |
| probe_mlp | 0.725 [0.682, 0.758] | 0.725 [0.696, 0.751] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.956 | 0.654 | 0.302 | 0.309 |
| p_gm | perturbed | 0.949 | 0.535 | 0.414 | 0.411 |
| p_gm_platt | clean | 0.723 | 0.654 | 0.081 | 0.207 |
| p_gm_platt | perturbed | 0.687 | 0.535 | 0.152 | 0.245 |
| seq_platt | clean | 0.718 | 0.654 | 0.075 | 0.176 |
| seq_platt | perturbed | 0.686 | 0.535 | 0.154 | 0.222 |
| seq_len_lr | clean | 0.720 | 0.654 | 0.071 | 0.178 |
| seq_len_lr | perturbed | 0.683 | 0.535 | 0.149 | 0.223 |
| probe_lr | clean | 0.671 | 0.654 | 0.193 | 0.240 |
| probe_lr | perturbed | 0.596 | 0.535 | 0.210 | 0.266 |
| probe_mlp | clean | 0.665 | 0.654 | 0.096 | 0.208 |
| probe_mlp | perturbed | 0.620 | 0.535 | 0.154 | 0.232 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 4967 clean-correct pairs, 1217 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0040 | -0.0216 | 0.696 [0.660, 0.733] | 0.701 | 0.0000 | 0.219 |
| p_min | -0.0179 | -0.0838 | 0.631 [0.595, 0.668] | 0.716 | 0.0000 | 0.306 |
| seq_logprob | -0.0987 | -0.5894 | 0.672 [0.635, 0.714] | 0.751 | 0.0000 | 0.254 |
| neg_entropy | -0.0102 | -0.0481 | 0.706 [0.671, 0.741] | 0.696 | 0.0000 | 0.194 |
| p_gm_platt | -0.0241 | -0.1124 | 0.696 [0.658, 0.734] | 0.701 | 0.0000 | 0.219 |
| seq_platt | -0.0174 | -0.1014 | 0.671 [0.633, 0.712] | 0.749 | 0.0000 | 0.254 |
| seq_len_lr | -0.0191 | -0.1139 | 0.685 [0.648, 0.723] | 0.746 | 0.0000 | 0.242 |
| probe_lr | -0.0572 | -0.1960 | 0.680 [0.645, 0.713] | 0.704 | 0.0000 | 0.186 |
| probe_mlp | -0.0342 | -0.1174 | 0.662 [0.623, 0.701] | 0.705 | 0.0000 | 0.211 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.18, R→W -0.57; flip AUROC from length increase alone 0.464 [0.420, 0.511].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 598 | 121 | 0.675 | 0.264 |
| keyword_carrier | 324 | 33 | 0.719 | 0.212 |
| column_synonym | 334 | 88 | 0.774 | 0.102 |
| column_carrier | 373 | 114 | 0.648 | 0.175 |
| column_attribute | 59 | 17 | 0.475 | 0.529 |
| column_value | 222 | 103 | 0.763 | 0.146 |
| value_synonym | 306 | 128 | 0.642 | 0.281 |
| multitype | 849 | 307 | 0.652 | 0.231 |
| others | 1902 | 306 | 0.714 | 0.222 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.582, 0.767] | [0.510, 0.704] | [0.531, 0.720] | [0.520, 0.669] |
| keyword_carrier | [0.584, 0.841] | [0.642, 0.896] | [0.658, 0.914] | [0.728, 0.903] |
| column_synonym | [0.694, 0.851] | [0.655, 0.835] | [0.669, 0.846] | [0.572, 0.734] |
| column_carrier | [0.575, 0.717] | [0.559, 0.728] | [0.599, 0.747] | [0.519, 0.677] |
| column_attribute | [0.215, 0.750] | [0.178, 0.725] | [0.192, 0.734] | [0.598, 0.936] |
| column_value | [0.650, 0.867] | [0.460, 0.747] | [0.496, 0.775] | [0.525, 0.791] |
| value_synonym | [0.552, 0.732] | [0.569, 0.741] | [0.569, 0.737] | [0.553, 0.757] |
| multitype | [0.601, 0.698] | [0.586, 0.689] | [0.603, 0.700] | [0.577, 0.679] |
| others | [0.669, 0.757] | [0.652, 0.753] | [0.662, 0.760] | [0.645, 0.738] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4187 clean-correct pairs, 558 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.696 | 0.696 [0.660, 0.733] | 0.677 |
| p_min | 0.631 | 0.646 [0.610, 0.683] | 0.603 |
| seq_logprob | 0.672 | 0.705 [0.666, 0.744] | 0.683 |
| neg_entropy | 0.706 | 0.706 [0.671, 0.741] | 0.680 |
| p_gm_platt | 0.696 | 0.696 [0.658, 0.734] | 0.675 |
| seq_platt | 0.671 | 0.698 [0.659, 0.737] | 0.682 |
| seq_len_lr | 0.685 | 0.699 [0.659, 0.737] | 0.682 |
| probe_lr | 0.680 | 0.695 [0.660, 0.728] | 0.672 |
| probe_mlp | 0.662 | 0.687 [0.647, 0.722] | 0.673 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.332, perturbed 0.465. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.175 | 0.289 | 0.10 (0.10) | 0.328 | 0.099 | 0.255 | 0.189 |
| p_gm | 0.175 | 0.289 | 0.20 (0.20) | 0.530 | 0.200 | 0.445 | 0.300 |
| p_gm | 0.175 | 0.289 | 0.30 (0.30) | 0.865 | 0.299 | 0.795 | 0.416 |
| p_gm | 0.175 | 0.289 | half_base (0.17) | 0.434 | 0.165 | 0.353 | 0.252 |
| p_min | 0.161 | 0.280 | 0.10 (0.10) | 0.326 | 0.099 | 0.262 | 0.195 |
| p_min | 0.161 | 0.280 | 0.20 (0.20) | 0.575 | 0.199 | 0.509 | 0.311 |
| p_min | 0.161 | 0.280 | 0.30 (0.30) | 0.924 | 0.299 | 0.894 | 0.433 |
| p_min | 0.161 | 0.280 | half_base (0.17) | 0.467 | 0.166 | 0.394 | 0.266 |
| seq_logprob | 0.142 | 0.250 | 0.10 (0.10) | 0.432 | 0.100 | 0.352 | 0.196 |
| seq_logprob | 0.142 | 0.250 | 0.20 (0.20) | 0.665 | 0.199 | 0.612 | 0.311 |
| seq_logprob | 0.142 | 0.250 | 0.30 (0.30) | 0.941 | 0.300 | 0.913 | 0.422 |
| seq_logprob | 0.142 | 0.250 | half_base (0.17) | 0.578 | 0.166 | 0.517 | 0.272 |
| neg_entropy | 0.176 | 0.288 | 0.10 (0.10) | 0.277 | 0.099 | 0.213 | 0.175 |
| neg_entropy | 0.176 | 0.288 | 0.20 (0.20) | 0.529 | 0.200 | 0.426 | 0.290 |
| neg_entropy | 0.176 | 0.288 | 0.30 (0.30) | 0.909 | 0.300 | 0.856 | 0.422 |
| neg_entropy | 0.176 | 0.288 | half_base (0.17) | 0.427 | 0.165 | 0.336 | 0.251 |
| p_gm_platt | 0.181 | 0.294 | 0.10 (0.10) | 0.308 | 0.099 | 0.237 | 0.186 |
| p_gm_platt | 0.181 | 0.294 | 0.20 (0.20) | 0.496 | 0.200 | 0.421 | 0.292 |
| p_gm_platt | 0.181 | 0.294 | 0.30 (0.30) | 0.824 | 0.300 | 0.761 | 0.415 |
| p_gm_platt | 0.181 | 0.294 | half_base (0.17) | 0.427 | 0.165 | 0.348 | 0.256 |
| seq_platt | 0.149 | 0.258 | 0.10 (0.10) | 0.433 | 0.100 | 0.355 | 0.206 |
| seq_platt | 0.149 | 0.258 | 0.20 (0.20) | 0.655 | 0.199 | 0.593 | 0.306 |
| seq_platt | 0.149 | 0.258 | 0.30 (0.30) | 0.941 | 0.300 | 0.915 | 0.424 |
| seq_platt | 0.149 | 0.258 | half_base (0.17) | 0.551 | 0.165 | 0.490 | 0.266 |
| seq_len_lr | 0.153 | 0.263 | 0.10 (0.10) | 0.385 | 0.099 | 0.318 | 0.200 |
| seq_len_lr | 0.153 | 0.263 | 0.20 (0.20) | 0.610 | 0.199 | 0.538 | 0.292 |
| seq_len_lr | 0.153 | 0.263 | 0.30 (0.30) | 0.942 | 0.300 | 0.911 | 0.422 |
| seq_len_lr | 0.153 | 0.263 | half_base (0.17) | 0.533 | 0.165 | 0.460 | 0.264 |
| probe_lr | 0.190 | 0.301 | 0.10 (0.10) | 0.168 | 0.099 | 0.113 | 0.141 |
| probe_lr | 0.190 | 0.301 | 0.20 (0.20) | 0.501 | 0.200 | 0.398 | 0.288 |
| probe_lr | 0.190 | 0.301 | 0.30 (0.30) | 0.903 | 0.300 | 0.817 | 0.401 |
| probe_lr | 0.190 | 0.301 | half_base (0.17) | 0.349 | 0.166 | 0.270 | 0.241 |
| probe_mlp | 0.172 | 0.285 | 0.10 (0.10) | 0.247 | 0.099 | 0.182 | 0.176 |
| probe_mlp | 0.172 | 0.285 | 0.20 (0.20) | 0.633 | 0.200 | 0.547 | 0.302 |
| probe_mlp | 0.172 | 0.285 | 0.30 (0.30) | 0.860 | 0.300 | 0.818 | 0.426 |
| probe_mlp | 0.172 | 0.285 | half_base (0.17) | 0.521 | 0.166 | 0.445 | 0.265 |

Figures: `figures/`.
