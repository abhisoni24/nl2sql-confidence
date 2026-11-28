# Advising: test-suite check (Zhong et al., 2020)

Accuracy over all Advising questions. ts_union: must also match on all 532 released Advising variants. Per-query suite: only questions whose gold query is in the released test pickle.

| run | exec_ok | ts_union | drop (pts) | per-query: queries / questions | exec_ok | ts_pq |
|---|---|---|---|---|---|---|
| cp3_adv_deepseek-coder-6.7b | 9.1% | 8.1% | 1.0 | 22 / 351 | 0.9% | 0.9% |
| cp3_adv_qwen2.5-coder-0.5b | 0.0% | 0.0% | 0.0 | 22 / 351 | 0.0% | 0.0% |
| cp3_adv_qwen2.5-coder-1.5b | 6.2% | 5.3% | 0.9 | 22 / 351 | 0.0% | 0.0% |
| cp3_adv_qwen2.5-coder-14b | 15.0% | 13.9% | 1.1 | 22 / 351 | 2.8% | 2.8% |
| cp3_adv_qwen2.5-coder-3b | 7.9% | 7.4% | 0.5 | 22 / 351 | 2.3% | 2.3% |
| cp3_adv_qwen2.5-coder-7b | 9.0% | 8.0% | 1.0 | 22 / 351 | 3.1% | 3.1% |
| cp3_ft_std_adv_qwen2.5-coder-1.5b | 4.6% | 4.5% | 0.0 | 22 / 351 | 1.1% | 1.1% |
| cp3_ft_syn_adv_qwen2.5-coder-1.5b | 5.2% | 5.1% | 0.1 | 22 / 351 | 2.8% | 2.8% |

## All-pairs flip AUROC under both labels (exec_ok → ts_ok)

Same pairs definition as FINAL_SUMMARY 5b; ts_ok = exec_ok and match on all 532 released Advising test-suite variants.

| model | pairs (exec → ts) | flips (exec → ts) | p_gm | seq_logprob | seq_len_lr | probe_lr |
|---|---|---|---|---|---|---|
| Qwen 1.5B | 2630 → 2320 | 1226 → 1090 | 0.471 → 0.479 [0.42, 0.54] | 0.524 → 0.513 [0.43, 0.60] | 0.546 → 0.534 [0.44, 0.63] | 0.778 → 0.794 [0.73, 0.86] |
| Qwen 3B | 3330 → 3141 | 1062 → 929 | 0.538 → 0.548 [0.46, 0.65] | 0.608 → 0.615 [0.50, 0.72] | 0.591 → 0.589 [0.47, 0.69] | 0.656 → 0.675 [0.62, 0.72] |
| Qwen 7B | 3718 → 3285 | 1470 → 1273 | 0.683 → 0.703 [0.62, 0.78] | 0.704 → 0.730 [0.65, 0.80] | 0.705 → 0.723 [0.65, 0.79] | 0.692 → 0.739 [0.68, 0.81] |
| DeepSeek 6.7B | 3743 → 3364 | 1257 → 1088 | 0.673 → 0.720 [0.66, 0.78] | 0.657 → 0.664 [0.56, 0.76] | 0.646 → 0.654 [0.56, 0.75] | 0.736 → 0.740 [0.66, 0.82] |
| Qwen 14B | 6196 → 5810 | 938 → 774 | 0.544 → 0.495 [0.39, 0.62] | 0.574 → 0.545 [0.41, 0.69] | 0.556 → 0.523 [0.41, 0.66] | 0.658 → 0.705 [0.60, 0.81] |
| Qwen 1.5B LoRA std | 1798 → 1783 | 826 → 811 | 0.500 → 0.500 [0.42, 0.58] | 0.543 → 0.551 [0.45, 0.66] | 0.548 → 0.557 [0.44, 0.68] | 0.670 → 0.666 [0.57, 0.78] |
| Qwen 1.5B LoRA syn | 2044 → 2010 | 980 → 946 | 0.403 → 0.411 [0.31, 0.52] | 0.587 → 0.588 [0.49, 0.69] | 0.640 → 0.633 [0.51, 0.75] | 0.649 → 0.659 [0.55, 0.76] |

Largest change in any all-pairs flip AUROC above: 0.050. Anchor-based Advising flip AUROCs (analysis_ts_ok/) move more (for example DeepSeek p_gm 0.586 → 0.780 with 97 → 69 flips), which is another reason the all-pairs numbers are the main Advising result.
