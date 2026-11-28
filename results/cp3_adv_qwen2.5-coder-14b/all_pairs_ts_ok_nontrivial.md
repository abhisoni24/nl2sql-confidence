# cp3_adv_qwen2.5-coder-14b: all-pairs flip analysis (label ts_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.029; 1030 ordered clean-correct pairs from 6 queries, 194 flips. Output-length increase alone: 0.666.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.601 [0.25, 0.87] |
| p_min | 0.647 [0.51, 0.75] |
| seq_logprob | 0.683 [0.21, 1.00] |
| neg_entropy | 0.595 [0.20, 0.88] |
| p_gm_platt | 0.610 [0.31, 0.82] |
| seq_len_lr | 0.631 [0.24, 0.90] |
| probe_lr | 0.551 [0.35, 0.73] |
| probe_mlp | 0.423 [0.23, 0.75] |
| probe_lr_xfer | 0.500 [0.35, 0.78] |
