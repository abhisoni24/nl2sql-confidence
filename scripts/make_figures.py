"""Make the paper's data figures from results/ (vector PDF, so numbers match the tables).

    python scripts/make_figures.py --results results --out results/final/figures

fig_scale.pdf     (a) accuracy on original vs reworded questions by model size, Dr.Spider
                  (b) flip AUROC by model size for three signals, Dr.Spider, 95% CIs
fig_delta.pdf     change in confidence for flips vs pairs that stay right (Qwen 7B, Dr.Spider)
fig_riskcov.pdf   risk-coverage on original vs reworded questions for the length-aware
                  baseline, 7B and 14B, with the threshold chosen on originals marked
Colors: categorical slots 1-3 of the default palette (validated for CVD separation);
every series also has its own marker and line style, and a legend.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, GRID = "#333333", "#dddddd"
QWEN = [("qwen2.5-coder-0.5b", 0.5), ("qwen2.5-coder-1.5b", 1.5), ("qwen2.5-coder-3b", 3),
        ("qwen2.5-coder-7b", 7), ("qwen2.5-coder-14b", 14)]
DS = ("deepseek-coder-6.7b", 6.7)
SIGNALS = [("p_gm", r"$p_{\mathrm{gm}}$", BLUE, "o", "-"),
           ("seq_len_lr", r"$\log p$ + len", ORANGE, "s", "--"),
           ("probe_lr", "probe", AQUA, "^", "-.")]

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": 7.5, "axes.labelsize": 7.5, "legend.fontsize": 6.5,
    "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "axes.edgecolor": INK, "axes.linewidth": 0.6,
    "xtick.color": INK, "ytick.color": INK, "axes.labelcolor": INK, "lines.linewidth": 1.4,
    "pdf.fonttype": 42})


def metrics(results: Path, run: str, label: str = "exec_ok") -> dict:
    return json.loads((results / run / f"analysis_{label}" / "metrics.json").read_text())


def style(ax) -> None:
    ax.grid(True, color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def fig_scale(results: Path, out: Path) -> None:
    fig, (a, b) = plt.subplots(1, 2, figsize=(3.45, 1.75), constrained_layout=True)
    xs = [x for _, x in QWEN]
    for label, ls in (("exec_ok", "-"), ("ts_ok", ":")):
        rob = [metrics(results, f"cp2_e1_{m}", label)["pooled"]["robustness"] for m, _ in QWEN]
        d = metrics(results, f"cp2_e1_{DS[0]}", label)["pooled"]["robustness"]
        tag = "single DB" if label == "exec_ok" else "test suite"
        a.plot(xs, [100 * r["ex_clean"] for r in rob], ls, color=BLUE, marker="o", ms=3,
               label=None)
        a.plot(xs, [100 * r["ex_pert"] for r in rob], ls, color=ORANGE, marker="s", ms=3,
               label=None)
        a.plot([DS[1]], [100 * d["ex_clean"]], "D", color=BLUE, ms=3.5, mfc="white")
        a.plot([DS[1]], [100 * d["ex_pert"]], "D", color=ORANGE, ms=3.5, mfc="white")
    a.set_xscale("log"); a.set_xticks(xs); a.set_xticklabels(["0.5", "1.5", "3", "7", "14"])
    a.set_xlabel("Qwen2.5-Coder size (B)"); a.set_ylabel("accuracy (%)")
    a.set_title("(a) accuracy", fontsize=7.5); style(a)
    from matplotlib.lines import Line2D
    proxies = [Line2D([], [], color=BLUE, marker="o", ms=3, label="original"),
               Line2D([], [], color=ORANGE, marker="s", ms=3, label="reworded"),
               Line2D([], [], color=INK, ls="-", lw=1, label="single DB"),
               Line2D([], [], color=INK, ls=":", lw=1, label="test suite")]
    a.legend(handles=proxies, loc="upper left", ncol=2, frameon=False, handlelength=1.6,
             columnspacing=0.8, borderaxespad=0.1, fontsize=6)
    a.set_ylim(25, 100)

    for k, name, col, mk, ls in SIGNALS:
        ys, lo, hi = [], [], []
        for m, _ in QWEN:
            mm = metrics(results, f"cp2_e1_{m}")
            ys.append(mm["pooled"]["flip_detection"][k]["auroc_flip_from_delta"])
            ci = mm["bootstrap"][f"auroc_flip_from_delta_{k}"]
            lo.append(ys[-1] - ci[0]); hi.append(ci[1] - ys[-1])
        b.errorbar(xs, ys, yerr=[lo, hi], color=col, marker=mk, ms=3, ls=ls, capsize=1.5,
                   elinewidth=0.7, label=name)
        dm = metrics(results, f"cp2_e1_{DS[0]}")
        b.plot([DS[1]], [dm["pooled"]["flip_detection"][k]["auroc_flip_from_delta"]], "D",
               color=col, ms=3.5, mfc="white")
    b.axhline(0.5, color=INK, lw=0.6, ls=(0, (2, 2)))
    b.text(0.55, 0.51, "no warning", fontsize=6, color=INK, va="bottom")
    b.set_xscale("log"); b.set_xticks(xs); b.set_xticklabels(["0.5", "1.5", "3", "7", "14"])
    b.set_ylim(0.29, 0.85); b.set_xlabel("Qwen2.5-Coder size (B)"); b.set_ylabel("flip AUROC")
    b.set_title("(b) warning score", fontsize=7.5); style(b)
    b.legend(loc="lower right", frameon=False, handlelength=1.8, borderaxespad=0.1, fontsize=6)
    fig.savefig(out / "fig_scale.pdf")
    plt.close(fig)


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def risk_curve(conf: np.ndarray, ok: np.ndarray):
    order = np.argsort(-conf, kind="stable")
    err = np.cumsum(1 - ok[order])
    k = np.arange(1, len(order) + 1)
    return k / len(order), err / k


def fig_riskcov(results: Path, data: Path, out: Path, signal: str = "seq_len_lr") -> None:
    fig, axes = plt.subplots(1, 2, figsize=(3.45, 1.6), constrained_layout=True, sharey=True)
    for ax, (m, title) in zip(axes, [("qwen2.5-coder-7b", "Qwen 7B"),
                                     ("qwen2.5-coder-14b", "Qwen 14B")]):
        run = f"cp2_e1_{m}"
        ok = {r["uid"]: bool(r["exec_ok"]) for r in read_jsonl(results / run / "labeled.jsonl")}
        sc = {r["uid"]: r[signal] for r in read_jsonl(results / run / "scores_augment.jsonl")}
        pairs = read_jsonl(data / run / "pairs.jsonl")
        clean = sorted({p["clean_uid"] for p in pairs})
        pert = [p["perturbed_uid"] for p in pairs]
        sel = metrics(results, run)["pooled"]["selective"][signal]["transfer"]["half_base"]
        for uids, col, ls, name in ((clean, BLUE, "-", "original"), (pert, ORANGE, "--", "reworded")):
            c = np.array([sc[u] for u in uids], float); o = np.array([ok[u] for u in uids], float)
            cov, risk = risk_curve(c, o)
            ax.plot(cov, risk, ls, color=col, lw=1.2, label=name)
        ax.axhline(sel["target"], color=INK, lw=0.6, ls=(0, (2, 2)))
        ax.plot([sel["clean"]["coverage"]], [sel["clean"]["risk"]], "o", color=BLUE, ms=4,
                mec="white", mew=0.8, zorder=5)
        ax.plot([sel["perturbed"]["coverage"]], [sel["perturbed"]["risk"]], "s", color=ORANGE,
                ms=4, mec="white", mew=0.8, zorder=5)
        ax.annotate(f"{sel['perturbed']['risk']:.2f}", (sel["perturbed"]["coverage"],
                    sel["perturbed"]["risk"]), xytext=(-14, 6), textcoords="offset points",
                    fontsize=6, color=INK)
        ax.annotate(f"target {sel['target']:.2f}", (0.70, sel["target"]), xytext=(0, -9),
                    textcoords="offset points", fontsize=6, color=INK)
        ax.set_xlim(0, 1); ax.set_ylim(0, 0.4); ax.set_title(title, fontsize=7.5)
        ax.set_xlabel("coverage"); style(ax)
    axes[0].set_ylabel("risk (error rate)")
    axes[0].legend(loc="upper left", frameon=False, handlelength=1.8, borderaxespad=0.1)
    fig.savefig(out / "fig_riskcov.pdf")
    plt.close(fig)


def fig_delta(results: Path, data: Path, out: Path, run: str = "cp2_e1_qwen2.5-coder-7b") -> None:
    """Change in confidence (rewording minus original) for pairs whose original is right."""
    ok = {r["uid"]: r for r in read_jsonl(results / run / "labeled.jsonl")}
    sc = {r["uid"]: r for r in read_jsonl(results / run / "scores_augment.jsonl")}
    pairs = [p for p in read_jsonl(data / run / "pairs.jsonl") if ok[p["clean_uid"]]["exec_ok"]]
    fig, axes = plt.subplots(1, 2, figsize=(3.45, 1.45), constrained_layout=True)
    for ax, (k, src, name, rng) in zip(axes, [("p_gm", ok, r"$\Delta p_{\mathrm{gm}}$", (-0.25, 0.1)),
                                             ("probe_lr", sc, r"$\Delta$ probe", (-0.8, 0.5))]):
        d = {True: [], False: []}
        for p in pairs:
            d[bool(ok[p["perturbed_uid"]]["exec_ok"])].append(
                src[p["perturbed_uid"]][k] - src[p["clean_uid"]][k])
        bins = np.linspace(*rng, 36)
        for stays, col, ls, lab in ((True, BLUE, "-", "stays right (R$\\to$R)"),
                                    (False, ORANGE, "--", "flip (R$\\to$W)")):
            x = np.clip(np.array(d[stays]), rng[0], rng[1])
            ax.hist(x, bins=bins, density=True, histtype="step", color=col, ls=ls, lw=1.2, label=lab)
        ax.axvline(0, color=INK, lw=0.6, ls=(0, (2, 2)))
        ax.set_xlabel(name); ax.set_yticks([]); style(ax); ax.grid(False)
    axes[0].set_ylabel("density")
    axes[0].legend(loc="upper left", frameon=False, handlelength=1.6, borderaxespad=0.1, fontsize=6)
    fig.savefig(out / "fig_delta.pdf")
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results")
    ap.add_argument("--data", default="data/processed")
    ap.add_argument("--out", default="results/final/figures")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    fig_scale(Path(a.results), out)
    fig_riskcov(Path(a.results), Path(a.data), out)
    fig_delta(Path(a.results), Path(a.data), out)
    print("wrote", sorted(p.name for p in out.glob("fig_*.pdf")))


if __name__ == "__main__":
    main()
