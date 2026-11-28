# cp3_adv_qwen2.5-coder-14b: all-pairs flip analysis

2823 questions, accuracy 0.150; 6196 ordered clean-correct pairs from 39 queries, 938 flips. Output-length increase alone: 0.595.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.544 [0.44, 0.66] |
| p_min | 0.588 [0.51, 0.67] |
| seq_logprob | 0.574 [0.45, 0.70] |
| neg_entropy | 0.543 [0.43, 0.66] |
| p_gm_platt | 0.534 [0.43, 0.66] |
| seq_len_lr | 0.556 [0.44, 0.67] |
| probe_lr | 0.658 [0.57, 0.75] |
| probe_mlp | 0.704 [0.60, 0.81] |
| probe_lr_xfer | 0.619 [0.54, 0.70] |
