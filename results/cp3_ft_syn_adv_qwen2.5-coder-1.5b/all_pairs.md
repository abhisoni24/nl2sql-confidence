# cp3_ft_syn_adv_qwen2.5-coder-1.5b: all-pairs flip analysis

2823 questions, accuracy 0.052; 2044 ordered clean-correct pairs from 29 queries, 980 flips. Output-length increase alone: 0.699.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.403 [0.30, 0.50] |
| p_min | 0.609 [0.54, 0.68] |
| seq_logprob | 0.587 [0.49, 0.69] |
| neg_entropy | 0.389 [0.27, 0.50] |
| p_gm_platt | 0.375 [0.28, 0.47] |
| seq_len_lr | 0.640 [0.52, 0.76] |
| probe_lr | 0.649 [0.54, 0.76] |
| probe_mlp | 0.580 [0.44, 0.72] |
| probe_lr_xfer | 0.574 [0.47, 0.67] |
