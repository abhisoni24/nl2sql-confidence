"""Rebuild hidden-state features from saved predictions (CP3 task A5 / old T0).

The CP2 features lived only on the Colab runtime and were lost. Generation does not
need to be repeated: one teacher-forced forward pass over prompt + saved output gives
the same two positions per layer that ``SQLGenerator.extract_features`` captured at
generation time (last prompt token; mean over the scored SQL tokens).

The continuation is re-tokenized from ``raw_output`` (decode -> encode can differ
from the generated ids in rare cases), and the SQL span is the first ``n_tokens``
tokens of it, as during generation. Check: probe AUROC from rebuilt features should
match CP2 within about +-0.01 (``probe_ablation.cp2.json`` keeps the CP2 numbers).

    python scripts/extract_features.py --config configs/experiment/cp2_e1_qwen2.5-coder-7b.yaml
Writes results/<run>/features/shard_*.npz (resumable: uids already present are skipped).
"""

from __future__ import annotations

import json
import time

import numpy as np
import torch
from omegaconf import OmegaConf

from _cli import parse
from nl2sql_conf.config import processed_dir, run_dir
from nl2sql_conf.data import db_path
from nl2sql_conf.model import SQLGenerator
from nl2sql_conf.prompting import build_prompt
from nl2sql_conf.schema import schema_ddl
from nl2sql_conf.utils import get_logger, read_jsonl, set_seed

log = get_logger("extract_features")


def extra(parser) -> None:
    parser.add_argument("--source", default="labeled.jsonl",
                        help="file in results/<run>/ holding raw_output and n_tokens")
    parser.add_argument("--batch-size", type=int, default=None)


def existing_uids(feat_dir) -> set[str]:
    done = set()
    for shard in feat_dir.glob("shard_*.npz"):
        done.update(str(u) for u in np.load(shard)["uids"])
    return done


def main() -> None:
    args, cfg = parse(__doc__, extra)
    set_seed(cfg.seed)
    out = run_dir(cfg)
    feat_dir = out / "features"
    feat_dir.mkdir(exist_ok=True)
    rows = read_jsonl(out / args.source)
    done = existing_uids(feat_dir)
    todo = [r for r in rows if r["uid"] not in done]
    log.info("%d rows, %d with features, %d to extract", len(rows), len(done), len(todo))
    if not todo:
        return

    feat_cfg = OmegaConf.create({"enabled": True,
                                 "layer_fractions": list(cfg.features.layer_fractions)})
    gen = SQLGenerator(cfg.model, cfg.generation, cfg.prompt.stop_string, feat_cfg)
    if not gen.feature_cfg:
        raise SystemExit("features.enabled is false in this config")
    tok = gen.tokenizer
    demo_file = processed_dir(cfg) / "demos.json"
    demos = json.loads(demo_file.read_text()) if demo_file.exists() else []

    for r in todo:
        schema = schema_ddl(str(db_path(cfg, r["db_id"])))
        r["_prompt"] = build_prompt(cfg.prompt, tok, schema, r["question"], demos)
        r["_cont"] = tok(r["raw_output"] or "", add_special_tokens=False).input_ids
        r["_len"] = len(tok(r["_prompt"]).input_ids) + len(r["_cont"])
    todo.sort(key=lambda r: -r["_len"])

    def step(batch):
        enc = tok([r["_prompt"] for r in batch], return_tensors="pt", padding=True)
        L = enc.input_ids.shape[1]
        T = max(1, max(len(r["_cont"]) for r in batch))
        cont = torch.full((len(batch), T), tok.pad_token_id, dtype=torch.long)
        for b, r in enumerate(batch):
            if r["_cont"]:
                cont[b, :len(r["_cont"])] = torch.tensor(r["_cont"])
        seq = torch.cat([enc.input_ids, cont], 1).to(gen.device)
        n_sql = [min(int(r.get("n_tokens") or 0), len(r["_cont"])) for r in batch]
        return gen.extract_features(seq, enc.attention_mask.to(gen.device), L, n_sql)

    def with_backoff(batch):
        try:
            return step(batch)
        except torch.cuda.OutOfMemoryError:
            torch.cuda.empty_cache()
            if len(batch) == 1:
                raise
            h = len(batch) // 2
            log.warning("OOM at batch %d; splitting", len(batch))
            return with_backoff(batch[:h]) + with_backoff(batch[h:])

    bs = args.batch_size or cfg.generation.batch_size
    t0 = time.monotonic()
    for i in range(0, len(todo), bs):
        batch = todo[i:i + bs]
        feats = with_backoff(batch)
        np.savez(feat_dir / f"shard_{int(time.time() * 1000)}_{i:06d}.npz",
                 uids=np.array([r["uid"] for r in batch]), feats=np.stack(feats))
        log.info("%d/%d (%.0fs)", i + len(batch), len(todo), time.monotonic() - t0)


if __name__ == "__main__":
    main()
