# cp3_ft_std_adv_qwen2.5-coder-1.5b: all-pairs flip analysis

2823 questions, accuracy 0.046; 1798 ordered clean-correct pairs from 28 queries, 826 flips. Output-length increase alone: 0.548.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.500 [0.42, 0.59] |
| p_min | 0.570 [0.48, 0.67] |
| seq_logprob | 0.543 [0.44, 0.64] |
| neg_entropy | 0.494 [0.41, 0.58] |
| p_gm_platt | 0.497 [0.42, 0.58] |
| seq_len_lr | 0.548 [0.42, 0.67] |
| probe_lr | 0.670 [0.58, 0.78] |
| probe_mlp | 0.660 [0.57, 0.76] |
| probe_lr_xfer | 0.693 [0.61, 0.78] |
