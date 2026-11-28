# cp3_adv_deepseek-coder-6.7b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.021; 811 ordered clean-correct pairs from 5 queries, 235 flips. Output-length increase alone: 0.886.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.565 [0.40, 0.72] |
| p_min | 0.742 [0.66, 0.81] |
| seq_logprob | 0.873 [0.72, 0.98] |
| neg_entropy | 0.576 [0.32, 0.79] |
| p_gm_platt | 0.577 [0.43, 0.69] |
| seq_len_lr | 0.837 [0.69, 0.96] |
| probe_lr | 0.867 [0.78, 0.97] |
| probe_mlp | 0.558 [0.32, 0.85] |
| probe_lr_xfer | 0.826 [0.65, 0.94] |
