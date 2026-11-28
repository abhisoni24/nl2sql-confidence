# cp3_ft_syn_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label ts_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.012; 361 ordered clean-correct pairs from 3 queries, 31 flips. Output-length increase alone: 1.000.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.844 [0.56, 1.00] |
| p_min | 0.853 [0.59, 1.00] |
| seq_logprob | 1.000 [1.00, 1.00] |
| neg_entropy | 0.864 [0.63, 1.00] |
| p_gm_platt | 0.167 [0.00, 0.46] |
| seq_len_lr | 1.000 [1.00, 1.00] |
| probe_lr | 0.781 [0.44, 1.00] |
| probe_mlp | 0.737 [0.34, 1.00] |
| probe_lr_xfer | 1.000 [1.00, 1.00] |
