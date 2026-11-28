# cp3_ft_syn_adv_qwen2.5-coder-1.5b: all-pairs flip analysis (label exec_ok, 36 trivial-answer queries excluded)

2286 questions, accuracy 0.013; 395 ordered clean-correct pairs from 5 queries, 65 flips. Output-length increase alone: 0.938.

| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |
|---|---|
| p_gm | 0.485 [0.13, 0.90] |
| p_min | 0.574 [0.23, 0.91] |
| seq_logprob | 0.763 [0.55, 1.00] |
| neg_entropy | 0.466 [0.08, 0.92] |
| p_gm_platt | 0.185 [0.02, 0.38] |
| seq_len_lr | 0.938 [0.87, 1.00] |
| probe_lr | 0.569 [0.30, 0.87] |
| probe_mlp | 0.538 [0.22, 0.85] |
| probe_lr_xfer | 0.890 [0.77, 1.00] |
