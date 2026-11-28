# cp2_e1_qwen2.5-coder-7b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-7B-Instruct` (rev `c03e6d35`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 66.5% | 56.6% | 10.0 | 127 | 32 | 1.35e-14 |
| keyword_carrier | 399 | 77.9% | 73.4% | 4.5 | 31 | 13 | 0.00956 |
| column_synonym | 563 | 64.3% | 46.9% | 17.4 | 115 | 17 | 4.62e-19 |
| column_carrier | 579 | 76.2% | 59.1% | 17.1 | 112 | 13 | 8.12e-21 |
| column_attribute | 119 | 69.7% | 62.2% | 7.6 | 24 | 15 | 0.2 |
| column_value | 304 | 76.6% | 43.4% | 33.2 | 105 | 4 | 1.78e-26 |
| value_synonym | 506 | 68.0% | 44.3% | 23.7 | 128 | 8 | 5.76e-29 |
| multitype | 1351 | 71.9% | 51.0% | 20.9 | 331 | 49 | 1.58e-52 |
| others | 2819 | 71.1% | 63.5% | 7.6 | 297 | 82 | 1.02e-29 |
| **pooled** | 7593 | 70.9% | 57.3% | 13.7 | 1270 | 233 | 8.69e-173 |

Pooled drop 95% CI: [11.0, 15.9] pts (1020 distinct clean questions). Identical SQL for both twins in 49.4% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.0%. Execution errors: clean 3.9%, perturbed 3.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.699 [0.657, 0.738] | 0.641 [0.615, 0.670] |
| p_min | 0.707 [0.666, 0.741] | 0.672 [0.644, 0.699] |
| seq_logprob | 0.809 [0.773, 0.841] | 0.758 [0.732, 0.784] |
| neg_entropy | 0.707 [0.663, 0.747] | 0.659 [0.634, 0.687] |
| p_gm_platt | 0.679 [0.635, 0.719] | 0.630 [0.603, 0.659] |
| seq_platt | 0.797 [0.759, 0.831] | 0.750 [0.722, 0.776] |
| seq_len_lr | 0.806 [0.769, 0.839] | 0.759 [0.731, 0.785] |
| probe_lr | 0.813 [0.779, 0.843] | 0.752 [0.727, 0.776] |
| probe_mlp | 0.794 [0.754, 0.826] | 0.753 [0.725, 0.778] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.961 | 0.709 | 0.252 | 0.263 |
| p_gm | perturbed | 0.955 | 0.573 | 0.383 | 0.385 |
| p_gm_platt | clean | 0.796 | 0.709 | 0.091 | 0.199 |
| p_gm_platt | perturbed | 0.778 | 0.573 | 0.205 | 0.274 |
| seq_platt | clean | 0.780 | 0.709 | 0.074 | 0.164 |
| seq_platt | perturbed | 0.751 | 0.573 | 0.179 | 0.233 |
| seq_len_lr | clean | 0.781 | 0.709 | 0.073 | 0.161 |
| seq_len_lr | perturbed | 0.759 | 0.573 | 0.186 | 0.231 |
| probe_lr | clean | 0.801 | 0.709 | 0.135 | 0.175 |
| probe_lr | perturbed | 0.728 | 0.573 | 0.216 | 0.256 |
| probe_mlp | clean | 0.752 | 0.709 | 0.068 | 0.165 |
| probe_mlp | perturbed | 0.703 | 0.573 | 0.138 | 0.223 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5384 clean-correct pairs, 1270 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0045 | -0.0171 | 0.640 [0.602, 0.677] | 0.641 | 0.0000 | 0.269 |
| p_min | -0.0274 | -0.0821 | 0.596 [0.560, 0.634] | 0.658 | 0.0000 | 0.313 |
| seq_logprob | -0.1007 | -0.6776 | 0.681 [0.643, 0.718] | 0.714 | 0.0000 | 0.248 |
| neg_entropy | -0.0103 | -0.0366 | 0.661 [0.622, 0.699] | 0.660 | 0.0000 | 0.243 |
| p_gm_platt | -0.0159 | -0.0554 | 0.637 [0.600, 0.676] | 0.638 | 0.0000 | 0.269 |
| seq_platt | -0.0120 | -0.1129 | 0.680 [0.642, 0.718] | 0.708 | 0.0000 | 0.248 |
| seq_len_lr | -0.0081 | -0.0947 | 0.673 [0.636, 0.712] | 0.704 | 0.0000 | 0.260 |
| probe_lr | -0.0389 | -0.2282 | 0.710 [0.679, 0.740] | 0.714 | 0.0000 | 0.170 |
| probe_mlp | -0.0375 | -0.1269 | 0.666 [0.627, 0.704] | 0.722 | 0.0000 | 0.204 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.37, R→W 3.84; flip AUROC from length increase alone 0.588 [0.545, 0.636].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 634 | 127 | 0.645 | 0.252 |
| keyword_carrier | 311 | 31 | 0.687 | 0.226 |
| column_synonym | 362 | 115 | 0.568 | 0.270 |
| column_carrier | 441 | 112 | 0.622 | 0.268 |
| column_attribute | 83 | 24 | 0.639 | 0.167 |
| column_value | 233 | 105 | 0.541 | 0.390 |
| value_synonym | 344 | 128 | 0.626 | 0.266 |
| multitype | 971 | 331 | 0.658 | 0.221 |
| others | 2005 | 297 | 0.657 | 0.300 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.574, 0.715] | [0.600, 0.744] | [0.603, 0.753] | [0.716, 0.822] |
| keyword_carrier | [0.551, 0.800] | [0.781, 0.921] | [0.660, 0.933] | [0.474, 0.805] |
| column_synonym | [0.489, 0.646] | [0.614, 0.755] | [0.634, 0.772] | [0.604, 0.753] |
| column_carrier | [0.542, 0.705] | [0.597, 0.760] | [0.571, 0.741] | [0.602, 0.753] |
| column_attribute | [0.473, 0.814] | [0.520, 0.861] | [0.571, 0.881] | [0.495, 0.786] |
| column_value | [0.409, 0.681] | [0.433, 0.691] | [0.392, 0.672] | [0.546, 0.751] |
| value_synonym | [0.538, 0.717] | [0.527, 0.706] | [0.520, 0.698] | [0.482, 0.709] |
| multitype | [0.603, 0.717] | [0.633, 0.748] | [0.619, 0.739] | [0.618, 0.719] |
| others | [0.611, 0.703] | [0.649, 0.750] | [0.646, 0.750] | [0.682, 0.779] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4081 clean-correct pairs, 509 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.640 | 0.627 [0.588, 0.665] | 0.606 |
| p_min | 0.596 | 0.562 [0.525, 0.602] | 0.547 |
| seq_logprob | 0.681 | 0.666 [0.629, 0.705] | 0.613 |
| neg_entropy | 0.661 | 0.649 [0.610, 0.687] | 0.633 |
| p_gm_platt | 0.637 | 0.620 [0.581, 0.659] | 0.608 |
| seq_platt | 0.680 | 0.659 [0.623, 0.700] | 0.605 |
| seq_len_lr | 0.673 | 0.645 [0.608, 0.687] | 0.599 |
| probe_lr | 0.710 | 0.670 [0.639, 0.704] | 0.704 |
| probe_mlp | 0.666 | 0.625 [0.587, 0.661] | 0.623 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.288, perturbed 0.427. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.174 | 0.303 | 0.10 (0.10) | 0.227 | 0.099 | 0.182 | 0.203 |
| p_gm | 0.174 | 0.303 | 0.20 (0.20) | 0.569 | 0.200 | 0.495 | 0.327 |
| p_gm | 0.174 | 0.303 | 0.30 (0.30) | 1.000 | 0.288 | 1.000 | 0.427 |
| p_gm | 0.174 | 0.303 | half_base (0.14) | 0.331 | 0.142 | 0.274 | 0.232 |
| p_min | 0.154 | 0.289 | 0.10 (0.10) | 0.343 | 0.100 | 0.291 | 0.211 |
| p_min | 0.154 | 0.289 | 0.20 (0.20) | 0.625 | 0.199 | 0.561 | 0.327 |
| p_min | 0.154 | 0.289 | 0.30 (0.30) | 1.000 | 0.288 | 0.998 | 0.427 |
| p_min | 0.154 | 0.289 | half_base (0.14) | 0.473 | 0.143 | 0.400 | 0.260 |
| seq_logprob | 0.122 | 0.251 | 0.10 (0.10) | 0.486 | 0.099 | 0.411 | 0.213 |
| seq_logprob | 0.122 | 0.251 | 0.20 (0.20) | 0.773 | 0.199 | 0.692 | 0.304 |
| seq_logprob | 0.122 | 0.251 | 0.30 (0.30) | 1.000 | 0.288 | 1.000 | 0.427 |
| seq_logprob | 0.122 | 0.251 | half_base (0.14) | 0.614 | 0.144 | 0.530 | 0.245 |
| neg_entropy | 0.175 | 0.296 | 0.10 (0.10) | 0.184 | 0.096 | 0.140 | 0.189 |
| neg_entropy | 0.175 | 0.296 | 0.20 (0.20) | 0.583 | 0.200 | 0.491 | 0.307 |
| neg_entropy | 0.175 | 0.296 | 0.30 (0.30) | 1.000 | 0.288 | 0.994 | 0.425 |
| neg_entropy | 0.175 | 0.296 | half_base (0.14) | 0.302 | 0.143 | 0.237 | 0.225 |
| p_gm_platt | 0.184 | 0.311 | 0.10 (0.10) | 0.158 | 0.099 | 0.135 | 0.204 |
| p_gm_platt | 0.184 | 0.311 | 0.20 (0.20) | 0.529 | 0.200 | 0.457 | 0.317 |
| p_gm_platt | 0.184 | 0.311 | 0.30 (0.30) | 1.000 | 0.288 | 1.000 | 0.427 |
| p_gm_platt | 0.184 | 0.311 | half_base (0.14) | 0.276 | 0.142 | 0.226 | 0.233 |
| seq_platt | 0.133 | 0.261 | 0.10 (0.10) | 0.431 | 0.100 | 0.354 | 0.208 |
| seq_platt | 0.133 | 0.261 | 0.20 (0.20) | 0.779 | 0.200 | 0.701 | 0.308 |
| seq_platt | 0.133 | 0.261 | 0.30 (0.30) | 1.000 | 0.288 | 1.000 | 0.427 |
| seq_platt | 0.133 | 0.261 | half_base (0.14) | 0.634 | 0.144 | 0.554 | 0.257 |
| seq_len_lr | 0.121 | 0.258 | 0.10 (0.10) | 0.522 | 0.100 | 0.461 | 0.224 |
| seq_len_lr | 0.121 | 0.258 | 0.20 (0.20) | 0.786 | 0.200 | 0.727 | 0.314 |
| seq_len_lr | 0.121 | 0.258 | 0.30 (0.30) | 1.000 | 0.288 | 1.000 | 0.427 |
| seq_len_lr | 0.121 | 0.258 | half_base (0.14) | 0.620 | 0.144 | 0.550 | 0.252 |
| probe_lr | 0.128 | 0.241 | 0.10 (0.10) | 0.423 | 0.100 | 0.302 | 0.170 |
| probe_lr | 0.128 | 0.241 | 0.20 (0.20) | 0.784 | 0.200 | 0.699 | 0.313 |
| probe_lr | 0.128 | 0.241 | 0.30 (0.30) | 1.000 | 0.288 | 0.997 | 0.427 |
| probe_lr | 0.128 | 0.241 | half_base (0.14) | 0.595 | 0.143 | 0.472 | 0.249 |
| probe_mlp | 0.121 | 0.235 | 0.10 (0.10) | 0.464 | 0.099 | 0.369 | 0.191 |
| probe_mlp | 0.121 | 0.235 | 0.20 (0.20) | 0.784 | 0.200 | 0.706 | 0.324 |
| probe_mlp | 0.121 | 0.235 | 0.30 (0.30) | 1.000 | 0.288 | 0.998 | 0.427 |
| probe_mlp | 0.121 | 0.235 | half_base (0.14) | 0.614 | 0.144 | 0.517 | 0.246 |

Figures: `figures/`.
