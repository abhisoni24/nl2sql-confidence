"""CP3 cross-dataset transfer: fit on Dr.Spider clean questions, score Advising unchanged.

For one model, a scorer is fit on every clean Dr.Spider question of the source run
(label exec_ok) and applied to every question of the target run, with no refitting:

  probe_lr_xfer     linear probe on hidden states (same layer / position as E5)
  p_gm_platt_xfer   Platt scaling of logit(p_gm)
  seq_len_lr_xfer   logistic regression on (seq_logprob, log(1 + n_tokens))

Written to results/<target>/scores_transfer.jsonl, merged by analyze.py.

    python scripts/probe_transfer.py --config configs/experiment/cp3_adv_qwen2.5-coder-7b.yaml \
        --source-config configs/experiment/cp2_e1_qwen2.5-coder-7b.yaml
"""

from __future__ import annotations

import numpy as np

from _cli import parse
from augment import fit_lr_probe, fit_platt, load_features, select
from nl2sql_conf.config import load_config, processed_dir, run_dir
from nl2sql_conf.metrics import auroc
from nl2sql_conf.utils import get_logger, read_jsonl, set_seed, write_jsonl

log = get_logger("probe_transfer")


def extra(parser) -> None:
    parser.add_argument("--source-config", required=True,
                        help="Dr.Spider experiment of the same model (the training side)")


def _inputs(rows):
    p = np.clip(np.array([r["p_gm"] for r in rows], float), 1e-6, 1 - 1e-6)
    logit = np.nan_to_num(np.log(p / (1 - p)), nan=0.0)
    seq = np.nan_to_num(np.array([r["seq_logprob"] for r in rows], float), nan=-50.0)
    ntok = np.array([r.get("n_tokens") or 0 for r in rows], float)
    return logit, np.stack([seq, np.log1p(ntok)], 1)


def main() -> None:
    args, cfg = parse(__doc__, extra)
    src = load_config(args.source_config)
    if (src.model.hf_id, src.model.get("adapter_path")) != (cfg.model.hf_id,
                                                             cfg.model.get("adapter_path")):
        raise SystemExit("source and target runs must use the same model (and adapter)")
    set_seed(cfg.seed)
    a = src.augment

    s_rows = read_jsonl(run_dir(src) / "labeled.jsonl")
    clean = {p["clean_uid"] for p in read_jsonl(processed_dir(src) / "pairs.jsonl")}
    s_rows = [r for r in s_rows if r["uid"] in clean]
    t_rows = read_jsonl(run_dir(cfg) / "labeled.jsonl")
    ys = np.array([int(r[a.label]) for r in s_rows])
    yt = np.array([int(r["exec_ok"]) for r in t_rows])
    s_logit, s_sl = _inputs(s_rows)
    t_logit, t_sl = _inputs(t_rows)

    scores = {"p_gm_platt_xfer": fit_platt(s_logit, ys, t_logit),
              "seq_len_lr_xfer": fit_lr_probe(s_sl, ys, t_sl, 1e4)}

    s_feats = load_features(run_dir(src) / "features")
    t_feats = load_features(run_dir(cfg) / "features")
    if all(r["uid"] in s_feats for r in s_rows) and all(r["uid"] in t_feats for r in t_rows):
        fracs = list(src.features.layer_fractions)
        layer = int(np.argmin([abs(f - a.probe.feature_layer) for f in fracs]))
        Xs = select(np.stack([s_feats[r["uid"]] for r in s_rows]), layer, a.probe.feature_position)
        Xt = select(np.stack([t_feats[r["uid"]] for r in t_rows]), layer, a.probe.feature_position)
        scores["probe_lr_xfer"] = fit_lr_probe(Xs, ys, Xt, a.probe.lr_C)
    else:
        log.warning("Features missing on the source or target side; probe transfer skipped")

    write_jsonl(run_dir(cfg) / "scores_transfer.jsonl",
                [{"uid": r["uid"], **{k: float(v[i]) for k, v in scores.items()}}
                 for i, r in enumerate(t_rows)])
    for k, v in scores.items():
        log.info("%s: fit on %d Dr.Spider clean questions; AUROC on target %.3f", k,
                 len(s_rows), auroc(v, yt))


if __name__ == "__main__":
    main()
