# cp3_adv_qwen2.5-coder-1.5b: auto-generated results summary (label `ts_ok`)

Model `Qwen/Qwen2.5-Coder-1.5B-Instruct` (rev `2e1fd397`), greedy decoding. Sets: advising_rows, advising_count, advising_boolean. Seed 42. 95% CIs: cluster bootstrap over `spider_qid`, 1000 resamples. Every number below is computed by `scripts/analyze.py`.

## 1. Robustness (pair level)

| set | pairs | EX clean | EX perturbed | drop (pts) | R→W | W→R | McNemar p |
|---|---|---|---|---|---|---|---|
| advising_rows | 1957 | 0.0% | 0.3% | -0.3 | 0 | 6 | 0.0312 |
| advising_boolean | 375 | 30.9% | 28.0% | 2.9 | 50 | 39 | 0.289 |
| advising_count | 315 | 9.8% | 9.2% | 0.6 | 17 | 15 | 0.86 |
| **pooled** | 2647 | 5.6% | 5.3% | 0.3 | 67 | 60 | 0.595 |

Pooled drop 95% CI: [-1.8, 2.5] pts (176 distinct clean questions). Identical SQL for both twins in 8.3% of pairs. No closing fence (cap or loop guard): clean 5.8%, perturbed 4.9%. Execution errors: clean 56.3%, perturbed 60.5%.

## 2. Discrimination: AUROC (correct vs wrong), pooled

| confidence | clean [95% CI] | perturbed [95% CI] |
|---|---|---|
| p_gm | 0.387 [0.273, 0.512] | 0.427 [0.345, 0.511] |
| p_min | 0.535 [0.375, 0.703] | 0.554 [0.483, 0.642] |
| seq_logprob | 0.352 [0.241, 0.479] | 0.487 [0.398, 0.589] |
| neg_entropy | 0.367 [0.261, 0.481] | 0.400 [0.316, 0.488] |
| p_gm_platt | 0.499 [0.377, 0.639] | 0.485 [0.390, 0.589] |
| seq_platt | 0.285 [0.135, 0.471] | 0.403 [0.285, 0.550] |
| seq_len_lr | 0.336 [0.194, 0.511] | 0.486 [0.366, 0.619] |
| probe_lr | 0.920 [0.791, 0.995] | 0.903 [0.811, 0.974] |
| probe_mlp | 0.816 [0.597, 0.970] | 0.823 [0.682, 0.935] |
| probe_lr_xfer | 0.566 [0.389, 0.739] | 0.567 [0.502, 0.631] |
| p_gm_platt_xfer | 0.387 [0.273, 0.512] | 0.427 [0.345, 0.511] |
| seq_len_lr_xfer | 0.356 [0.244, 0.482] | 0.498 [0.408, 0.601] |

## 3. Calibration, pooled

| confidence | side | mean conf | accuracy | ECE | Brier |
|---|---|---|---|---|---|
| p_gm | clean | 0.849 | 0.056 | 0.794 | 0.686 |
| p_gm | perturbed | 0.850 | 0.053 | 0.798 | 0.689 |
| p_gm_platt | clean | 0.062 | 0.056 | 0.006 | 0.053 |
| p_gm_platt | perturbed | 0.062 | 0.053 | 0.009 | 0.051 |
| seq_platt | clean | 0.062 | 0.056 | 0.007 | 0.054 |
| seq_platt | perturbed | 0.062 | 0.053 | 0.009 | 0.051 |
| seq_len_lr | clean | 0.063 | 0.056 | 0.007 | 0.054 |
| seq_len_lr | perturbed | 0.062 | 0.053 | 0.009 | 0.051 |
| probe_lr | clean | 0.043 | 0.056 | 0.032 | 0.034 |
| probe_lr | perturbed | 0.038 | 0.053 | 0.023 | 0.035 |
| probe_mlp | clean | 0.060 | 0.056 | 0.040 | 0.048 |
| probe_mlp | perturbed | 0.053 | 0.053 | 0.015 | 0.039 |
| probe_lr_xfer | clean | 0.081 | 0.056 | 0.052 | 0.064 |
| probe_lr_xfer | perturbed | 0.115 | 0.053 | 0.089 | 0.083 |
| p_gm_platt_xfer | clean | 0.539 | 0.056 | 0.484 | 0.293 |
| p_gm_platt_xfer | perturbed | 0.540 | 0.053 | 0.487 | 0.293 |
| seq_len_lr_xfer | clean | 0.095 | 0.056 | 0.107 | 0.076 |
| seq_len_lr_xfer | perturbed | 0.092 | 0.053 | 0.073 | 0.066 |

## 4. Core test: does confidence drop when a rewrite breaks a correct answer?

Among 147 clean-correct pairs, 67 flip to wrong (R→W).

| confidence | mean Δ R→R | mean Δ R→W | flip AUROC from −Δ [95% CI] | flip AUROC from perturbed conf | Mann-Whitney p | blind-spot rate |
|---|---|---|---|---|---|---|
| p_gm | -0.0036 | -0.0021 | 0.486 [0.325, 0.701] | 0.395 | 0.7690 | 0.478 |
| p_min | -0.0101 | -0.0443 | 0.606 [0.429, 0.734] | 0.535 | 0.0270 | 0.373 |
| seq_logprob | 0.8730 | 0.3177 | 0.516 [0.337, 0.705] | 0.357 | 0.7454 | 0.612 |
| neg_entropy | -0.0175 | -0.0042 | 0.450 [0.288, 0.668] | 0.387 | 0.2964 | 0.537 |
| p_gm_platt | -0.0002 | 0.0002 | 0.504 [0.306, 0.660] | 0.476 | 0.9334 | 0.522 |
| seq_platt | 0.0023 | 0.0014 | 0.532 [0.352, 0.710] | 0.288 | 0.5122 | 0.612 |
| seq_len_lr | 0.0032 | 0.0044 | 0.479 [0.294, 0.696] | 0.415 | 0.6561 | 0.582 |
| probe_lr | 0.0134 | -0.4323 | 0.868 [0.775, 0.960] | 0.848 | 0.0000 | 0.030 |
| probe_mlp | 0.0237 | -0.2194 | 0.713 [0.558, 0.879] | 0.745 | 0.0000 | 0.239 |
| probe_lr_xfer | 0.0379 | 0.0673 | 0.465 [0.289, 0.708] | 0.453 | 0.4635 | 0.522 |
| p_gm_platt_xfer | -0.0017 | -0.0003 | 0.482 [0.323, 0.693] | 0.395 | 0.7103 | 0.478 |
| seq_len_lr_xfer | 0.0147 | 0.0440 | 0.433 [0.267, 0.633] | 0.371 | 0.1644 | 0.657 |

Blind-spot rate = share of R→W flips whose confidence did not decrease. Length control: mean Δ output tokens R→R -2.84, R→W -2.27; flip AUROC from length increase alone 0.502 [0.303, 0.722].

## 5. Flip detection by perturbation set (E4), primary score

| set | clean-correct | flips | flip AUROC (p_gm) | blind-spot rate |
|---|---|---|---|---|
| advising_rows | 0 | 0 | n/a | n/a |
| advising_boolean | 116 | 50 | 0.560 | 0.440 |
| advising_count | 31 | 17 | 0.202 | 0.588 |

Per-set flip AUROC 95% CIs (cluster bootstrap):

| set | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|
| advising_rows | [n/a, n/a] | [n/a, n/a] | [n/a, n/a] | [n/a, n/a] |
| advising_boolean | [0.377, 0.754] | [0.271, 0.731] | [0.229, 0.602] | [0.810, 0.979] |
| advising_count | [0.202, 0.542] | [0.504, 0.667] | [0.458, 0.800] | [0.767, 1.000] |

## 6. Length control (CP3)

Length-matched pairs: |Δ output tokens| <= 2 (38 clean-correct pairs, 12 flips).

| confidence | flip AUROC from −Δ | length-residualized [95% CI] | length-matched |
|---|---|---|---|
| p_gm | 0.486 | 0.498 [0.332, 0.683] | 0.433 |
| p_min | 0.606 | 0.612 [0.445, 0.738] | 0.638 |
| seq_logprob | 0.516 | 0.537 [0.364, 0.719] | 0.452 |
| neg_entropy | 0.450 | 0.468 [0.308, 0.670] | 0.474 |
| p_gm_platt | 0.504 | 0.504 [0.325, 0.670] | 0.548 |
| seq_platt | 0.532 | 0.536 [0.364, 0.706] | 0.481 |
| seq_len_lr | 0.479 | 0.435 [0.294, 0.589] | 0.622 |
| probe_lr | 0.868 | 0.872 [0.786, 0.960] | 0.811 |
| probe_mlp | 0.713 | 0.711 [0.550, 0.885] | 0.715 |
| probe_lr_xfer | 0.465 | 0.450 [0.267, 0.675] | 0.343 |
| p_gm_platt_xfer | 0.482 | 0.495 [0.331, 0.681] | 0.423 |
| seq_len_lr_xfer | 0.433 | 0.385 [0.244, 0.563] | 0.423 |

## 7. Selective prediction: threshold chosen on clean, applied to perturbed (CP3)

Base risk (error rate) clean 0.943, perturbed 0.947. AURC = area under the risk-coverage curve (lower is better).

| confidence | AURC clean | AURC perturbed | target risk | coverage clean | risk clean | coverage perturbed | risk perturbed |
|---|---|---|---|---|---|---|---|
| p_gm | 0.969 | 0.962 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.969 | 0.962 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.969 | 0.962 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm | 0.969 | 0.962 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.942 | 0.938 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.942 | 0.938 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.942 | 0.938 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_min | 0.942 | 0.938 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.972 | 0.944 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.972 | 0.944 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.972 | 0.944 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_logprob | 0.972 | 0.944 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.971 | 0.964 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.971 | 0.964 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.971 | 0.964 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| neg_entropy | 0.971 | 0.964 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.953 | 0.956 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.953 | 0.956 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.953 | 0.956 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt | 0.953 | 0.956 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.972 | 0.957 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.972 | 0.957 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.972 | 0.957 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_platt | 0.972 | 0.957 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.969 | 0.951 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.969 | 0.951 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.969 | 0.951 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr | 0.969 | 0.951 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| probe_lr | 0.817 | 0.835 | 0.10 (0.10) | 0.006 | 0.000 | 0.007 | 0.167 |
| probe_lr | 0.817 | 0.835 | 0.20 (0.20) | 0.006 | 0.000 | 0.007 | 0.167 |
| probe_lr | 0.817 | 0.835 | 0.30 (0.30) | 0.040 | 0.286 | 0.019 | 0.360 |
| probe_lr | 0.817 | 0.835 | half_base (0.47) | 0.097 | 0.471 | 0.074 | 0.558 |
| probe_mlp | 0.850 | 0.857 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.850 | 0.857 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.850 | 0.857 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_mlp | 0.850 | 0.857 | half_base (0.47) | 0.028 | 0.400 | 0.023 | 0.355 |
| probe_lr_xfer | 0.942 | 0.940 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.942 | 0.940 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.942 | 0.940 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| probe_lr_xfer | 0.942 | 0.940 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.969 | 0.962 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.969 | 0.962 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.969 | 0.962 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| p_gm_platt_xfer | 0.969 | 0.962 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.972 | 0.943 | 0.10 (0.10) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.972 | 0.943 | 0.20 (0.20) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.972 | 0.943 | 0.30 (0.30) | 0.000 | n/a | 0.000 | n/a |
| seq_len_lr_xfer | 0.972 | 0.943 | half_base (0.47) | 0.000 | n/a | 0.000 | n/a |

Figures: `figures/`.
