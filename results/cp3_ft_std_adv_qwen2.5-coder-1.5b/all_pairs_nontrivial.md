# cp3_ft_std_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.010; 331 ordered clean-correct pairs from 4 queries, 77 flips. Output-length increase alone: 0.721.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.580 [0.49, 0.77] |
| p_min | 0.818 [0.60, 0.98] |
| seq_logprob | 0.766 [0.44, 1.00] |
| neg_entropy | 0.625 [0.54, 0.70] |
| p_gm_platt | 0.545 [0.47, 0.72] |
| seq_len_lr | 0.772 [0.45, 1.00] |
| probe_lr | 0.714 [0.50, 1.00] |
| probe_mlp | 0.645 [0.49, 0.86] |
| probe_lr_xfer | 0.802 [0.00, 1.00] |
