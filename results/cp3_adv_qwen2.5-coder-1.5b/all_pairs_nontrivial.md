# cp3_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.003; 115 ordered clean-correct pairs from 2 queries, 93 flips. Output-length increase alone: 0.560.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.527 [0.53, 0.55] |
| p_min | 0.526 [0.42, 0.57] |
| seq_logprob | 0.619 [0.11, 1.00] |
| neg_entropy | 0.594 [0.55, 0.67] |
| p_gm_platt | 0.474 [0.45, 0.47] |
| seq_len_lr | 0.545 [0.00, 0.92] |
| probe_lr | 0.475 [0.07, 1.00] |
| probe_mlp | 0.805 [0.75, 1.00] |
| probe_lr_xfer | 0.883 [0.75, 0.99] |
