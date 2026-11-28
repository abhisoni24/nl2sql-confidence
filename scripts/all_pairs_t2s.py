"""CP3: all-pairs flip analysis for paraphrase-group datasets (Advising, ATIS).

The anchor design (one "original" per query) leaves few clean-correct pairs when
accuracy is low. Because every question in a query group shares the gold SQL, any
ordered pair (a, b) of two different questions of the same group is a valid twin.
Here every ordered pair whose first question is answered correctly is used: flip =
the second question is wrong. Pairs share questions heavily, so 95% CIs come from a
cluster bootstrap over queries (groups), as in analyze.py.

    python scripts/all_pairs_t2s.py --config configs/experiment/cp3_adv_qwen2.5-coder-7b.yaml
Writes results/<run>/all_pairs.{json,md}. With --exclude-trivial, gold queries whose
answer is empty, 0 or NULL (results/final/advising_trivial_gold.json, from
advising_trivial_gold.py) are dropped and the outputs get the suffix _nontrivial.
"""

from __future__ import annotations

import json

import numpy as np

from _cli import parse
from nl2sql_conf import metrics as M
from nl2sql_conf.config import processed_dir, run_dir
from nl2sql_conf.utils import get_logger, read_jsonl, repo_path

log = get_logger("all_pairs_t2s")
DEFAULT = "p_gm,p_min,seq_logprob,neg_entropy,p_gm_platt,seq_len_lr,probe_lr,probe_mlp,probe_lr_xfer"


def extra(parser) -> None:
    parser.add_argument("--metrics", default=DEFAULT)
    parser.add_argument("--resamples", type=int, default=1000)
    parser.add_argument("--label", default="exec_ok",
                        help="correctness label (exec_ok, or ts_ok after advising_test_suite.py)")
    parser.add_argument("--exclude-trivial", action="store_true",
                        help="drop gold queries with an empty, 0 or NULL answer")


def main() -> None:
    args, cfg = parse(__doc__, extra)
    out = run_dir(cfg)
    rows = {r["uid"]: r for r in read_jsonl(out / "labeled.jsonl")}
    for f in sorted(out.glob("scores_*.jsonl")):
        for r in read_jsonl(f):
            if r["uid"] in rows:
                rows[r["uid"]].update({k: v for k, v in r.items() if k != "uid"})
    groups = read_jsonl(processed_dir(cfg) / "groups.jsonl")
    lab = args.label
    suffix = "" if lab == "exec_ok" else f"_{lab}"
    skip = set()
    if args.exclude_trivial:
        skip = set(json.loads(repo_path("results/final/advising_trivial_gold.json").read_text())
                   ["trivial_groups"])
        groups = [g for g in groups if g["qi"] not in skip]
        suffix += "_nontrivial"
    metrics = [m for m in args.metrics.split(",")
               if any(r.get(m) is not None for r in rows.values())]

    gid, flip, dlen, deltas = [], [], [], {m: [] for m in metrics}
    n_questions = n_correct = 0
    for g in groups:
        uids = [u for u in g["uids"] if u in rows]
        n_questions += len(uids)
        n_correct += sum(bool(rows[u][lab]) for u in uids)
        for a in uids:
            if not rows[a][lab]:
                continue
            for b in uids:
                if b == a:
                    continue
                gid.append(g["qi"])
                flip.append(int(not rows[b][lab]))
                dlen.append((rows[b].get("n_tokens") or 0) - (rows[a].get("n_tokens") or 0))
                for m in metrics:
                    x, y = rows[a].get(m), rows[b].get(m)
                    deltas[m].append(np.nan if x is None or y is None else y - x)
    gid, flip = np.array(gid), np.array(flip)
    res = {"label": lab, "excluded_trivial_groups": len(skip), "n_questions": n_questions, "accuracy": n_correct / max(1, n_questions),
           "n_clean_correct_pairs": int(len(flip)), "n_flips": int(flip.sum()),
           "n_groups_with_pairs": int(len(set(gid.tolist()))) if len(gid) else 0,
           "len_only": {"auroc": M.auroc(np.array(dlen, float), flip)}}
    for m in metrics:
        d = np.array(deltas[m], float)
        res[m] = {"flip_auroc": M.auroc(-d, flip),
                  "ci": M.bootstrap_ci(lambda s, y: M.auroc(-s, y), [d, flip], args.resamples,
                                       cfg.seed, groups=gid)}
    (out / f"all_pairs{suffix}.json").write_text(json.dumps(res, indent=2))
    lines = [f"# {cfg.run_name}: all-pairs flip analysis (label {lab}"
             + (f", {len(skip)} trivial-answer queries excluded" if skip else "") + ")", "",
             f"{res['n_questions']} questions, accuracy {res['accuracy']:.3f}; "
             f"{res['n_clean_correct_pairs']} ordered clean-correct pairs from "
             f"{res['n_groups_with_pairs']} queries, {res['n_flips']} flips. "
             f"Output-length increase alone: {res['len_only']['auroc']:.3f}.", "",
             "| confidence | flip AUROC from −Δ [95% CI, cluster bootstrap over queries] |", "|---|---|"]
    for m in metrics:
        v = res[m]
        lines.append(f"| {m} | {v['flip_auroc']:.3f} [{v['ci'][0]:.2f}, {v['ci'][1]:.2f}] |")
    (out / f"all_pairs{suffix}.md").write_text("\n".join(lines) + "\n")
    log.info("all-pairs: %d pairs, %d flips", len(flip), flip.sum())


if __name__ == "__main__":
    main()
