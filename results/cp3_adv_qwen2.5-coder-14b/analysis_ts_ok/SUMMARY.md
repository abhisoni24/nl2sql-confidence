# cp3_adv_qwen2.5-coder-14b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-14B-Instruct` (rev `aedcc2d4`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 3.0% | 3.2% | -0.2 | 8 | 11 | 0.648 |
| advising_boolean | 375 | 59.2% | 52.5% | 6.7 | 47 | 22 | 0.00354 |
| advising_count | 315 | 34.3% | 33.7% | 0.6 | 2 | 0 | 0.5 |
| **pooled** | 2647 | 14.7% | 13.8% | 0.9 | 57 | 33 | 0.0149 |

Pooled drop 95% CI: [-1.0, 2.9] pts (176 distinct clean questions). Identical SQL for both twins in 18.3% of pairs. No closing fence (cap or loop guard): clean 1.5%, perturbed 2.5%. Execution errors: clean 5.7%, perturbed 6.8%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.620 [0.513, 0.723] | 0.605 [0.501, 0.712] |
| p_min | 0.702 [0.569, 0.817] | 0.686 [0.576, 0.777] |
| seq_logprob | 0.560 [0.461, 0.660] | 0.576 [0.484, 0.671] |
| neg_entropy | 0.618 [0.511, 0.723] | 0.604 [0.499, 0.711] |
| p_gm_platt | 0.584 [0.463, 0.696] | 0.581 [0.468, 0.695] |
| seq_platt | 0.543 [0.442, 0.649] | 0.559 [0.466, 0.661] |
| seq_len_lr | 0.523 [0.431, 0.618] | 0.517 [0.419, 0.608] |
| probe_lr | 0.875 [0.791, 0.948] | 0.888 [0.824, 0.933] |
| probe_mlp | 0.793 [0.699, 0.880] | 0.801 [0.718, 0.869] |
| probe_lr_xfer | 0.532 [0.414, 0.659] | 0.538 [0.435, 0.634] |
| p_gm_platt_xfer | 0.620 [0.513, 0.723] | 0.605 [0.501, 0.712] |
| seq_len_lr_xfer | 0.537 [0.435, 0.643] | 0.557 [0.471, 0.654] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.939 | 0.147 | 0.792 | 0.750 |
| p_gm | perturbed | 0.939 | 0.138 | 0.801 | 0.759 |
| p_gm_platt | clean | 0.147 | 0.147 | 0.027 | 0.126 |
| p_gm_platt | perturbed | 0.149 | 0.138 | 0.032 | 0.118 |
| seq_platt | clean | 0.148 | 0.147 | 0.046 | 0.125 |
| seq_platt | perturbed | 0.150 | 0.138 | 0.012 | 0.119 |
| seq_len_lr | clean | 0.146 | 0.147 | 0.058 | 0.127 |
| seq_len_lr | perturbed | 0.147 | 0.138 | 0.024 | 0.121 |
| probe_lr | clean | 0.122 | 0.147 | 0.090 | 0.087 |
| probe_lr | perturbed | 0.113 | 0.138 | 0.069 | 0.086 |
| probe_mlp | clean | 0.214 | 0.147 | 0.117 | 0.135 |
| probe_mlp | perturbed | 0.197 | 0.138 | 0.097 | 0.124 |
| probe_lr_xfer | clean | 0.383 | 0.147 | 0.297 | 0.260 |
| probe_lr_xfer | perturbed | 0.404 | 0.138 | 0.307 | 0.275 |
| p_gm_platt_xfer | clean | 0.762 | 0.147 | 0.615 | 0.501 |
| p_gm_platt_xfer | perturbed | 0.763 | 0.138 | 0.625 | 0.508 |
| seq_len_lr_xfer | clean | 0.342 | 0.147 | 0.214 | 0.215 |
| seq_len_lr_xfer | perturbed | 0.351 | 0.138 | 0.224 | 0.212 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 389 clean-correct pairs, 57 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0019 | 0.0084 | 0.339 [0.226, 0.456] | 0.474 | 0.0001 | 0.754 |
| p_min | 0.0130 | -0.0306 | 0.639 [0.497, 0.744] | 0.681 | 0.0008 | 0.333 |
| seq_logprob | -0.1053 | -0.0339 | 0.465 [0.321, 0.653] | 0.559 | 0.4018 | 0.544 |
| neg_entropy | -0.0021 | 0.0209 | 0.403 [0.226, 0.569] | 0.460 | 0.0188 | 0.632 |
| p_gm_platt | 0.0036 | 0.0175 | 0.341 [0.233, 0.460] | 0.455 | 0.0001 | 0.754 |
| seq_platt | -0.0006 | -0.0008 | 0.473 [0.328, 0.663] | 0.548 | 0.5159 | 0.544 |
| seq_len_lr | -0.0031 | 0.0037 | 0.435 [0.305, 0.604] | 0.517 | 0.1187 | 0.544 |
| probe_lr | -0.0013 | -0.4470 | 0.783 [0.623, 0.947] | 0.871 | 0.0000 | 0.246 |
| probe_mlp | -0.0341 | -0.2309 | 0.731 [0.537, 0.938] | 0.776 | 0.0000 | 0.281 |
| probe_lr_xfer | 0.0168 | -0.0448 | 0.617 [0.454, 0.793] | 0.735 | 0.0047 | 0.333 |
| p_gm_platt_xfer | -0.0006 | 0.0157 | 0.342 [0.229, 0.463] | 0.474 | 0.0001 | 0.754 |
| seq_len_lr_xfer | 0.0132 | -0.0031 | 0.489 [0.348, 0.679] | 0.588 | 0.7835 | 0.579 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -2.92, R→W 9.28; flip AUROC from length increase alone 0.633 [0.464, 0.844].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 59 | 8 | 0.282 | 0.750 |
| advising_boolean | 222 | 47 | 0.301 | 0.787 |
| advising_count | 108 | 2 | 0.764 | 0.000 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [0.043, 0.750] | [0.000, 1.000] | [0.000, 0.979] | [0.235, 1.000] |
| advising_boolean | [0.175, 0.405] | [0.278, 0.639] | [0.251, 0.593] | [0.572, 0.968] |
| advising_count | [0.639, 0.899] | [0.774, 0.939] | [0.731, 0.932] | [0.065, 1.000] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (161 clean-correct pairs, 9 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.339 | 0.399 [0.276, 0.549] | 0.254 |
| p_min | 0.639 | 0.602 [0.456, 0.716] | 0.599 |
| seq_logprob | 0.465 | 0.377 [0.260, 0.518] | 0.212 |
| neg_entropy | 0.403 | 0.467 [0.285, 0.637] | 0.270 |
| p_gm_platt | 0.341 | 0.375 [0.262, 0.512] | 0.284 |
| seq_platt | 0.473 | 0.401 [0.281, 0.552] | 0.225 |
| seq_len_lr | 0.435 | 0.412 [0.287, 0.567] | 0.263 |
| probe_lr | 0.783 | 0.775 [0.604, 0.947] | 0.693 |
| probe_mlp | 0.731 | 0.731 [0.537, 0.938] | 0.681 |
| probe_lr_xfer | 0.617 | 0.564 [0.413, 0.715] | 0.642 |
| p_gm_platt_xfer | 0.342 | 0.387 [0.267, 0.531] | 0.270 |
| seq_len_lr_xfer | 0.489 | 0.392 [0.275, 0.532] | 0.206 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.847, perturbed 0.862. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.824 | 0.823 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.824 | 0.823 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.824 | 0.823 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.824 | 0.823 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.748 | 0.777 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.748 | 0.777 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.748 | 0.777 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.748 | 0.777 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.824 | 0.823 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.824 | 0.823 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.824 | 0.823 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.824 | 0.823 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.822 | 0.824 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.822 | 0.824 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.822 | 0.824 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.822 | 0.824 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.834 | 0.828 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.834 | 0.828 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.834 | 0.828 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.834 | 0.828 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.833 | 0.836 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.833 | 0.836 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.833 | 0.836 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.833 | 0.836 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.861 | 0.865 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.861 | 0.865 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.861 | 0.865 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.861 | 0.865 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.641 | 0.665 | 0.10 (0.10) | 0.011 | 0.000 | 0.004 | 0.000 |
| probe_lr | 0.641 | 0.665 | 0.20 (0.20) | 0.091 | 0.188 | 0.081 | 0.274 |
| probe_lr | 0.641 | 0.665 | 0.30 (0.30) | 0.114 | 0.300 | 0.094 | 0.321 |
| probe_lr | 0.641 | 0.665 | half_base (0.42) | 0.205 | 0.417 | 0.198 | 0.495 |
| probe_mlp | 0.718 | 0.724 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.718 | 0.724 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.718 | 0.724 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.718 | 0.724 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.799 | 0.827 | 0.10 (0.10) | 0.011 | 0.000 | 0.009 | 0.000 |
| probe_lr_xfer | 0.799 | 0.827 | 0.20 (0.20) | 0.011 | 0.000 | 0.009 | 0.000 |
| probe_lr_xfer | 0.799 | 0.827 | 0.30 (0.30) | 0.011 | 0.000 | 0.009 | 0.000 |
| probe_lr_xfer | 0.799 | 0.827 | half_base (0.42) | 0.017 | 0.333 | 0.013 | 0.294 |
| p_gm_platt_xfer | 0.824 | 0.823 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.824 | 0.823 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.824 | 0.823 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.824 | 0.823 | half_base (0.42) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.819 | 0.826 | 0.10 (0.10) | 0.006 | 0.000 | 0.007 | 0.000 |
| seq_len_lr_xfer | 0.819 | 0.826 | 0.20 (0.20) | 0.006 | 0.000 | 0.007 | 0.000 |
| seq_len_lr_xfer | 0.819 | 0.826 | 0.30 (0.30) | 0.006 | 0.000 | 0.007 | 0.000 |
| seq_len_lr_xfer | 0.819 | 0.826 | half_base (0.42) | 0.017 | 0.333 | 0.023 | 0.600 |

Figures: `figures/`.
