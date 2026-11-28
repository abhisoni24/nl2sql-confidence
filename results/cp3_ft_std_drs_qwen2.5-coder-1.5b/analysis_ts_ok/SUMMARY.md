# cp3_ft_std_drs_qwen2.5-coder-1.5b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 64.1% | 55.1% | 9.0 | 120 | 34 | 1.9e-12 |
| keyword_carrier | 399 | 76.9% | 74.2% | 2.8 | 22 | 11 | 0.0801 |
| column_synonym | 563 | 60.2% | 45.6% | 14.6 | 97 | 15 | 7.12e-16 |
| column_carrier | 579 | 70.8% | 53.7% | 17.1 | 118 | 19 | 1.2e-18 |
| column_attribute | 119 | 56.3% | 37.8% | 18.5 | 25 | 3 | 2.74e-05 |
| column_value | 304 | 70.1% | 42.4% | 27.6 | 97 | 13 | 4.7e-17 |
| value_synonym | 506 | 57.5% | 38.7% | 18.8 | 112 | 17 | 2.45e-18 |
| multitype | 1351 | 63.6% | 44.1% | 19.5 | 305 | 42 | 2.14e-50 |
| others | 2819 | 68.7% | 62.0% | 6.7 | 291 | 101 | 1.91e-22 |
| **pooled** | 7593 | 66.3% | 54.0% | 12.3 | 1187 | 255 | 8.86e-144 |

Pooled drop 95% CI: [10.0, 14.4] pts (1020 distinct clean questions). Identical SQL for both twins in 51.2% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.1%. Execution errors: clean 8.8%, perturbed 9.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.703 [0.663, 0.744] | 0.689 [0.661, 0.716] |
| p_min | 0.736 [0.696, 0.776] | 0.710 [0.685, 0.734] |
| seq_logprob | 0.810 [0.774, 0.844] | 0.782 [0.757, 0.803] |
| neg_entropy | 0.727 [0.689, 0.767] | 0.713 [0.685, 0.740] |
| p_gm_platt | 0.677 [0.636, 0.716] | 0.671 [0.642, 0.699] |
| seq_platt | 0.795 [0.757, 0.831] | 0.769 [0.744, 0.792] |
| seq_len_lr | 0.788 [0.749, 0.823] | 0.765 [0.740, 0.788] |
| probe_lr | 0.780 [0.741, 0.814] | 0.741 [0.712, 0.768] |
| probe_mlp | 0.771 [0.732, 0.802] | 0.746 [0.716, 0.772] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.955 | 0.663 | 0.292 | 0.301 |
| p_gm | perturbed | 0.948 | 0.540 | 0.408 | 0.406 |
| p_gm_platt | clean | 0.748 | 0.663 | 0.108 | 0.213 |
| p_gm_platt | perturbed | 0.712 | 0.540 | 0.174 | 0.258 |
| seq_platt | clean | 0.738 | 0.663 | 0.084 | 0.173 |
| seq_platt | perturbed | 0.700 | 0.540 | 0.160 | 0.226 |
| seq_len_lr | clean | 0.741 | 0.663 | 0.083 | 0.176 |
| seq_len_lr | perturbed | 0.700 | 0.540 | 0.161 | 0.227 |
| probe_lr | clean | 0.685 | 0.663 | 0.148 | 0.201 |
| probe_lr | perturbed | 0.609 | 0.540 | 0.186 | 0.246 |
| probe_mlp | clean | 0.712 | 0.663 | 0.095 | 0.192 |
| probe_mlp | perturbed | 0.667 | 0.540 | 0.164 | 0.232 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5034 clean-correct pairs, 1187 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0047 | -0.0230 | 0.712 [0.676, 0.749] | 0.697 | 0.0000 | 0.196 |
| p_min | -0.0163 | -0.0968 | 0.664 [0.630, 0.698] | 0.694 | 0.0000 | 0.273 |
| seq_logprob | -0.0951 | -0.6702 | 0.705 [0.664, 0.747] | 0.742 | 0.0000 | 0.222 |
| neg_entropy | -0.0116 | -0.0500 | 0.721 [0.687, 0.760] | 0.710 | 0.0000 | 0.165 |
| p_gm_platt | -0.0236 | -0.1125 | 0.714 [0.677, 0.751] | 0.695 | 0.0000 | 0.196 |
| seq_platt | -0.0165 | -0.1218 | 0.704 [0.663, 0.748] | 0.732 | 0.0000 | 0.222 |
| seq_len_lr | -0.0173 | -0.1284 | 0.710 [0.670, 0.753] | 0.731 | 0.0000 | 0.211 |
| probe_lr | -0.0535 | -0.2255 | 0.707 [0.673, 0.740] | 0.707 | 0.0000 | 0.167 |
| probe_mlp | -0.0312 | -0.1369 | 0.687 [0.649, 0.724] | 0.724 | 0.0000 | 0.210 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.09, R→W 0.00; flip AUROC from length increase alone 0.477 [0.432, 0.522].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 611 | 120 | 0.716 | 0.208 |
| keyword_carrier | 307 | 22 | 0.828 | 0.091 |
| column_synonym | 339 | 97 | 0.716 | 0.113 |
| column_carrier | 410 | 118 | 0.624 | 0.229 |
| column_attribute | 67 | 25 | 0.558 | 0.240 |
| column_value | 213 | 97 | 0.757 | 0.093 |
| value_synonym | 291 | 112 | 0.708 | 0.214 |
| multitype | 859 | 305 | 0.685 | 0.177 |
| others | 1937 | 291 | 0.704 | 0.258 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.641, 0.781] | [0.604, 0.762] | [0.612, 0.764] | [0.623, 0.751] |
| keyword_carrier | [0.673, 0.942] | [0.658, 0.911] | [0.672, 0.934] | [0.480, 0.843] |
| column_synonym | [0.637, 0.789] | [0.666, 0.816] | [0.674, 0.818] | [0.624, 0.769] |
| column_carrier | [0.553, 0.699] | [0.538, 0.707] | [0.559, 0.725] | [0.601, 0.751] |
| column_attribute | [0.334, 0.748] | [0.242, 0.632] | [0.255, 0.618] | [0.498, 0.851] |
| column_value | [0.646, 0.851] | [0.544, 0.779] | [0.550, 0.792] | [0.562, 0.753] |
| value_synonym | [0.621, 0.791] | [0.677, 0.832] | [0.673, 0.824] | [0.567, 0.756] |
| multitype | [0.627, 0.738] | [0.613, 0.742] | [0.619, 0.745] | [0.602, 0.710] |
| others | [0.654, 0.748] | [0.668, 0.758] | [0.671, 0.762] | [0.648, 0.742] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4316 clean-correct pairs, 548 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.712 | 0.713 [0.677, 0.750] | 0.709 |
| p_min | 0.664 | 0.665 [0.629, 0.698] | 0.660 |
| seq_logprob | 0.705 | 0.737 [0.702, 0.775] | 0.711 |
| neg_entropy | 0.721 | 0.722 [0.688, 0.761] | 0.726 |
| p_gm_platt | 0.714 | 0.715 [0.678, 0.751] | 0.706 |
| seq_platt | 0.704 | 0.732 [0.697, 0.769] | 0.710 |
| seq_len_lr | 0.710 | 0.732 [0.696, 0.770] | 0.710 |
| probe_lr | 0.707 | 0.712 [0.676, 0.745] | 0.697 |
| probe_mlp | 0.687 | 0.705 [0.667, 0.740] | 0.650 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.319, perturbed 0.460. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.175 | 0.294 | 0.10 (0.10) | 0.246 | 0.100 | 0.176 | 0.160 |
| p_gm | 0.175 | 0.294 | 0.20 (0.20) | 0.565 | 0.200 | 0.480 | 0.318 |
| p_gm | 0.175 | 0.294 | 0.30 (0.30) | 0.961 | 0.300 | 0.930 | 0.443 |
| p_gm | 0.175 | 0.294 | half_base (0.16) | 0.383 | 0.159 | 0.307 | 0.256 |
| p_min | 0.161 | 0.287 | 0.10 (0.10) | 0.325 | 0.100 | 0.260 | 0.222 |
| p_min | 0.161 | 0.287 | 0.20 (0.20) | 0.561 | 0.199 | 0.495 | 0.319 |
| p_min | 0.161 | 0.287 | 0.30 (0.30) | 0.952 | 0.300 | 0.917 | 0.430 |
| p_min | 0.161 | 0.287 | half_base (0.16) | 0.482 | 0.159 | 0.404 | 0.287 |
| seq_logprob | 0.130 | 0.245 | 0.10 (0.10) | 0.446 | 0.099 | 0.381 | 0.207 |
| seq_logprob | 0.130 | 0.245 | 0.20 (0.20) | 0.738 | 0.199 | 0.673 | 0.328 |
| seq_logprob | 0.130 | 0.245 | 0.30 (0.30) | 0.962 | 0.300 | 0.931 | 0.426 |
| seq_logprob | 0.130 | 0.245 | half_base (0.16) | 0.599 | 0.159 | 0.539 | 0.283 |
| neg_entropy | 0.168 | 0.284 | 0.10 (0.10) | 0.257 | 0.099 | 0.189 | 0.167 |
| neg_entropy | 0.168 | 0.284 | 0.20 (0.20) | 0.569 | 0.200 | 0.474 | 0.298 |
| neg_entropy | 0.168 | 0.284 | 0.30 (0.30) | 0.966 | 0.299 | 0.936 | 0.439 |
| neg_entropy | 0.168 | 0.284 | half_base (0.16) | 0.426 | 0.159 | 0.338 | 0.246 |
| p_gm_platt | 0.185 | 0.301 | 0.10 (0.10) | 0.251 | 0.098 | 0.176 | 0.164 |
| p_gm_platt | 0.185 | 0.301 | 0.20 (0.20) | 0.458 | 0.199 | 0.383 | 0.293 |
| p_gm_platt | 0.185 | 0.301 | 0.30 (0.30) | 0.919 | 0.300 | 0.881 | 0.443 |
| p_gm_platt | 0.185 | 0.301 | half_base (0.16) | 0.371 | 0.159 | 0.297 | 0.258 |
| seq_platt | 0.141 | 0.256 | 0.10 (0.10) | 0.365 | 0.099 | 0.292 | 0.180 |
| seq_platt | 0.141 | 0.256 | 0.20 (0.20) | 0.708 | 0.199 | 0.650 | 0.324 |
| seq_platt | 0.141 | 0.256 | 0.30 (0.30) | 0.962 | 0.300 | 0.925 | 0.424 |
| seq_platt | 0.141 | 0.256 | half_base (0.16) | 0.588 | 0.158 | 0.524 | 0.283 |
| seq_len_lr | 0.147 | 0.260 | 0.10 (0.10) | 0.288 | 0.099 | 0.227 | 0.150 |
| seq_len_lr | 0.147 | 0.260 | 0.20 (0.20) | 0.682 | 0.200 | 0.611 | 0.315 |
| seq_len_lr | 0.147 | 0.260 | 0.30 (0.30) | 0.962 | 0.300 | 0.921 | 0.424 |
| seq_len_lr | 0.147 | 0.260 | half_base (0.16) | 0.575 | 0.159 | 0.500 | 0.271 |
| probe_lr | 0.138 | 0.271 | 0.10 (0.10) | 0.396 | 0.099 | 0.292 | 0.199 |
| probe_lr | 0.138 | 0.271 | 0.20 (0.20) | 0.697 | 0.200 | 0.591 | 0.320 |
| probe_lr | 0.138 | 0.271 | 0.30 (0.30) | 0.962 | 0.300 | 0.924 | 0.430 |
| probe_lr | 0.138 | 0.271 | half_base (0.16) | 0.539 | 0.158 | 0.416 | 0.261 |
| probe_mlp | 0.145 | 0.265 | 0.10 (0.10) | 0.422 | 0.100 | 0.331 | 0.185 |
| probe_mlp | 0.145 | 0.265 | 0.20 (0.20) | 0.672 | 0.200 | 0.567 | 0.305 |
| probe_mlp | 0.145 | 0.265 | 0.30 (0.30) | 0.939 | 0.300 | 0.897 | 0.430 |
| probe_mlp | 0.145 | 0.265 | half_base (0.16) | 0.577 | 0.158 | 0.478 | 0.266 |

Figures: `figures/`.
