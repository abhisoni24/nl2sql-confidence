# cp3_adv_qwen2.5-coder-7b: all-pairs flip analysis

2823 questions, accuracy 0.090; 3718 ordered clean-correct pairs from 44 queries, 1470 flips. Output-length increase alone: 0.588.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.683 [0.61, 0.75] |
| p_min | 0.612 [0.57, 0.66] |
| seq_logprob | 0.704 [0.63, 0.78] |
| neg_entropy | 0.669 [0.59, 0.75] |
| p_gm_platt | 0.673 [0.62, 0.73] |
| seq_len_lr | 0.705 [0.63, 0.78] |
| probe_lr | 0.692 [0.64, 0.75] |
| probe_mlp | 0.666 [0.57, 0.76] |
| probe_lr_xfer | 0.587 [0.52, 0.66] |
