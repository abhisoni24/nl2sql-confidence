# cp2_e1_qwen2.5-coder-1.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 61.5% | 53.3% | 8.2 | 118 | 40 | 3.97e-10 |
| keyword_carrier | 399 | 80.2% | 75.9% | 4.3 | 29 | 12 | 0.0115 |
| column_synonym | 563 | 53.3% | 41.9% | 11.4 | 100 | 36 | 3.72e-08 |
| column_carrier | 579 | 58.9% | 53.0% | 5.9 | 81 | 47 | 0.00337 |
| column_attribute | 119 | 37.8% | 38.7% | -0.8 | 12 | 13 | 1 |
| column_value | 304 | 61.5% | 44.7% | 16.8 | 68 | 17 | 2.18e-08 |
| value_synonym | 506 | 53.4% | 38.1% | 15.2 | 95 | 18 | 7.97e-14 |
| multitype | 1351 | 52.8% | 40.4% | 12.4 | 246 | 78 | 2.03e-21 |
| others | 2819 | 65.8% | 58.5% | 7.3 | 315 | 108 | 1.44e-24 |
| **pooled** | 7593 | 60.8% | 51.7% | 9.2 | 1064 | 369 | 3.11e-78 |

Pooled drop 95% CI: [6.9, 11.5] pts (1020 distinct clean questions). Identical SQL for both twins in 44.5% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.1%. Execution errors: clean 20.3%, perturbed 21.2%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.599 [0.553, 0.640] | 0.606 [0.576, 0.634] |
| p_min | 0.726 [0.689, 0.763] | 0.693 [0.669, 0.716] |
| seq_logprob | 0.801 [0.768, 0.829] | 0.768 [0.743, 0.790] |
| neg_entropy | 0.544 [0.494, 0.587] | 0.556 [0.525, 0.584] |
| p_gm_platt | 0.570 [0.527, 0.610] | 0.584 [0.554, 0.612] |
| seq_platt | 0.796 [0.763, 0.825] | 0.765 [0.740, 0.788] |
| seq_len_lr | 0.794 [0.762, 0.824] | 0.758 [0.732, 0.781] |
| probe_lr | 0.781 [0.744, 0.814] | 0.759 [0.733, 0.785] |
| probe_mlp | 0.800 [0.770, 0.832] | 0.757 [0.733, 0.782] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.904 | 0.608 | 0.296 | 0.320 |
| p_gm | perturbed | 0.895 | 0.517 | 0.378 | 0.387 |
| p_gm_platt | clean | 0.637 | 0.608 | 0.037 | 0.236 |
| p_gm_platt | perturbed | 0.618 | 0.517 | 0.105 | 0.255 |
| seq_platt | clean | 0.629 | 0.608 | 0.075 | 0.182 |
| seq_platt | perturbed | 0.586 | 0.517 | 0.071 | 0.204 |
| seq_len_lr | clean | 0.628 | 0.608 | 0.061 | 0.180 |
| seq_len_lr | perturbed | 0.594 | 0.517 | 0.078 | 0.206 |
| probe_lr | clean | 0.606 | 0.608 | 0.157 | 0.211 |
| probe_lr | perturbed | 0.542 | 0.517 | 0.165 | 0.231 |
| probe_mlp | clean | 0.612 | 0.608 | 0.070 | 0.180 |
| probe_mlp | perturbed | 0.572 | 0.517 | 0.106 | 0.211 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 4618 clean-correct pairs, 1064 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0082 | -0.0257 | 0.640 [0.602, 0.681] | 0.652 | 0.0000 | 0.245 |
| p_min | -0.0207 | -0.0691 | 0.584 [0.545, 0.625] | 0.684 | 0.0000 | 0.360 |
| seq_logprob | -0.2427 | -1.3891 | 0.687 [0.646, 0.729] | 0.719 | 0.0000 | 0.239 |
| neg_entropy | -0.0245 | -0.0678 | 0.638 [0.599, 0.675] | 0.617 | 0.0000 | 0.232 |
| p_gm_platt | -0.0164 | -0.0475 | 0.636 [0.598, 0.677] | 0.642 | 0.0000 | 0.245 |
| seq_platt | -0.0257 | -0.1470 | 0.688 [0.649, 0.729] | 0.715 | 0.0000 | 0.239 |
| seq_len_lr | -0.0202 | -0.1241 | 0.662 [0.620, 0.706] | 0.690 | 0.0000 | 0.271 |
| probe_lr | -0.0541 | -0.2228 | 0.695 [0.667, 0.726] | 0.701 | 0.0000 | 0.168 |
| probe_mlp | -0.0396 | -0.1503 | 0.686 [0.649, 0.724] | 0.691 | 0.0000 | 0.208 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R 0.59, R→W 5.48; flip AUROC from length increase alone 0.582 [0.538, 0.628].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 586 | 118 | 0.691 | 0.220 |
| keyword_carrier | 320 | 29 | 0.771 | 0.103 |
| column_synonym | 300 | 100 | 0.621 | 0.220 |
| column_carrier | 341 | 81 | 0.642 | 0.185 |
| column_attribute | 45 | 12 | 0.715 | 0.250 |
| column_value | 187 | 68 | 0.583 | 0.265 |
| value_synonym | 270 | 95 | 0.591 | 0.284 |
| multitype | 714 | 246 | 0.617 | 0.264 |
| others | 1855 | 315 | 0.636 | 0.260 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.618, 0.760] | [0.619, 0.769] | [0.562, 0.728] | [0.654, 0.787] |
| keyword_carrier | [0.661, 0.866] | [0.443, 0.869] | [0.413, 0.873] | [0.441, 0.840] |
| column_synonym | [0.528, 0.716] | [0.701, 0.843] | [0.690, 0.836] | [0.577, 0.743] |
| column_carrier | [0.551, 0.721] | [0.635, 0.792] | [0.607, 0.771] | [0.593, 0.759] |
| column_attribute | [0.412, 0.944] | [0.436, 0.940] | [0.423, 0.929] | [0.382, 0.747] |
| column_value | [0.445, 0.717] | [0.517, 0.764] | [0.449, 0.785] | [0.558, 0.753] |
| value_synonym | [0.468, 0.716] | [0.517, 0.739] | [0.512, 0.724] | [0.467, 0.657] |
| multitype | [0.553, 0.680] | [0.626, 0.758] | [0.604, 0.739] | [0.604, 0.703] |
| others | [0.590, 0.683] | [0.592, 0.701] | [0.554, 0.675] | [0.648, 0.744] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (3363 clean-correct pairs, 407 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.640 | 0.649 [0.610, 0.690] | 0.591 |
| p_min | 0.584 | 0.549 [0.509, 0.590] | 0.515 |
| seq_logprob | 0.687 | 0.681 [0.645, 0.719] | 0.612 |
| neg_entropy | 0.638 | 0.675 [0.637, 0.709] | 0.652 |
| p_gm_platt | 0.636 | 0.645 [0.606, 0.685] | 0.583 |
| seq_platt | 0.688 | 0.686 [0.649, 0.724] | 0.617 |
| seq_len_lr | 0.662 | 0.686 [0.647, 0.723] | 0.616 |
| probe_lr | 0.695 | 0.654 [0.619, 0.687] | 0.624 |
| probe_mlp | 0.686 | 0.653 [0.613, 0.690] | 0.668 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.364, perturbed 0.483. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.286 | 0.380 | 0.10 (0.10) | 0.050 | 0.098 | 0.025 | 0.089 |
| p_gm | 0.286 | 0.380 | 0.20 (0.20) | 0.127 | 0.200 | 0.073 | 0.194 |
| p_gm | 0.286 | 0.380 | 0.30 (0.30) | 0.445 | 0.300 | 0.354 | 0.371 |
| p_gm | 0.286 | 0.380 | half_base (0.18) | 0.120 | 0.180 | 0.068 | 0.185 |
| p_min | 0.207 | 0.315 | 0.10 (0.10) | 0.246 | 0.100 | 0.194 | 0.174 |
| p_min | 0.207 | 0.315 | 0.20 (0.20) | 0.451 | 0.200 | 0.365 | 0.269 |
| p_min | 0.207 | 0.315 | 0.30 (0.30) | 0.707 | 0.300 | 0.633 | 0.397 |
| p_min | 0.207 | 0.315 | half_base (0.18) | 0.407 | 0.181 | 0.324 | 0.252 |
| seq_logprob | 0.176 | 0.277 | 0.10 (0.10) | 0.412 | 0.100 | 0.337 | 0.189 |
| seq_logprob | 0.176 | 0.277 | 0.20 (0.20) | 0.569 | 0.200 | 0.478 | 0.282 |
| seq_logprob | 0.176 | 0.277 | 0.30 (0.30) | 0.834 | 0.300 | 0.765 | 0.393 |
| seq_logprob | 0.176 | 0.277 | half_base (0.18) | 0.534 | 0.182 | 0.451 | 0.266 |
| neg_entropy | 0.329 | 0.429 | 0.10 (0.10) | 0.029 | 0.100 | 0.010 | 0.055 |
| neg_entropy | 0.329 | 0.429 | 0.20 (0.20) | 0.055 | 0.196 | 0.024 | 0.201 |
| neg_entropy | 0.329 | 0.429 | 0.30 (0.30) | 0.105 | 0.299 | 0.063 | 0.360 |
| neg_entropy | 0.329 | 0.429 | half_base (0.18) | 0.054 | 0.182 | 0.024 | 0.201 |
| p_gm_platt | 0.313 | 0.400 | 0.10 (0.10) | 0.016 | 0.062 | 0.005 | 0.027 |
| p_gm_platt | 0.313 | 0.400 | 0.20 (0.20) | 0.045 | 0.196 | 0.023 | 0.164 |
| p_gm_platt | 0.313 | 0.400 | 0.30 (0.30) | 0.301 | 0.300 | 0.229 | 0.364 |
| p_gm_platt | 0.313 | 0.400 | half_base (0.18) | 0.043 | 0.182 | 0.022 | 0.144 |
| seq_platt | 0.180 | 0.282 | 0.10 (0.10) | 0.382 | 0.100 | 0.303 | 0.184 |
| seq_platt | 0.180 | 0.282 | 0.20 (0.20) | 0.560 | 0.200 | 0.477 | 0.281 |
| seq_platt | 0.180 | 0.282 | 0.30 (0.30) | 0.833 | 0.300 | 0.771 | 0.393 |
| seq_platt | 0.180 | 0.282 | half_base (0.18) | 0.541 | 0.181 | 0.463 | 0.271 |
| seq_len_lr | 0.186 | 0.295 | 0.10 (0.10) | 0.335 | 0.099 | 0.263 | 0.188 |
| seq_len_lr | 0.186 | 0.295 | 0.20 (0.20) | 0.588 | 0.200 | 0.511 | 0.290 |
| seq_len_lr | 0.186 | 0.295 | 0.30 (0.30) | 0.815 | 0.300 | 0.756 | 0.391 |
| seq_len_lr | 0.186 | 0.295 | half_base (0.18) | 0.562 | 0.182 | 0.488 | 0.275 |
| probe_lr | 0.184 | 0.288 | 0.10 (0.10) | 0.236 | 0.100 | 0.151 | 0.160 |
| probe_lr | 0.184 | 0.288 | 0.20 (0.20) | 0.575 | 0.200 | 0.492 | 0.286 |
| probe_lr | 0.184 | 0.288 | 0.30 (0.30) | 0.847 | 0.300 | 0.787 | 0.399 |
| probe_lr | 0.184 | 0.288 | half_base (0.18) | 0.508 | 0.181 | 0.426 | 0.263 |
| probe_mlp | 0.170 | 0.282 | 0.10 (0.10) | 0.318 | 0.099 | 0.238 | 0.194 |
| probe_mlp | 0.170 | 0.282 | 0.20 (0.20) | 0.630 | 0.199 | 0.563 | 0.306 |
| probe_mlp | 0.170 | 0.282 | 0.30 (0.30) | 0.833 | 0.300 | 0.775 | 0.409 |
| probe_mlp | 0.170 | 0.282 | half_base (0.18) | 0.588 | 0.182 | 0.531 | 0.286 |

Figures: `figures/`.
