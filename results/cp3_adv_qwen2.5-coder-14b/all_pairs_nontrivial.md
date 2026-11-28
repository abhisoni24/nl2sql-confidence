# cp3_adv_qwen2.5-coder-14b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.040; 1326 ordered clean-correct pairs from 10 queries, 298 flips. Output-length increase alone: 0.672.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.656 [0.36, 0.86] |
| p_min | 0.650 [0.45, 0.80] |
| seq_logprob | 0.706 [0.34, 0.93] |
| neg_entropy | 0.643 [0.34, 0.85] |
| p_gm_platt | 0.650 [0.40, 0.82] |
| seq_len_lr | 0.674 [0.37, 0.88] |
| probe_lr | 0.487 [0.33, 0.61] |
| probe_mlp | 0.549 [0.35, 0.79] |
| probe_lr_xfer | 0.596 [0.43, 0.82] |
