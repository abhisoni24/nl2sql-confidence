# cp3_ft_syn_drs_qwen2.5-coder-1.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 70.4% | 62.2% | 8.2 | 112 | 34 | 6.42e-11 |
| keyword_carrier | 399 | 82.7% | 80.7% | 2.0 | 15 | 7 | 0.134 |
| column_synonym | 563 | 62.0% | 51.3% | 10.7 | 74 | 14 | 5.09e-11 |
| column_carrier | 579 | 75.3% | 62.3% | 13.0 | 105 | 30 | 5.97e-11 |
| column_attribute | 119 | 51.3% | 44.5% | 6.7 | 14 | 6 | 0.115 |
| column_value | 304 | 78.0% | 57.9% | 20.1 | 67 | 6 | 3.95e-14 |
| value_synonym | 506 | 66.4% | 47.6% | 18.8 | 115 | 20 | 2.09e-17 |
| multitype | 1351 | 69.3% | 52.4% | 16.9 | 270 | 42 | 6.36e-42 |
| others | 2819 | 73.0% | 68.6% | 4.5 | 255 | 129 | 1.23e-10 |
| **pooled** | 7593 | 71.3% | 61.6% | 9.7 | 1027 | 288 | 1.63e-97 |

Pooled drop 95% CI: [7.7, 11.8] pts (1020 distinct clean questions). Identical SQL for both twins in 50.1% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.1%. Execution errors: clean 8.3%, perturbed 9.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.741 [0.704, 0.782] | 0.706 [0.678, 0.733] |
| p_min | 0.737 [0.692, 0.777] | 0.700 [0.673, 0.726] |
| seq_logprob | 0.793 [0.755, 0.828] | 0.755 [0.727, 0.781] |
| neg_entropy | 0.753 [0.717, 0.793] | 0.715 [0.688, 0.742] |
| p_gm_platt | 0.723 [0.685, 0.763] | 0.693 [0.665, 0.720] |
| seq_platt | 0.786 [0.747, 0.822] | 0.749 [0.720, 0.774] |
| seq_len_lr | 0.787 [0.748, 0.824] | 0.750 [0.721, 0.776] |
| probe_lr | 0.708 [0.665, 0.748] | 0.684 [0.654, 0.714] |
| probe_mlp | 0.713 [0.673, 0.750] | 0.692 [0.663, 0.720] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.956 | 0.713 | 0.243 | 0.255 |
| p_gm | perturbed | 0.949 | 0.616 | 0.334 | 0.338 |
| p_gm_platt | clean | 0.723 | 0.713 | 0.047 | 0.181 |
| p_gm_platt | perturbed | 0.687 | 0.616 | 0.087 | 0.217 |
| seq_platt | clean | 0.718 | 0.713 | 0.028 | 0.161 |
| seq_platt | perturbed | 0.686 | 0.616 | 0.084 | 0.202 |
| seq_len_lr | clean | 0.720 | 0.713 | 0.032 | 0.160 |
| seq_len_lr | perturbed | 0.683 | 0.616 | 0.083 | 0.202 |
| probe_lr | clean | 0.671 | 0.713 | 0.190 | 0.230 |
| probe_lr | perturbed | 0.596 | 0.616 | 0.220 | 0.275 |
| probe_mlp | clean | 0.665 | 0.713 | 0.107 | 0.204 |
| probe_mlp | perturbed | 0.620 | 0.616 | 0.127 | 0.236 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5415 clean-correct pairs, 1027 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0049 | -0.0233 | 0.705 [0.666, 0.741] | 0.700 | 0.0000 | 0.202 |
| p_min | -0.0205 | -0.0810 | 0.614 [0.573, 0.651] | 0.689 | 0.0000 | 0.323 |
| seq_logprob | -0.1200 | -0.6155 | 0.665 [0.627, 0.703] | 0.712 | 0.0000 | 0.255 |
| neg_entropy | -0.0125 | -0.0500 | 0.710 [0.672, 0.747] | 0.693 | 0.0000 | 0.181 |
| p_gm_platt | -0.0279 | -0.1194 | 0.705 [0.666, 0.741] | 0.702 | 0.0000 | 0.202 |
| seq_platt | -0.0203 | -0.1055 | 0.663 [0.625, 0.700] | 0.711 | 0.0000 | 0.255 |
| seq_len_lr | -0.0224 | -0.1202 | 0.679 [0.642, 0.715] | 0.716 | 0.0000 | 0.238 |
| probe_lr | -0.0614 | -0.1979 | 0.678 [0.641, 0.713] | 0.658 | 0.0000 | 0.183 |
| probe_mlp | -0.0362 | -0.1200 | 0.668 [0.631, 0.706] | 0.657 | 0.0000 | 0.202 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -0.01, R→W -0.74; flip AUROC from length increase alone 0.457 [0.407, 0.505].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 671 | 112 | 0.672 | 0.259 |
| keyword_carrier | 330 | 15 | 0.854 | 0.067 |
| column_synonym | 349 | 74 | 0.811 | 0.054 |
| column_carrier | 436 | 105 | 0.701 | 0.171 |
| column_attribute | 61 | 14 | 0.635 | 0.357 |
| column_value | 237 | 67 | 0.682 | 0.104 |
| value_synonym | 336 | 115 | 0.676 | 0.226 |
| multitype | 936 | 270 | 0.663 | 0.207 |
| others | 2059 | 255 | 0.702 | 0.239 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.574, 0.764] | [0.494, 0.698] | [0.515, 0.711] | [0.509, 0.667] |
| keyword_carrier | [0.720, 0.970] | [0.748, 0.961] | [0.797, 0.949] | [0.612, 0.939] |
| column_synonym | [0.738, 0.870] | [0.708, 0.844] | [0.732, 0.864] | [0.584, 0.729] |
| column_carrier | [0.620, 0.770] | [0.553, 0.725] | [0.597, 0.745] | [0.542, 0.713] |
| column_attribute | [0.374, 0.872] | [0.214, 0.801] | [0.223, 0.798] | [0.523, 0.927] |
| column_value | [0.571, 0.777] | [0.484, 0.715] | [0.516, 0.727] | [0.621, 0.824] |
| value_synonym | [0.578, 0.769] | [0.575, 0.753] | [0.580, 0.759] | [0.555, 0.750] |
| multitype | [0.611, 0.717] | [0.561, 0.678] | [0.581, 0.689] | [0.575, 0.679] |
| others | [0.651, 0.761] | [0.633, 0.739] | [0.642, 0.747] | [0.636, 0.740] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4518 clean-correct pairs, 473 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.705 | 0.705 [0.667, 0.741] | 0.686 |
| p_min | 0.614 | 0.634 [0.594, 0.672] | 0.598 |
| seq_logprob | 0.665 | 0.710 [0.671, 0.745] | 0.684 |
| neg_entropy | 0.710 | 0.710 [0.672, 0.747] | 0.684 |
| p_gm_platt | 0.705 | 0.705 [0.666, 0.741] | 0.684 |
| seq_platt | 0.663 | 0.701 [0.662, 0.736] | 0.679 |
| seq_len_lr | 0.679 | 0.704 [0.665, 0.738] | 0.680 |
| probe_lr | 0.678 | 0.689 [0.651, 0.725] | 0.673 |
| probe_mlp | 0.668 | 0.687 [0.649, 0.724] | 0.665 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.277, perturbed 0.384. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.133 | 0.222 | 0.10 (0.10) | 0.405 | 0.099 | 0.327 | 0.158 |
| p_gm | 0.133 | 0.222 | 0.20 (0.20) | 0.711 | 0.200 | 0.626 | 0.291 |
| p_gm | 0.133 | 0.222 | 0.30 (0.30) | 1.000 | 0.277 | 0.993 | 0.381 |
| p_gm | 0.133 | 0.222 | half_base (0.14) | 0.498 | 0.138 | 0.415 | 0.209 |
| p_min | 0.130 | 0.228 | 0.10 (0.10) | 0.405 | 0.099 | 0.325 | 0.183 |
| p_min | 0.130 | 0.228 | 0.20 (0.20) | 0.765 | 0.200 | 0.711 | 0.305 |
| p_min | 0.130 | 0.228 | 0.30 (0.30) | 1.000 | 0.277 | 0.996 | 0.382 |
| p_min | 0.130 | 0.228 | half_base (0.14) | 0.500 | 0.137 | 0.422 | 0.234 |
| seq_logprob | 0.115 | 0.204 | 0.10 (0.10) | 0.497 | 0.099 | 0.417 | 0.189 |
| seq_logprob | 0.115 | 0.204 | 0.20 (0.20) | 0.796 | 0.200 | 0.732 | 0.282 |
| seq_logprob | 0.115 | 0.204 | 0.30 (0.30) | 1.000 | 0.277 | 0.996 | 0.382 |
| seq_logprob | 0.115 | 0.204 | half_base (0.14) | 0.590 | 0.138 | 0.528 | 0.223 |
| neg_entropy | 0.132 | 0.218 | 0.10 (0.10) | 0.393 | 0.100 | 0.304 | 0.144 |
| neg_entropy | 0.132 | 0.218 | 0.20 (0.20) | 0.699 | 0.199 | 0.598 | 0.279 |
| neg_entropy | 0.132 | 0.218 | 0.30 (0.30) | 1.000 | 0.277 | 0.989 | 0.379 |
| neg_entropy | 0.132 | 0.218 | half_base (0.14) | 0.517 | 0.139 | 0.415 | 0.202 |
| p_gm_platt | 0.140 | 0.226 | 0.10 (0.10) | 0.386 | 0.099 | 0.314 | 0.160 |
| p_gm_platt | 0.140 | 0.226 | 0.20 (0.20) | 0.677 | 0.200 | 0.599 | 0.289 |
| p_gm_platt | 0.140 | 0.226 | 0.30 (0.30) | 1.000 | 0.277 | 0.993 | 0.380 |
| p_gm_platt | 0.140 | 0.226 | half_base (0.14) | 0.484 | 0.138 | 0.409 | 0.212 |
| seq_platt | 0.121 | 0.210 | 0.10 (0.10) | 0.484 | 0.099 | 0.409 | 0.193 |
| seq_platt | 0.121 | 0.210 | 0.20 (0.20) | 0.794 | 0.200 | 0.731 | 0.283 |
| seq_platt | 0.121 | 0.210 | 0.30 (0.30) | 1.000 | 0.277 | 0.996 | 0.382 |
| seq_platt | 0.121 | 0.210 | half_base (0.14) | 0.570 | 0.138 | 0.516 | 0.226 |
| seq_len_lr | 0.121 | 0.209 | 0.10 (0.10) | 0.472 | 0.100 | 0.391 | 0.186 |
| seq_len_lr | 0.121 | 0.209 | 0.20 (0.20) | 0.795 | 0.200 | 0.738 | 0.285 |
| seq_len_lr | 0.121 | 0.209 | 0.30 (0.30) | 1.000 | 0.277 | 0.996 | 0.382 |
| seq_len_lr | 0.121 | 0.209 | half_base (0.14) | 0.571 | 0.137 | 0.497 | 0.219 |
| probe_lr | 0.155 | 0.240 | 0.10 (0.10) | 0.279 | 0.098 | 0.199 | 0.141 |
| probe_lr | 0.155 | 0.240 | 0.20 (0.20) | 0.699 | 0.199 | 0.598 | 0.288 |
| probe_lr | 0.155 | 0.240 | 0.30 (0.30) | 1.000 | 0.277 | 0.999 | 0.383 |
| probe_lr | 0.155 | 0.240 | half_base (0.14) | 0.377 | 0.138 | 0.291 | 0.191 |
| probe_mlp | 0.141 | 0.231 | 0.10 (0.10) | 0.298 | 0.099 | 0.226 | 0.143 |
| probe_mlp | 0.141 | 0.231 | 0.20 (0.20) | 0.718 | 0.199 | 0.655 | 0.294 |
| probe_mlp | 0.141 | 0.231 | 0.30 (0.30) | 1.000 | 0.277 | 0.998 | 0.384 |
| probe_mlp | 0.141 | 0.231 | half_base (0.14) | 0.538 | 0.138 | 0.460 | 0.220 |

Figures: `figures/`.
