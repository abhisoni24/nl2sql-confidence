# cp3_adv_deepseek-coder-6.7b: all-pairs flip analysis

2823 questions, accuracy 0.091; 3743 ordered clean-correct pairs from 37 queries, 1257 flips. Output-length increase alone: 0.555.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.673 [0.60, 0.74] |
| p_min | 0.650 [0.59, 0.72] |
| seq_logprob | 0.657 [0.56, 0.75] |
| neg_entropy | 0.672 [0.59, 0.75] |
| p_gm_platt | 0.647 [0.58, 0.71] |
| seq_len_lr | 0.646 [0.56, 0.73] |
| probe_lr | 0.736 [0.68, 0.80] |
| probe_mlp | 0.729 [0.65, 0.80] |
| probe_lr_xfer | 0.593 [0.52, 0.67] |
