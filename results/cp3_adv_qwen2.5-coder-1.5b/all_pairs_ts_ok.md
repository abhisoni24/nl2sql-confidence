# cp3_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label ts_ok)

2823 questions, accuracy 0.053; 2320 ordered clean-correct pairs from 25 queries, 1090 flips. Output-length increase alone: 0.540.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.479 [0.42, 0.54] |
| p_min | 0.548 [0.49, 0.60] |
| seq_logprob | 0.513 [0.43, 0.60] |
| neg_entropy | 0.479 [0.42, 0.54] |
| p_gm_platt | 0.523 [0.46, 0.58] |
| seq_len_lr | 0.534 [0.44, 0.63] |
| probe_lr | 0.794 [0.73, 0.86] |
| probe_mlp | 0.754 [0.68, 0.82] |
| probe_lr_xfer | 0.497 [0.43, 0.58] |
