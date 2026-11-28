"""CP3: how much do Advising results depend on which paraphrase is the "original"?

Advising does not mark an original question, so prepare_data draws one anchor per
query (``data.anchor_seed``). Every question in a query shares the gold SQL and was
generated once, so other draws cost nothing: rebuild the pairs for several anchor
seeds from ``groups.jsonl`` and recompute the headline numbers.

    python scripts/anchor_robustness.py --config configs/experiment/cp3_adv_qwen2.5-coder-7b.yaml
Writes results/<run>/anchor_robustness.{json,md}.
"""

from __future__ import annotations

import json
import random

import numpy as np

from _cli import parse
from nl2sql_conf.config import processed_dir, run_dir
from nl2sql_conf.metrics import auroc
from nl2sql_conf.utils import get_logger, read_jsonl

log = get_logger("anchor_robustness")


def extra(parser) -> None:
    parser.add_argument("--seeds", default="0,1,2,3,4")
    parser.add_argument("--metrics", default="p_gm,seq_logprob,seq_len_lr,probe_lr,probe_lr_xfer")


def main() -> None:
    args, cfg = parse(__doc__, extra)
    out = run_dir(cfg)
    rows = {r["uid"]: r for r in read_jsonl(out / "labeled.jsonl")}
    for f in sorted(out.glob("scores_*.jsonl")):
        for r in read_jsonl(f):
            if r["uid"] in rows:
                rows[r["uid"]].update({k: v for k, v in r.items() if k != "uid"})
    groups = read_jsonl(processed_dir(cfg) / "groups.jsonl")
    metrics = [m for m in args.metrics.split(",")
               if any(r.get(m) is not None for r in rows.values())]
    label = "exec_ok"

    res = {}
    for seed in [int(s) for s in args.seeds.split(",")]:
        rng = random.Random(seed)
        ok_a, ok_r, d, flip = [], [], {m: [] for m in metrics}, []
        for g in groups:
            uids = [u for u in g["uids"] if u in rows]
            if len(uids) < 2:
                continue
            a = rng.choice(uids)
            for u in uids:
                if u == a:
                    continue
                ok_a.append(rows[a][label])
                ok_r.append(rows[u][label])
                if rows[a][label]:
                    flip.append(int(not rows[u][label]))
                    for m in metrics:
                        x, y = rows[a].get(m), rows[u].get(m)
                        d[m].append(np.nan if x is None or y is None else y - x)
        flip = np.array(flip)
        res[seed] = {"n_pairs": len(ok_a), "ex_anchor": float(np.mean(ok_a)),
                     "ex_rewrite": float(np.mean(ok_r)), "n_flips": int(flip.sum()),
                     **{f"flip_auroc_{m}": auroc(-np.array(d[m], float), flip) for m in metrics}}
    (out / "anchor_robustness.json").write_text(json.dumps(res, indent=2))

    keys = ["n_pairs", "ex_anchor", "ex_rewrite", "n_flips"] + [f"flip_auroc_{m}" for m in metrics]
    lines = [f"# {cfg.run_name}: anchor-seed robustness", "",
             "| anchor seed | " + " | ".join(keys) + " |", "|---|" + "---|" * len(keys)]
    for seed, v in res.items():
        lines.append(f"| {seed} | " + " | ".join(
            f"{v[k]:.3f}" if isinstance(v[k], float) else str(v[k]) for k in keys) + " |")
    vals = {k: [v[k] for v in res.values()] for k in keys[1:]}
    lines.append("| **range** | | " + " | ".join(
        f"{np.nanmin(x):.3f} to {np.nanmax(x):.3f}" for x in vals.values()) + " |")
    (out / "anchor_robustness.md").write_text("\n".join(lines) + "\n")
    log.info("Wrote anchor_robustness for seeds %s", list(res))


if __name__ == "__main__":
    main()
