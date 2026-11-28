# cp3_adv_qwen2.5-coder-14b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.139; 5810 ordered clean-correct pairs from 34 queries, 774 flips. Output-length increase alone: 0.609.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.495 [0.39, 0.62] |
| p_min | 0.579 [0.51, 0.65] |
| seq_logprob | 0.545 [0.41, 0.69] |
| neg_entropy | 0.500 [0.38, 0.64] |
| p_gm_platt | 0.495 [0.39, 0.63] |
| seq_len_lr | 0.523 [0.41, 0.66] |
| probe_lr | 0.705 [0.60, 0.81] |
| probe_mlp | 0.691 [0.57, 0.82] |
| probe_lr_xfer | 0.617 [0.53, 0.70] |
