# cp3_adv_qwen2.5-coder-3b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.074; 3141 ordered clean-correct pairs from 28 queries, 929 flips. Output-length increase alone: 0.548.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.548 [0.46, 0.65] |
| p_min | 0.600 [0.52, 0.68] |
| seq_logprob | 0.615 [0.50, 0.72] |
| neg_entropy | 0.545 [0.45, 0.64] |
| p_gm_platt | 0.563 [0.47, 0.65] |
| seq_len_lr | 0.589 [0.47, 0.69] |
| probe_lr | 0.675 [0.62, 0.72] |
| probe_mlp | 0.608 [0.53, 0.68] |
| probe_lr_xfer | 0.691 [0.60, 0.78] |
