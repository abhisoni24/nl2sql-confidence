# cp3_adv_qwen2.5-coder-7b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.080; 3285 ordered clean-correct pairs from 37 queries, 1273 flips. Output-length increase alone: 0.601.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.703 [0.62, 0.78] |
| p_min | 0.618 [0.57, 0.67] |
| seq_logprob | 0.730 [0.65, 0.80] |
| neg_entropy | 0.696 [0.61, 0.78] |
| p_gm_platt | 0.697 [0.64, 0.75] |
| seq_len_lr | 0.723 [0.65, 0.79] |
| probe_lr | 0.739 [0.68, 0.81] |
| probe_mlp | 0.716 [0.63, 0.80] |
| probe_lr_xfer | 0.621 [0.55, 0.69] |
