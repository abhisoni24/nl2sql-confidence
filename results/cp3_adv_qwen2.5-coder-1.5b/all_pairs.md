# cp3_adv_qwen2.5-coder-1.5b: all-pairs flip analysis

2823 questions, accuracy 0.062; 2630 ordered clean-correct pairs from 28 queries, 1226 flips. Output-length increase alone: 0.554.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.471 [0.42, 0.53] |
| p_min | 0.555 [0.50, 0.61] |
| seq_logprob | 0.524 [0.45, 0.61] |
| neg_entropy | 0.470 [0.41, 0.52] |
| p_gm_platt | 0.531 [0.47, 0.59] |
| seq_len_lr | 0.546 [0.45, 0.64] |
| probe_lr | 0.778 [0.72, 0.85] |
| probe_mlp | 0.743 [0.68, 0.81] |
| probe_lr_xfer | 0.506 [0.44, 0.58] |
