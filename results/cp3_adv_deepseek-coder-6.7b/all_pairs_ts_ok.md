# cp3_adv_deepseek-coder-6.7b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.081; 3364 ordered clean-correct pairs from 31 queries, 1088 flips. Output-length increase alone: 0.543.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.720 [0.66, 0.78] |
| p_min | 0.640 [0.57, 0.72] |
| seq_logprob | 0.664 [0.56, 0.76] |
| neg_entropy | 0.730 [0.66, 0.80] |
| p_gm_platt | 0.682 [0.63, 0.74] |
| seq_len_lr | 0.654 [0.56, 0.75] |
| probe_lr | 0.740 [0.66, 0.82] |
| probe_mlp | 0.714 [0.62, 0.81] |
| probe_lr_xfer | 0.593 [0.50, 0.68] |
