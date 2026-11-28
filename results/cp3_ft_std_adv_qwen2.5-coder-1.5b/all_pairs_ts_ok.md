# cp3_ft_std_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.045; 1783 ordered clean-correct pairs from 27 queries, 811 flips. Output-length increase alone: 0.557.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.500 [0.42, 0.58] |
| p_min | 0.578 [0.48, 0.67] |
| seq_logprob | 0.551 [0.45, 0.66] |
| neg_entropy | 0.490 [0.41, 0.57] |
| p_gm_platt | 0.497 [0.41, 0.58] |
| seq_len_lr | 0.557 [0.44, 0.68] |
| probe_lr | 0.666 [0.57, 0.78] |
| probe_mlp | 0.660 [0.55, 0.76] |
| probe_lr_xfer | 0.693 [0.61, 0.78] |
