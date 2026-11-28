# cp3_adv_deepseek-coder-6.7b: all-pairs flip analysis (label ts_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.018; 727 ordered clean-correct pairs from 4 queries, 181 flips. Output-length increase alone: 0.891.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.657 [0.58, 0.74] |
| p_min | 0.766 [0.66, 0.84] |
| seq_logprob | 0.880 [0.67, 1.00] |
| neg_entropy | 0.712 [0.59, 0.82] |
| p_gm_platt | 0.636 [0.56, 0.72] |
| seq_len_lr | 0.840 [0.64, 0.99] |
| probe_lr | 0.858 [0.74, 1.00] |
| probe_mlp | 0.486 [0.22, 0.88] |
| probe_lr_xfer | 0.841 [0.60, 1.00] |
