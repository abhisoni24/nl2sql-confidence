"""Step 1: download/verify the data and build the clean/perturbed pairs.

Dr.Spider (CP1/CP2), a text2sql-data paraphrase dataset (CP3: Advising, ATIS) or
BIRD-Persona (second dataset of the paper).

Outputs (data/processed/<run_name>/):
    pairs.jsonl     one row per sampled pair (links clean_uid <-> perturbed_uid)
    examples.jsonl  one row per unique question to run through the model

Usage:
    python scripts/prepare_data.py --config configs/experiment/cp2_e1_qwen2.5-coder-0.5b.yaml
"""

from __future__ import annotations

import json
from collections import Counter

from _cli import parse
from nl2sql_conf.config import processed_dir, save_resolved_config
from nl2sql_conf.bird_persona import ensure_bird_data, is_bird, sample_pairs_bird
from nl2sql_conf.data import db_path, ensure_raw_data, is_t2s, sample_pairs, to_rows
from nl2sql_conf.text2sql_data import build_groups, ensure_t2s_data, sample_pairs_t2s
from nl2sql_conf.utils import get_logger, write_jsonl

log = get_logger("prepare_data")


def main() -> None:
    _, cfg = parse(__doc__)
    out = processed_dir(cfg)
    if is_bird(cfg):                                   # BIRD-Persona
        qfile = ensure_bird_data(cfg)
        pairs, examples, stats = sample_pairs_bird(cfg, qfile)
        (out / "task_stats.json").write_text(json.dumps(stats, indent=2))
        example_rows = to_rows(examples.values())
        (out / "demos.json").unlink(missing_ok=True)
    elif is_t2s(cfg):                                  # Advising / ATIS (CP3)
        json_path, db_file = ensure_t2s_data(cfg)
        groups, stats = build_groups(cfg, json_path, db_file)
        log.info("Group construction: %s", stats)
        pairs, examples, group_rows, demos = sample_pairs_t2s(cfg, groups)
        write_jsonl(out / "groups.jsonl", group_rows)
        (out / "demos.json").write_text(json.dumps(demos, indent=2))
        (out / "group_stats.json").write_text(json.dumps(stats, indent=2))
        group_of = {u: g["qi"] for g in group_rows for u in g["uids"]}
        example_rows = [{**r, "group": group_of[r["uid"]]} for r in to_rows(examples.values())]
    else:
        root = ensure_raw_data(cfg)
        pairs, examples = sample_pairs(cfg, root)
        example_rows = to_rows(examples.values())
        (out / "demos.json").unlink(missing_ok=True)

    # Every referenced database must exist before we spend compute on inference.
    missing = {e.db_id for e in examples.values() if not db_path(cfg, e.db_id).exists()}
    if missing:
        raise FileNotFoundError(f"Missing SQLite files for: {sorted(missing)}")

    write_jsonl(out / "pairs.jsonl", to_rows(pairs))
    write_jsonl(out / "examples.jsonl", example_rows)
    save_resolved_config(cfg, "config_prepare.yaml")

    uses = Counter(p.clean_uid for p in pairs)
    log.info("Pairs per set: %s", dict(Counter(p.set_name for p in pairs)))
    log.info("%d pairs -> %d unique examples (%d clean questions reused across sets)",
             len(pairs), len(examples), sum(n > 1 for n in uses.values()))


if __name__ == "__main__":
    main()
