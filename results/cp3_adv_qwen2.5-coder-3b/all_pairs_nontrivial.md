# cp3_adv_qwen2.5-coder-3b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.013; 434 ordered clean-correct pairs from 6 queries, 136 flips. Output-length increase alone: 0.424.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.622 [0.43, 0.74] |
| p_min | 0.495 [0.35, 0.63] |
| seq_logprob | 0.454 [0.12, 0.98] |
| neg_entropy | 0.671 [0.44, 0.82] |
| p_gm_platt | 0.590 [0.43, 0.70] |
| seq_len_lr | 0.436 [0.09, 0.95] |
| probe_lr | 0.521 [0.38, 0.84] |
| probe_mlp | 0.573 [0.39, 0.74] |
| probe_lr_xfer | 0.819 [0.57, 0.92] |
