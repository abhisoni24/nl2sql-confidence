# cp3_adv_qwen2.5-coder-3b: all-pairs flip analysis (label ts_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.012; 406 ordered clean-correct pairs from 5 queries, 110 flips. Output-length increase alone: 0.294.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.610 [0.39, 0.74] |
| p_min | 0.529 [0.39, 0.70] |
| seq_logprob | 0.334 [0.04, 0.98] |
| neg_entropy | 0.643 [0.39, 0.81] |
| p_gm_platt | 0.571 [0.39, 0.70] |
| seq_len_lr | 0.306 [0.03, 0.90] |
| probe_lr | 0.580 [0.51, 0.91] |
| probe_mlp | 0.594 [0.36, 0.76] |
| probe_lr_xfer | 0.845 [0.66, 0.95] |
