# cp3_ft_syn_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.051; 2010 ordered clean-correct pairs from 27 queries, 946 flips. Output-length increase alone: 0.696.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.411 [0.31, 0.52] |
| p_min | 0.619 [0.55, 0.69] |
| seq_logprob | 0.588 [0.49, 0.69] |
| neg_entropy | 0.397 [0.28, 0.52] |
| p_gm_platt | 0.380 [0.28, 0.48] |
| seq_len_lr | 0.633 [0.51, 0.75] |
| probe_lr | 0.659 [0.55, 0.76] |
| probe_mlp | 0.588 [0.45, 0.73] |
| probe_lr_xfer | 0.567 [0.47, 0.67] |
