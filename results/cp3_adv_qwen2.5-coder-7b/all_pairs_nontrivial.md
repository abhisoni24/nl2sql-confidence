# cp3_adv_qwen2.5-coder-7b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.024; 807 ordered clean-correct pairs from 11 queries, 411 flips. Output-length increase alone: 0.464.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.559 [0.43, 0.69] |
| p_min | 0.553 [0.47, 0.67] |
| seq_logprob | 0.588 [0.44, 0.72] |
| neg_entropy | 0.532 [0.39, 0.67] |
| p_gm_platt | 0.560 [0.48, 0.63] |
| seq_len_lr | 0.594 [0.45, 0.73] |
| probe_lr | 0.564 [0.36, 0.66] |
| probe_mlp | 0.408 [0.19, 0.60] |
| probe_lr_xfer | 0.545 [0.35, 0.71] |
