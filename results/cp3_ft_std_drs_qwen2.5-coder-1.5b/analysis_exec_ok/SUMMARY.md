# cp3_ft_std_drs_qwen2.5-coder-1.5b: auto-generated results summary (label `exec_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: NLQ_keyword_synonym, NLQ_keyword_carrier, NLQ_column_synonym, NLQ_column_carrier, NLQ_column_attribute, NLQ_column_value, NLQ_value_synonym, NLQ_multitype, NLQ_others. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| keyword_synonym | 953 | 71.4% | 63.7% | 7.7 | 107 | 34 | 5.45e-10 |
| keyword_carrier | 399 | 84.0% | 81.7% | 2.3 | 19 | 10 | 0.136 |
| column_synonym | 563 | 63.1% | 50.8% | 12.3 | 86 | 17 | 2.81e-12 |
| column_carrier | 579 | 80.8% | 65.8% | 15.0 | 107 | 20 | 1.45e-15 |
| column_attribute | 119 | 56.3% | 44.5% | 11.8 | 18 | 4 | 0.00434 |
| column_value | 304 | 76.0% | 58.6% | 17.4 | 66 | 13 | 1.08e-09 |
| value_synonym | 506 | 63.6% | 47.0% | 16.6 | 108 | 24 | 6.38e-14 |
| multitype | 1351 | 69.6% | 53.1% | 16.5 | 269 | 46 | 1.73e-39 |
| others | 2819 | 75.6% | 69.6% | 6.0 | 252 | 82 | 2.99e-21 |
| **pooled** | 7593 | 72.8% | 62.5% | 10.3 | 1032 | 250 | 4.57e-113 |

Pooled drop 95% CI: [8.3, 12.3] pts (1020 distinct clean questions). Identical SQL for both twins in 51.2% of pairs. No closing fence (cap or loop guard): clean 0.0%, perturbed 0.1%. Execution errors: clean 8.8%, perturbed 9.9%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.711 [0.667, 0.754] | 0.695 [0.667, 0.723] |
| p_min | 0.722 [0.679, 0.764] | 0.702 [0.676, 0.727] |
| seq_logprob | 0.795 [0.754, 0.832] | 0.762 [0.734, 0.789] |
| neg_entropy | 0.746 [0.705, 0.785] | 0.720 [0.692, 0.747] |
| p_gm_platt | 0.684 [0.641, 0.724] | 0.678 [0.649, 0.706] |
| seq_platt | 0.782 [0.740, 0.821] | 0.752 [0.724, 0.780] |
| seq_len_lr | 0.775 [0.731, 0.813] | 0.751 [0.722, 0.778] |
| probe_lr | 0.784 [0.747, 0.821] | 0.732 [0.703, 0.760] |
| probe_mlp | 0.748 [0.708, 0.783] | 0.712 [0.680, 0.739] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.955 | 0.728 | 0.227 | 0.242 |
| p_gm | perturbed | 0.948 | 0.625 | 0.323 | 0.329 |
| p_gm_platt | clean | 0.748 | 0.728 | 0.065 | 0.184 |
| p_gm_platt | perturbed | 0.712 | 0.625 | 0.098 | 0.222 |
| seq_platt | clean | 0.738 | 0.728 | 0.040 | 0.157 |
| seq_platt | perturbed | 0.700 | 0.625 | 0.091 | 0.200 |
| seq_len_lr | clean | 0.741 | 0.728 | 0.047 | 0.159 |
| seq_len_lr | perturbed | 0.700 | 0.625 | 0.093 | 0.201 |
| probe_lr | clean | 0.685 | 0.728 | 0.144 | 0.188 |
| probe_lr | perturbed | 0.609 | 0.625 | 0.179 | 0.240 |
| probe_mlp | clean | 0.712 | 0.728 | 0.069 | 0.185 |
| probe_mlp | perturbed | 0.667 | 0.625 | 0.125 | 0.227 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 5530 clean-correct pairs, 1032 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0050 | -0.0236 | 0.707 [0.668, 0.740] | 0.699 | 0.0000 | 0.198 |
| p_min | -0.0182 | -0.1002 | 0.660 [0.619, 0.696] | 0.692 | 0.0000 | 0.271 |
| seq_logprob | -0.1104 | -0.6727 | 0.693 [0.648, 0.728] | 0.717 | 0.0000 | 0.226 |
| neg_entropy | -0.0129 | -0.0496 | 0.710 [0.672, 0.743] | 0.709 | 0.0000 | 0.173 |
| p_gm_platt | -0.0255 | -0.1146 | 0.708 [0.668, 0.741] | 0.700 | 0.0000 | 0.198 |
| seq_platt | -0.0194 | -0.1196 | 0.688 [0.643, 0.724] | 0.710 | 0.0000 | 0.226 |
| seq_len_lr | -0.0204 | -0.1275 | 0.695 [0.652, 0.728] | 0.714 | 0.0000 | 0.218 |
| probe_lr | -0.0583 | -0.2344 | 0.697 [0.660, 0.731] | 0.677 | 0.0000 | 0.171 |
| probe_mlp | -0.0345 | -0.1296 | 0.664 [0.625, 0.705] | 0.676 | 0.0000 | 0.229 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -0.04, R→W 0.27; flip AUROC from length increase alone 0.469 [0.420, 0.518].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| keyword_synonym | 680 | 107 | 0.722 | 0.196 |
| keyword_carrier | 335 | 19 | 0.867 | 0.053 |
| column_synonym | 355 | 86 | 0.698 | 0.128 |
| column_carrier | 468 | 107 | 0.641 | 0.234 |
| column_attribute | 67 | 18 | 0.562 | 0.222 |
| column_value | 231 | 66 | 0.645 | 0.106 |
| value_synonym | 322 | 108 | 0.687 | 0.241 |
| multitype | 940 | 269 | 0.680 | 0.182 |
| others | 2132 | 252 | 0.716 | 0.238 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| keyword_synonym | [0.649, 0.796] | [0.578, 0.738] | [0.593, 0.747] | [0.634, 0.771] |
| keyword_carrier | [0.715, 0.967] | [0.693, 0.935] | [0.717, 0.951] | [0.482, 0.868] |
| column_synonym | [0.615, 0.775] | [0.641, 0.802] | [0.638, 0.806] | [0.603, 0.751] |
| column_carrier | [0.568, 0.710] | [0.512, 0.693] | [0.531, 0.711] | [0.571, 0.728] |
| column_attribute | [0.328, 0.799] | [0.236, 0.674] | [0.264, 0.637] | [0.526, 0.896] |
| column_value | [0.515, 0.771] | [0.479, 0.780] | [0.478, 0.777] | [0.571, 0.751] |
| value_synonym | [0.590, 0.779] | [0.644, 0.796] | [0.634, 0.789] | [0.539, 0.731] |
| multitype | [0.617, 0.733] | [0.595, 0.726] | [0.597, 0.723] | [0.587, 0.699] |
| others | [0.669, 0.766] | [0.661, 0.759] | [0.666, 0.765] | [0.649, 0.747] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (4680 clean-correct pairs, 478 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.707 | 0.708 [0.669, 0.741] | 0.718 |
| p_min | 0.660 | 0.660 [0.619, 0.695] | 0.670 |
| seq_logprob | 0.693 | 0.725 [0.688, 0.755] | 0.717 |
| neg_entropy | 0.710 | 0.711 [0.672, 0.744] | 0.729 |
| p_gm_platt | 0.708 | 0.709 [0.669, 0.741] | 0.715 |
| seq_platt | 0.688 | 0.715 [0.674, 0.748] | 0.711 |
| seq_len_lr | 0.695 | 0.717 [0.677, 0.749] | 0.711 |
| probe_lr | 0.697 | 0.705 [0.670, 0.740] | 0.701 |
| probe_mlp | 0.664 | 0.679 [0.640, 0.718] | 0.663 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.256, perturbed 0.375. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.129 | 0.222 | 0.10 (0.10) | 0.359 | 0.098 | 0.281 | 0.159 |
| p_gm | 0.129 | 0.222 | 0.20 (0.20) | 0.772 | 0.199 | 0.693 | 0.300 |
| p_gm | 0.129 | 0.222 | 0.30 (0.30) | 1.000 | 0.256 | 0.996 | 0.373 |
| p_gm | 0.129 | 0.222 | half_base (0.13) | 0.423 | 0.128 | 0.350 | 0.195 |
| p_min | 0.125 | 0.224 | 0.10 (0.10) | 0.426 | 0.099 | 0.350 | 0.208 |
| p_min | 0.125 | 0.224 | 0.20 (0.20) | 0.797 | 0.199 | 0.728 | 0.293 |
| p_min | 0.125 | 0.224 | 0.30 (0.30) | 1.000 | 0.256 | 0.999 | 0.374 |
| p_min | 0.125 | 0.224 | half_base (0.13) | 0.494 | 0.127 | 0.424 | 0.233 |
| seq_logprob | 0.102 | 0.193 | 0.10 (0.10) | 0.513 | 0.099 | 0.451 | 0.186 |
| seq_logprob | 0.102 | 0.193 | 0.20 (0.20) | 0.902 | 0.200 | 0.839 | 0.302 |
| seq_logprob | 0.102 | 0.193 | 0.30 (0.30) | 1.000 | 0.256 | 0.995 | 0.372 |
| seq_logprob | 0.102 | 0.193 | half_base (0.13) | 0.618 | 0.127 | 0.557 | 0.224 |
| neg_entropy | 0.120 | 0.211 | 0.10 (0.10) | 0.406 | 0.099 | 0.315 | 0.154 |
| neg_entropy | 0.120 | 0.211 | 0.20 (0.20) | 0.814 | 0.200 | 0.728 | 0.296 |
| neg_entropy | 0.120 | 0.211 | 0.30 (0.30) | 1.000 | 0.256 | 0.998 | 0.373 |
| neg_entropy | 0.120 | 0.211 | half_base (0.13) | 0.558 | 0.127 | 0.465 | 0.211 |
| p_gm_platt | 0.139 | 0.228 | 0.10 (0.10) | 0.353 | 0.100 | 0.279 | 0.162 |
| p_gm_platt | 0.139 | 0.228 | 0.20 (0.20) | 0.716 | 0.200 | 0.628 | 0.294 |
| p_gm_platt | 0.139 | 0.228 | 0.30 (0.30) | 1.000 | 0.256 | 0.997 | 0.374 |
| p_gm_platt | 0.139 | 0.228 | half_base (0.13) | 0.410 | 0.127 | 0.340 | 0.190 |
| seq_platt | 0.110 | 0.202 | 0.10 (0.10) | 0.503 | 0.099 | 0.434 | 0.188 |
| seq_platt | 0.110 | 0.202 | 0.20 (0.20) | 0.892 | 0.200 | 0.830 | 0.300 |
| seq_platt | 0.110 | 0.202 | 0.30 (0.30) | 1.000 | 0.256 | 0.995 | 0.372 |
| seq_platt | 0.110 | 0.202 | half_base (0.13) | 0.617 | 0.127 | 0.554 | 0.226 |
| seq_len_lr | 0.115 | 0.204 | 0.10 (0.10) | 0.461 | 0.100 | 0.396 | 0.179 |
| seq_len_lr | 0.115 | 0.204 | 0.20 (0.20) | 0.889 | 0.200 | 0.833 | 0.304 |
| seq_len_lr | 0.115 | 0.204 | 0.30 (0.30) | 1.000 | 0.256 | 0.995 | 0.372 |
| seq_len_lr | 0.115 | 0.204 | half_base (0.13) | 0.603 | 0.127 | 0.529 | 0.216 |
| probe_lr | 0.104 | 0.208 | 0.10 (0.10) | 0.515 | 0.099 | 0.394 | 0.181 |
| probe_lr | 0.104 | 0.208 | 0.20 (0.20) | 0.875 | 0.200 | 0.798 | 0.303 |
| probe_lr | 0.104 | 0.208 | 0.30 (0.30) | 1.000 | 0.256 | 0.999 | 0.374 |
| probe_lr | 0.104 | 0.208 | half_base (0.13) | 0.607 | 0.128 | 0.478 | 0.219 |
| probe_mlp | 0.118 | 0.214 | 0.10 (0.10) | 0.514 | 0.099 | 0.423 | 0.184 |
| probe_mlp | 0.118 | 0.214 | 0.20 (0.20) | 0.786 | 0.200 | 0.706 | 0.295 |
| probe_mlp | 0.118 | 0.214 | 0.30 (0.30) | 1.000 | 0.256 | 1.000 | 0.375 |
| probe_mlp | 0.118 | 0.214 | half_base (0.13) | 0.580 | 0.127 | 0.481 | 0.215 |

Figures: `figures/`.
