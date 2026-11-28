# cp2_e1_qwen2.5-coder-14b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-14B-Instruct` (rev `aedcc2d4`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 77.1% | 66.6% | 10.5 | 118 | 18 | 3.29e-19 |
| keyword_carrier | 399 | 87.2% | 83.5% | 3.8 | 19 | 4 | 0.0026 |
| column_synonym | 563 | 78.7% | 60.9% | 17.8 | 113 | 13 | 4.52e-21 |
| column_carrier | 579 | 85.1% | 73.2% | 11.9 | 80 | 11 | 4.41e-14 |
| column_attribute | 119 | 89.9% | 63.0% | 26.9 | 32 | 0 | 4.66e-10 |
| column_value | 304 | 85.9% | 65.1% | 20.7 | 69 | 6 | 1.16e-14 |
| value_synonym | 506 | 76.3% | 53.4% | 22.9 | 129 | 13 | 3.46e-25 |
| multitype | 1351 | 81.3% | 60.0% | 21.3 | 305 | 17 | 1.95e-69 |
| others | 2819 | 81.8% | 75.8% | 6.1 | 242 | 71 | 5.5e-23 |
| **pooled** | 7593 | 81.4% | 68.8% | 12.6 | 1107 | 153 | 8.75e-179 |

Pooled drop 95% CI: [10.7, 14.6] pts (1020 distinct clean questions). Identical SQL for both twins in 52.8% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.0%. Execution errors: clean 0.4%, perturbed 0.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.625 [0.572, 0.679] | 0.635 [0.602, 0.667] |
| p_min | 0.647 [0.593, 0.700] | 0.641 [0.609, 0.673] |
| seq_logprob | 0.719 [0.664, 0.769] | 0.701 [0.665, 0.732] |
| neg_entropy | 0.651 [0.596, 0.707] | 0.659 [0.627, 0.689] |
| p_gm_platt | 0.602 [0.550, 0.651] | 0.619 [0.587, 0.650] |
| seq_platt | 0.712 [0.655, 0.762] | 0.695 [0.660, 0.727] |
| seq_len_lr | 0.712 [0.659, 0.763] | 0.683 [0.646, 0.715] |
| probe_lr | 0.772 [0.730, 0.813] | 0.731 [0.705, 0.759] |
| probe_mlp | 0.739 [0.696, 0.777] | 0.712 [0.683, 0.740] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.963 | 0.814 | 0.149 | 0.171 |
| p_gm | perturbed | 0.959 | 0.688 | 0.270 | 0.283 |
| p_gm_platt | clean | 0.816 | 0.814 | 0.015 | 0.148 |
| p_gm_platt | perturbed | 0.806 | 0.688 | 0.118 | 0.221 |
| seq_platt | clean | 0.814 | 0.814 | 0.030 | 0.139 |
| seq_platt | perturbed | 0.799 | 0.688 | 0.112 | 0.204 |
| seq_len_lr | clean | 0.815 | 0.814 | 0.032 | 0.139 |
| seq_len_lr | perturbed | 0.805 | 0.688 | 0.117 | 0.208 |
| probe_lr | clean | 0.831 | 0.814 | 0.123 | 0.149 |
| probe_lr | perturbed | 0.771 | 0.688 | 0.179 | 0.223 |
| probe_mlp | clean | 0.854 | 0.814 | 0.088 | 0.143 |
| probe_mlp | perturbed | 0.807 | 0.688 | 0.144 | 0.213 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 6179 clean-correct pairs, 1107 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0031 | -0.0147 | 0.614 [0.569, 0.662] | 0.665 | 0.0000 | 0.346 |
| p_min | -0.0115 | -0.0432 | 0.543 [0.500, 0.587] | 0.630 | 0.0000 | 0.413 |
| seq_logprob | -0.0623 | -0.4616 | 0.635 [0.591, 0.680] | 0.673 | 0.0000 | 0.333 |
| neg_entropy | -0.0083 | -0.0329 | 0.635 [0.590, 0.681] | 0.683 | 0.0000 | 0.300 |
| p_gm_platt | -0.0082 | -0.0290 | 0.597 [0.551, 0.644] | 0.656 | 0.0000 | 0.346 |
| seq_platt | -0.0059 | -0.0633 | 0.637 [0.594, 0.680] | 0.668 | 0.0000 | 0.333 |
| seq_len_lr | -0.0037 | -0.0429 | 0.620 [0.578, 0.662] | 0.631 | 0.0000 | 0.350 |
| probe_lr | -0.0377 | -0.1848 | 0.715 [0.678, 0.750] | 0.710 | 0.0000 | 0.173 |
| probe_mlp | -0.0326 | -0.1255 | 0.690 [0.649, 0.729] | 0.692 | 0.0000 | 0.193 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.12, R→W 1.22; flip AUROC from length increase alone 0.547 [0.501, 0.589].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 735 | 118 | 0.679 | 0.271 |
| keyword_carrier | 348 | 19 | 0.694 | 0.263 |
| column_synonym | 443 | 113 | 0.588 | 0.310 |
| column_carrier | 493 | 80 | 0.631 | 0.388 |
| column_attribute | 107 | 32 | 0.583 | 0.344 |
| column_value | 261 | 69 | 0.547 | 0.464 |
| value_synonym | 386 | 129 | 0.547 | 0.403 |
| multitype | 1099 | 305 | 0.617 | 0.338 |
| others | 2307 | 242 | 0.619 | 0.339 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.593, 0.763] | [0.657, 0.801] | [0.627, 0.778] | [0.607, 0.768] |
| keyword_carrier | [0.531, 0.852] | [0.495, 0.858] | [0.460, 0.872] | [0.360, 0.743] |
| column_synonym | [0.505, 0.670] | [0.542, 0.704] | [0.538, 0.688] | [0.545, 0.709] |
| column_carrier | [0.521, 0.748] | [0.522, 0.739] | [0.510, 0.717] | [0.583, 0.752] |
| column_attribute | [0.375, 0.787] | [0.406, 0.796] | [0.432, 0.788] | [0.726, 0.911] |
| column_value | [0.416, 0.673] | [0.391, 0.634] | [0.352, 0.596] | [0.435, 0.684] |
| value_synonym | [0.443, 0.651] | [0.496, 0.688] | [0.476, 0.662] | [0.647, 0.810] |
| multitype | [0.542, 0.688] | [0.580, 0.709] | [0.566, 0.689] | [0.651, 0.753] |
| others | [0.564, 0.679] | [0.557, 0.670] | [0.559, 0.667] | [0.678, 0.777] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4808 clean-correct pairs, 447 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.614 | 0.610 [0.563, 0.657] | 0.568 |
| p_min | 0.543 | 0.534 [0.490, 0.581] | 0.493 |
| seq_logprob | 0.635 | 0.641 [0.598, 0.686] | 0.583 |
| neg_entropy | 0.635 | 0.629 [0.582, 0.676] | 0.610 |
| p_gm_platt | 0.597 | 0.587 [0.542, 0.635] | 0.546 |
| seq_platt | 0.637 | 0.637 [0.598, 0.681] | 0.589 |
| seq_len_lr | 0.620 | 0.627 [0.587, 0.665] | 0.582 |
| probe_lr | 0.715 | 0.684 [0.641, 0.724] | 0.766 |
| probe_mlp | 0.690 | 0.678 [0.636, 0.720] | 0.742 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.182, perturbed 0.312. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.123 | 0.225 | 0.10 (0.10) | 0.350 | 0.098 | 0.273 | 0.198 |
| p_gm | 0.123 | 0.225 | 0.20 (0.20) | 1.000 | 0.182 | 0.998 | 0.311 |
| p_gm | 0.123 | 0.225 | 0.30 (0.30) | 1.000 | 0.182 | 0.998 | 0.311 |
| p_gm | 0.123 | 0.225 | half_base (0.09) | 0.281 | 0.091 | 0.213 | 0.178 |
| p_min | 0.113 | 0.222 | 0.10 (0.10) | 0.424 | 0.100 | 0.384 | 0.204 |
| p_min | 0.113 | 0.222 | 0.20 (0.20) | 1.000 | 0.182 | 0.999 | 0.311 |
| p_min | 0.113 | 0.222 | 0.30 (0.30) | 1.000 | 0.182 | 0.999 | 0.311 |
| p_min | 0.113 | 0.222 | half_base (0.09) | 0.360 | 0.090 | 0.313 | 0.196 |
| seq_logprob | 0.095 | 0.196 | 0.10 (0.10) | 0.582 | 0.099 | 0.522 | 0.188 |
| seq_logprob | 0.095 | 0.196 | 0.20 (0.20) | 1.000 | 0.182 | 0.998 | 0.311 |
| seq_logprob | 0.095 | 0.196 | 0.30 (0.30) | 1.000 | 0.182 | 0.998 | 0.311 |
| seq_logprob | 0.095 | 0.196 | half_base (0.09) | 0.560 | 0.091 | 0.504 | 0.185 |
| neg_entropy | 0.119 | 0.216 | 0.10 (0.10) | 0.325 | 0.100 | 0.239 | 0.184 |
| neg_entropy | 0.119 | 0.216 | 0.20 (0.20) | 1.000 | 0.182 | 0.998 | 0.311 |
| neg_entropy | 0.119 | 0.216 | 0.30 (0.30) | 1.000 | 0.182 | 0.998 | 0.311 |
| neg_entropy | 0.119 | 0.216 | half_base (0.09) | 0.259 | 0.091 | 0.182 | 0.175 |
| p_gm_platt | 0.131 | 0.232 | 0.10 (0.10) | 0.346 | 0.099 | 0.271 | 0.203 |
| p_gm_platt | 0.131 | 0.232 | 0.20 (0.20) | 1.000 | 0.182 | 0.999 | 0.312 |
| p_gm_platt | 0.131 | 0.232 | 0.30 (0.30) | 1.000 | 0.182 | 0.999 | 0.312 |
| p_gm_platt | 0.131 | 0.232 | half_base (0.09) | 0.216 | 0.091 | 0.157 | 0.168 |
| seq_platt | 0.099 | 0.203 | 0.10 (0.10) | 0.580 | 0.100 | 0.523 | 0.195 |
| seq_platt | 0.099 | 0.203 | 0.20 (0.20) | 1.000 | 0.182 | 0.996 | 0.310 |
| seq_platt | 0.099 | 0.203 | 0.30 (0.30) | 1.000 | 0.182 | 0.996 | 0.310 |
| seq_platt | 0.099 | 0.203 | half_base (0.09) | 0.540 | 0.091 | 0.480 | 0.186 |
| seq_len_lr | 0.102 | 0.216 | 0.10 (0.10) | 0.622 | 0.099 | 0.578 | 0.202 |
| seq_len_lr | 0.102 | 0.216 | 0.20 (0.20) | 1.000 | 0.182 | 0.995 | 0.309 |
| seq_len_lr | 0.102 | 0.216 | 0.30 (0.30) | 1.000 | 0.182 | 0.995 | 0.309 |
| seq_len_lr | 0.102 | 0.216 | half_base (0.09) | 0.608 | 0.090 | 0.567 | 0.200 |
| probe_lr | 0.082 | 0.171 | 0.10 (0.10) | 0.732 | 0.099 | 0.655 | 0.211 |
| probe_lr | 0.082 | 0.171 | 0.20 (0.20) | 1.000 | 0.182 | 0.999 | 0.311 |
| probe_lr | 0.082 | 0.171 | 0.30 (0.30) | 1.000 | 0.182 | 0.999 | 0.311 |
| probe_lr | 0.082 | 0.171 | half_base (0.09) | 0.685 | 0.090 | 0.607 | 0.200 |
| probe_mlp | 0.082 | 0.168 | 0.10 (0.10) | 0.671 | 0.099 | 0.572 | 0.198 |
| probe_mlp | 0.082 | 0.168 | 0.20 (0.20) | 1.000 | 0.182 | 0.998 | 0.311 |
| probe_mlp | 0.082 | 0.168 | 0.30 (0.30) | 1.000 | 0.182 | 0.998 | 0.311 |
| probe_mlp | 0.082 | 0.168 | half_base (0.09) | 0.629 | 0.090 | 0.525 | 0.183 |

Figures: `figures/`.
