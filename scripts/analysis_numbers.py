"""Recompute the numbers quoted in the paper's Analysis section that are not in a table.

    python scripts/analysis_numbers.py --results results --data data/processed

Prints each number next to the sentence it supports (Section V), so a reader can check them.
Everything else in the paper comes from results/final/FINAL_SUMMARY.md,
results/final/advising_test_suite.md and results/cp2_summary/<label>/CP2_SUMMARY.md.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def rd(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results")
    ap.add_argument("--data", default="data/processed")
    a = ap.parse_args()
    R, D = Path(a.results), Path(a.data)

    # V-A: token confidence vs probe on flips (Qwen 7B, Dr.Spider, single-database label).
    run = "cp2_e1_qwen2.5-coder-7b"
    lab = {r["uid"]: r for r in rd(R / run / "labeled.jsonl")}
    sc = {r["uid"]: r for r in rd(R / run / "scores_augment.jsonl")}
    pairs = [p for p in rd(D / run / "pairs.jsonl") if lab[p["clean_uid"]]["exec_ok"]]
    flips = [p for p in pairs if not lab[p["perturbed_uid"]]["exec_ok"]]
    stays = [p for p in pairs if lab[p["perturbed_uid"]]["exec_ok"]]
    d = lambda ps, k, s: np.array([s[p["perturbed_uid"]][k] - s[p["clean_uid"]][k] for p in ps])
    dpf = d(flips, "p_gm", lab)
    print("V-A  flips with |delta p_gm| < 0.02:", f"{np.mean(np.abs(dpf) < 0.02):.3f}")
    print("V-A  broken answers with p_gm > 0.9:",
          f"{np.mean([lab[p['perturbed_uid']]['p_gm'] > 0.9 for p in flips]):.3f}",
          "| answers that stay right:",
          f"{np.mean([lab[p['perturbed_uid']]['p_gm'] > 0.9 for p in stays]):.3f}")
    dqf, dqs = d(flips, "probe_lr", sc), d(stays, "probe_lr", sc)
    print("V-A  probe median change, stays right / flips:",
          f"{np.median(dqs):.3f} / {np.median(dqf):.3f}",
          "| flips with probe change >= 0:", f"{np.mean(dqf >= 0):.3f}")

    # V-B: why the threshold fails (Qwen 7B, length-aware baseline).
    m = json.loads((R / run / "analysis_exec_ok" / "metrics.json").read_text())["pooled"]
    hb = m["selective"]["seq_len_lr"]["transfer"]["half_base"]
    print("V-B  error rate original / reworded:",
          f"{1 - m['robustness']['ex_clean']:.3f} / {1 - m['robustness']['ex_pert']:.3f}",
          "| coverage original / reworded:",
          f"{hb['clean']['coverage']:.3f} / {hb['perturbed']['coverage']:.3f}")

    # V-C: sampling agreement on flips (Qwen 7B).
    for e3, greedy, name in (("cp2_e3_qwen2.5-coder-7b", run, "Dr.Spider synonyms"),
                             ("cp3_e3_adv_qwen2.5-coder-7b", "cp3_adv_qwen2.5-coder-7b", "Advising")):
        s = {r["uid"]: r["sc_agree"] for r in rd(R / e3 / "scores_consistency.jsonl")}
        g = {r["uid"]: r for r in rd(R / greedy / "labeled.jsonl")}
        ps = [p for p in rd(D / e3 / "pairs.jsonl")
              if g[p["clean_uid"]]["exec_ok"] and p["clean_uid"] in s and p["perturbed_uid"] in s]
        fl = [p for p in ps if not g[p["perturbed_uid"]]["exec_ok"]]
        print(f"V-C  {name}: flips where all 10 samples agree with the wrong greedy answer:",
              f"{np.mean([s[p['perturbed_uid']] == 1.0 for p in fl]):.3f}",
              "| median agreement on broken answers:",
              f"{np.median([s[p['perturbed_uid']] for p in fl]):.2f}")
        if name == "Advising":
            anchors = sorted({p["clean_uid"] for p in ps})
            ag = [s[u] for u in anchors]
            print(f"V-C  Advising: correct anchors {len(anchors)}, all 10 agree:",
                  sum(x == 1.0 for x in ag), f"| median agreement {np.median(ag):.2f}")

    # V-D: per-set accuracy for the LoRA arms on Dr.Spider (single-database label).
    arms = {"base": "cp2_e1_qwen2.5-coder-1.5b", "std": "cp3_ft_std_drs_qwen2.5-coder-1.5b",
            "syn": "cp3_ft_syn_drs_qwen2.5-coder-1.5b"}
    per = {k: json.loads((R / v / "analysis_exec_ok" / "metrics.json").read_text())["per_set"]
           for k, v in arms.items()}
    print("V-D  per set: original -> reworded accuracy (drop in points)")
    for st in per["base"]:
        cells = []
        for k in arms:
            rb = per[k][st]["robustness"]
            cells.append(f"{k} {100 * rb['ex_clean']:.0f}->{100 * rb['ex_pert']:.0f} "
                         f"({rb['ex_drop_pts']:.1f})")
        print(f"     {st:18s} " + "  ".join(cells))


if __name__ == "__main__":
    main()
