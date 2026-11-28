"""CP3 final tables for the paper and talk: results/final/FINAL_SUMMARY.md (+ CSVs).

Collects, from each run's analysis_<label>/metrics.json:
  1. Dr.Spider vs Advising, six models (does the CP2 pattern hold on a new DB and
     human paraphrases?)
  2. Strongest output-probability baseline vs hidden-state probe, with length control
  3. Selective prediction: threshold chosen on clean, applied to perturbed
  4. Probe transfer Dr.Spider -> Advising
  5. Advising anchor-seed robustness
  5b. Advising all-pairs flip analysis (base models and LoRA arms)
  6. LoRA arm: base vs standard vs perturbation-aware fine-tuning (accuracy vs confidence)
  7. E3 sampling agreement vs output probability (Qwen2.5-Coder-7B)
Every number is copied from metrics.json / anchor_robustness.json; nothing is recomputed.

    python scripts/final_summary.py
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from nl2sql_conf.utils import REPO_ROOT, get_logger

log = get_logger("final_summary")
R = REPO_ROOT / "results"
_gate = R / ".cp3" / "gate.json"
_ds = json.loads(_gate.read_text()).get("dataset", "advising") if _gate.exists() else "advising"
DS, DSNAME = ("atis", "ATIS") if _ds == "atis" else ("adv", "Advising")
MODELS = ["qwen2.5-coder-0.5b", "qwen2.5-coder-1.5b", "qwen2.5-coder-3b", "qwen2.5-coder-7b",
          "deepseek-coder-6.7b", "qwen2.5-coder-14b"]
MIN_MATCHED = 10
KEYS = ["p_gm", "seq_logprob", "seq_platt", "seq_len_lr", "probe_lr", "probe_mlp", "probe_lr_xfer"]


def _f(x, nd=3):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{nd}f}"


def load(run: str, label: str) -> dict | None:
    f = R / run / f"analysis_{label}" / "metrics.json"
    return json.loads(f.read_text()) if f.exists() else None


def row(run: str, label: str, keys=KEYS) -> dict:
    m = load(run, label)
    if m is None:
        return {"run": run, "label": label, "missing": True}
    p, ci = m["pooled"], m["bootstrap"]
    rb, fd, disc, cal, sel = (p["robustness"], p["flip_detection"], p["discrimination"],
                              p["calibration"], p.get("selective", {}))
    out = {"run": run, "label": label, "pairs": rb["n_pairs"], "ex_clean": rb["ex_clean"],
           "ex_pert": rb["ex_pert"], "drop_pts": rb["ex_drop_pts"],
           "drop_ci": ci["ex_drop_pts"], "n_flips": fd["n_flips"],
           "len_only": fd["length_control"]["auroc_flip_from_length_increase"],
           "n_flips_matched": fd["length_control"].get("n_flips_matched")}
    for k in keys:
        if k not in fd:
            continue
        out[f"flip_{k}"] = fd[k]["auroc_flip_from_delta"]
        out[f"flip_ci_{k}"] = ci.get(f"auroc_flip_from_delta_{k}")
        out[f"resid_{k}"] = fd[k].get("auroc_flip_len_resid")
        out[f"resid_ci_{k}"] = ci.get(f"auroc_flip_len_resid_{k}")
        # Length-matched AUROC is reported only with >= MIN_MATCHED flips among matched pairs.
        nm = fd["length_control"].get("n_flips_matched")
        out[f"matched_{k}"] = (fd[k].get("auroc_flip_len_matched")
                               if nm is None or nm >= MIN_MATCHED else None)
        out[f"auc_c_{k}"], out[f"auc_p_{k}"] = disc[k]["clean"], disc[k]["perturbed"]
        if k in cal:
            out[f"ece_c_{k}"], out[f"ece_p_{k}"] = cal[k]["clean"]["ece"], cal[k]["perturbed"]["ece"]
        if k in sel:
            hb = sel[k]["transfer"]["half_base"]
            out[f"thr_{k}"] = (hb["target"], hb["clean"]["risk"], hb["clean"]["coverage"],
                               hb["perturbed"]["risk"], hb["perturbed"]["coverage"])
            out[f"aurc_{k}"] = (sel[k]["aurc_clean"], sel[k]["aurc_perturbed"])
    return out


def ci(v) -> str:
    return f"[{_f(v[0], 2)}, {_f(v[1], 2)}]" if v else ""


def section_cross_dataset(lines: list[str]) -> list[dict]:
    rows = []
    lines += [f"## 1. Dr.Spider vs {DSNAME} (label exec_ok; Dr.Spider test-suite numbers in CP2_SUMMARY)", "",
              "| model | dataset | pairs | EX clean | EX reworded | drop pts [95% CI] | flips | flip AUROC p_gm | seq_logprob | seq_len_lr | probe_lr |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        for ds, run in (("Dr.Spider", f"cp2_e1_{m}"), (DSNAME, f"cp3_{DS}_{m}")):
            r = row(run, "exec_ok")
            rows.append({"model": m, "dataset": ds, **r})
            if r.get("missing"):
                lines.append(f"| {m} | {ds} | missing | | | | | | | | |")
                continue
            cells = [f"{_f(r.get(f'flip_{k}'))} {ci(r.get(f'flip_ci_{k}'))}"
                     for k in ("p_gm", "seq_logprob", "seq_len_lr", "probe_lr")]
            lines.append(f"| {m} | {ds} | {r['pairs']} | {100*r['ex_clean']:.1f}% | "
                         f"{100*r['ex_pert']:.1f}% | {r['drop_pts']:.1f} {ci(r['drop_ci'])} | "
                         f"{r['n_flips']} | " + " | ".join(cells) + " |")
    return rows


def section_length(lines: list[str]) -> None:
    lines += ["", "## 2. Strongest output baseline vs probe, with length control (exec_ok)", "",
              "Each cell: raw flip AUROC / length-residualized / length-matched (|Δlen| ≤ 2 tokens; "
              f"n/a when fewer than {MIN_MATCHED} flips survive matching). "
              "`len only` = flip AUROC of the output-length increase alone; `matched flips` = flips "
              "left after length matching.", "",
              "| model | dataset | len only | matched flips | seq_logprob | seq_len_lr | probe_lr |",
              "|---|---|---|---|---|---|---|"]
    for m in MODELS:
        for ds, run in (("Dr.Spider", f"cp2_e1_{m}"), (DSNAME, f"cp3_{DS}_{m}")):
            r = row(run, "exec_ok")
            if r.get("missing"):
                continue
            cells = [f"{_f(r.get(f'flip_{k}'))} / {_f(r.get(f'resid_{k}'))} {ci(r.get(f'resid_ci_{k}'))} / "
                     f"{_f(r.get(f'matched_{k}'))}" for k in ("seq_logprob", "seq_len_lr", "probe_lr")]
            lines.append(f"| {m} | {ds} | {_f(r['len_only'])} | {r.get('n_flips_matched') if r.get('n_flips_matched') is not None else 'n/a'} | "
                         + " | ".join(cells) + " |")


def section_selective(lines: list[str]) -> None:
    lines += ["", "## 3. Selective prediction: threshold for half the clean error rate, chosen on clean (exec_ok)", "",
              "Each cell: target risk; realized risk (coverage) on clean → on reworded questions.", "",
              "| model | dataset | p_gm_platt | seq_len_lr | probe_lr |", "|---|---|---|---|---|"]
    for m in MODELS:
        for ds, run in (("Dr.Spider", f"cp2_e1_{m}"), (DSNAME, f"cp3_{DS}_{m}")):
            r = row(run, "exec_ok", keys=["p_gm_platt", "seq_len_lr", "probe_lr"])
            if r.get("missing"):
                continue
            cells = []
            for k in ("p_gm_platt", "seq_len_lr", "probe_lr"):
                t = r.get(f"thr_{k}")
                cells.append("n/a" if not t else
                             f"{_f(t[0], 2)}; {_f(t[1], 2)} ({_f(t[2], 2)}) → {_f(t[3], 2)} ({_f(t[4], 2)})")
            lines.append(f"| {m} | {ds} | " + " | ".join(cells) + " |")


def section_transfer(lines: list[str]) -> None:
    lines += ["", f"## 4. Probe transfer: fit on Dr.Spider clean questions, applied to {DSNAME} unchanged", "",
              "| model | AUROC in-domain probe_lr (folds by query) | AUROC transferred probe_lr_xfer | flip AUROC probe_lr | flip AUROC probe_lr_xfer | ECE probe_lr_xfer |",
              "|---|---|---|---|---|---|"]
    for m in MODELS:
        r = row(f"cp3_{DS}_{m}", "exec_ok", keys=["probe_lr", "probe_lr_xfer"])
        if r.get("missing"):
            continue
        lines.append(f"| {m} | {_f(r.get('auc_c_probe_lr'))} → {_f(r.get('auc_p_probe_lr'))} | "
                     f"{_f(r.get('auc_c_probe_lr_xfer'))} → {_f(r.get('auc_p_probe_lr_xfer'))} | "
                     f"{_f(r.get('flip_probe_lr'))} | {_f(r.get('flip_probe_lr_xfer'))} | "
                     f"{_f(r.get('ece_c_probe_lr_xfer'))} → {_f(r.get('ece_p_probe_lr_xfer'))} |")


def section_anchor(lines: list[str]) -> None:
    lines += ["", f"## 5. {DSNAME}: sensitivity to the choice of anchor question (5 seeds)", "",
              "| model | EX anchor range | EX rewrite range | flips range | flip AUROC p_gm range | flip AUROC probe_lr range |",
              "|---|---|---|---|---|---|"]
    for m in MODELS:
        f = R / f"cp3_{DS}_{m}" / "anchor_robustness.json"
        if not f.exists():
            continue
        v = json.loads(f.read_text()).values()
        rng = lambda k: (f"{_f(min(x[k] for x in v))} to {_f(max(x[k] for x in v))}"
                         if all(k in x for x in v) else "n/a")
        flips = [x["n_flips"] for x in v]
        lines.append(f"| {m} | {rng('ex_anchor')} | {rng('ex_rewrite')} | {min(flips)} to {max(flips)} | "
                     f"{rng('flip_auroc_p_gm')} | {rng('flip_auroc_probe_lr')} |")


def section_all_pairs(lines: list[str]) -> None:
    lines += ["", f"## 5b. {DSNAME}: all-pairs flip analysis (every ordered pair of wordings of a query whose first is correct)", "",
              "| model | accuracy | pairs | flips | len only | p_gm | seq_logprob | seq_len_lr | probe_lr | probe_lr_xfer |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    runs = [(m, f"cp3_{DS}_{m}") for m in MODELS] + [
        (f"qwen2.5-coder-1.5b LoRA {a}", f"cp3_ft_{a}_{DS}_qwen2.5-coder-1.5b") for a in ("std", "syn")]
    for m, run in runs:
        f = R / run / "all_pairs.json"
        if not f.exists():
            continue
        v = json.loads(f.read_text())
        cell = lambda k: (f"{_f(v[k]['flip_auroc'])} {ci(v[k]['ci'])}" if k in v else "n/a")
        lines.append(f"| {m} | {_f(v['accuracy'])} | {v['n_clean_correct_pairs']} | {v['n_flips']} | "
                     f"{_f(v['len_only']['auroc'])} | " + " | ".join(cell(k) for k in
                     ("p_gm", "seq_logprob", "seq_len_lr", "probe_lr", "probe_lr_xfer")) + " |")


def section_e3(lines: list[str]) -> None:
    """E3: sampling agreement (k = 10) vs output probability, Qwen2.5-Coder-7B."""
    keys = ["p_gm", "seq_logprob", "sc_agree", "sc_agree_tb", "sc_majority", "sc_neg_entropy"]
    lines += ["", "## 7. E3: sampling agreement (k = 10, T = 0.7) vs output probability, Qwen2.5-Coder-7B (exec_ok)", "",
              "Flip AUROC [95% CI] / length-residualized. sc_agree = share of the 10 samples whose "
              "result matches the greedy answer; sc_agree_tb = same with a tiny p_gm tie-break.", ""]
    note = R / f"cp3_e3_{DS}_qwen2.5-coder-7b" / "SUBSET_NOTE.md"
    if note.exists():
        lines += ["Note: " + note.read_text().strip(), ""]
    lines += ["| dataset | clean-correct pairs | flips | " + " | ".join(keys) + " |",
              "|---|---|---|" + "---|" * len(keys)]
    for ds, run in (("Dr.Spider", "cp2_e3_qwen2.5-coder-7b"), (DSNAME, f"cp3_e3_{DS}_qwen2.5-coder-7b")):
        m = load(run, "exec_ok")
        if m is None:
            lines.append(f"| {ds} | missing |" + " |" * (len(keys) + 1))
            continue
        fd, b = m["pooled"]["flip_detection"], m["bootstrap"]
        cells = [(f"{_f(fd[k]['auroc_flip_from_delta'])} {ci(b.get(f'auroc_flip_from_delta_{k}'))} / "
                  f"{_f(fd[k].get('auroc_flip_len_resid'))}") if k in fd else "n/a" for k in keys]
        lines.append(f"| {ds} | {fd.get('n_clean_correct', 'n/a')} | {fd['n_flips']} | " + " | ".join(cells) + " |")


def section_lora(lines: list[str]) -> list[dict]:
    rows = []
    lines += ["", "## 6. LoRA fine-tuning arm (Qwen2.5-Coder-1.5B): accuracy vs confidence", "",
              "base = no fine-tuning; std = LoRA on Spider train (original wording); syn = same data, "
              "steps and hyperparameters, each example switched to its Spider-Syn rewording with p = 0.5.", ""]
    s = R / "ft_lora_std_qwen2.5-coder-1.5b" / "train_summary.json"
    if s.exists():
        for arm in ("std", "syn"):
            f = R / f"ft_lora_{arm}_qwen2.5-coder-1.5b" / "train_summary.json"
            if f.exists():
                t = json.loads(f.read_text())
                lines.append(f"- {arm}: {t['examples_kept']} examples, {t['epochs']} epochs, "
                             f"{t['steps']} steps, {t['syn_wordings_used']} rewordings used, "
                             f"{t['minutes']} min.")
        lines.append("")
    lines += ["| dataset | label | arm | EX clean | EX reworded | drop pts [95% CI] | flips | flip AUROC p_gm | seq_len_lr | probe_lr | ECE p_gm_platt clean → reworded | AURC seq_len_lr clean → reworded |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    combos = [("Dr.Spider", "ts_ok", "cp2_e1_qwen2.5-coder-1.5b", "cp3_ft_{}_drs_qwen2.5-coder-1.5b"),
              ("Dr.Spider", "exec_ok", "cp2_e1_qwen2.5-coder-1.5b", "cp3_ft_{}_drs_qwen2.5-coder-1.5b"),
              (DSNAME, "exec_ok", f"cp3_{DS}_qwen2.5-coder-1.5b", "cp3_ft_{}_%s_qwen2.5-coder-1.5b" % DS)]
    for ds, label, base, pat in combos:
        for arm, run in (("base", base), ("std", pat.format("std")), ("syn", pat.format("syn"))):
            r = row(run, label, keys=["p_gm", "seq_len_lr", "probe_lr", "p_gm_platt"])
            rows.append({"dataset": ds, "arm": arm, **r})
            if r.get("missing"):
                lines.append(f"| {ds} | {label} | {arm} | missing | | | | | | | | |")
                continue
            a = r.get("aurc_seq_len_lr")
            lines.append(
                f"| {ds} | {label} | {arm} | {100*r['ex_clean']:.1f}% | {100*r['ex_pert']:.1f}% | "
                f"{r['drop_pts']:.1f} {ci(r['drop_ci'])} | {r['n_flips']} | "
                + " | ".join(f"{_f(r.get(f'flip_{k}'))} {ci(r.get(f'flip_ci_{k}'))}"
                             for k in ("p_gm", "seq_len_lr", "probe_lr"))
                + f" | {_f(r.get('ece_c_p_gm_platt'))} → {_f(r.get('ece_p_p_gm_platt'))} | "
                f"{_f(a[0]) if a else 'n/a'} → {_f(a[1]) if a else 'n/a'} |")
    return rows


def main() -> None:
    out = R / "final"
    out.mkdir(parents=True, exist_ok=True)
    lines = ["# CP3 final summary (auto-generated by scripts/final_summary.py)", "",
             "Flip AUROC = does confidence fall more for rewrites that break a correct answer "
             "(R→W) than for rewrites that keep it correct (R→R); 0.5 = no warning. "
             "95% CIs: cluster bootstrap (Dr.Spider: clean question; Advising: gold query).", ""]
    cross = section_cross_dataset(lines)
    section_length(lines)
    section_selective(lines)
    section_transfer(lines)
    section_anchor(lines)
    section_all_pairs(lines)
    lora = section_lora(lines)
    section_e3(lines)
    (out / "FINAL_SUMMARY.md").write_text("\n".join(lines) + "\n")
    pd.DataFrame(cross).to_csv(out / "cross_dataset.csv", index=False)
    pd.DataFrame(lora).to_csv(out / "lora.csv", index=False)
    log.info("Wrote %s", out / "FINAL_SUMMARY.md")


if __name__ == "__main__":
    main()
