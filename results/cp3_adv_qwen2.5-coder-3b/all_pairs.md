# cp3_adv_qwen2.5-coder-3b: all-pairs flip analysis

2823 questions, accuracy 0.079; 3330 ordered clean-correct pairs from 33 queries, 1062 flips. Output-length increase alone: 0.557.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.538 [0.46, 0.62] |
| p_min | 0.575 [0.50, 0.65] |
| seq_logprob | 0.608 [0.50, 0.70] |
| neg_entropy | 0.537 [0.45, 0.62] |
| p_gm_platt | 0.552 [0.47, 0.63] |
| seq_len_lr | 0.591 [0.48, 0.69] |
| probe_lr | 0.656 [0.60, 0.71] |
| probe_mlp | 0.603 [0.53, 0.68] |
| probe_lr_xfer | 0.685 [0.61, 0.77] |
