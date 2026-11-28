# cp3_adv_qwen2.5-coder-7b: all-pairs flip analysis (label ts_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.017; 553 ordered clean-correct pairs from 8 queries, 315 flips. Output-length increase alone: 0.494.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.601 [0.37, 0.75] |
| p_min | 0.561 [0.47, 0.68] |
| seq_logprob | 0.659 [0.46, 0.84] |
| neg_entropy | 0.616 [0.37, 0.80] |
| p_gm_platt | 0.602 [0.51, 0.69] |
| seq_len_lr | 0.611 [0.44, 0.71] |
| probe_lr | 0.716 [0.52, 0.86] |
| probe_mlp | 0.567 [0.32, 0.79] |
| probe_lr_xfer | 0.674 [0.51, 0.85] |
