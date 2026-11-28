# cp3_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label ts_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.003; 100 ordered clean-correct pairs from 2 queries, 86 flips. Output-length increase alone: 0.535.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.614 [0.53, 0.72] |
| p_min | 0.447 [0.42, 0.45] |
| seq_logprob | 0.565 [0.11, 1.00] |
| neg_entropy | 0.724 [0.67, 0.72] |
| p_gm_platt | 0.389 [0.28, 0.47] |
| seq_len_lr | 0.512 [0.00, 0.92] |
| probe_lr | 0.516 [0.07, 1.00] |
| probe_mlp | 0.778 [0.75, 0.97] |
| probe_lr_xfer | 0.932 [0.75, 1.00] |
