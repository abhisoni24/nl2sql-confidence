"""Draw the flip sample used for the manual audit (results/final/flip_audit.csv).

Dr.Spider: 50 anchor flips of Qwen2.5-Coder-7B (original right, rewording wrong under
exec_ok), shuffled with seed 0. Advising: 50 all-pairs flips of the same model, at most
three per gold query, shuffled with seed 0. For each item the script prints both
questions, the gold query, both predictions and the first rows each query returns, so
a reader can judge whether the rewording keeps the meaning and whether the reworded
answer is really wrong. The categories in flip_audit.csv were assigned by reading this
output (G genuine error, M rewording changes the meaning, A acceptable answer marked
wrong, O original answer correct only by coincidence).

    python scripts/flip_audit_sample.py > flip_audit_sample.txt
"""

from __future__ import annotations

import collections
import json
import random
import sqlite3

from nl2sql_conf.config import load_config, processed_dir, run_dir
from nl2sql_conf.data import db_path
from nl2sql_conf.utils import read_jsonl

SPIDER = "configs/experiment/cp2_e1_qwen2.5-coder-7b.yaml"
ADVISING = "configs/experiment/cp3_adv_qwen2.5-coder-7b.yaml"


def first_rows(db, sql, n=5):
    try:
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        rows = con.execute(sql).fetchmany(200)
        con.close()
        return f"{len(rows)}{'+' if len(rows) == 200 else ''} rows: {rows[:n]}"
    except Exception as e:  # noqa: BLE001
        return f"ERROR {e}"


def show(tag, cfg, a, b):
    db = db_path(cfg, a["db_id"])
    print(f"#{tag}  delta p_gm = {b['p_gm'] - a['p_gm']:+.3f}")
    for k, r in (("original", a), ("reworded", b)):
        print(f"  {k}: {r['question']}\n    pred: {' '.join(r['pred_sql'].split())}\n"
              f"    -> {first_rows(db, r['pred_sql'])}")
    print(f"  gold: {' '.join(b['gold_sql'].split())}\n    -> {first_rows(db, b['gold_sql'])}\n")


def main() -> None:
    cfg = load_config(SPIDER, [])
    lab = {r["uid"]: r for r in read_jsonl(run_dir(cfg) / "labeled.jsonl")}
    flips = [p for p in read_jsonl(processed_dir(cfg) / "pairs.jsonl")
             if lab[p["clean_uid"]]["exec_ok"] and not lab[p["perturbed_uid"]]["exec_ok"]]
    random.Random(0).shuffle(flips)
    for i, p in enumerate(flips[:50]):
        show(f"D{i} [{p['set_name']}]", cfg, lab[p["clean_uid"]], lab[p["perturbed_uid"]])

    cfg = load_config(ADVISING, [])
    lab = {r["uid"]: r for r in read_jsonl(run_dir(cfg) / "labeled.jsonl")}
    groups = collections.defaultdict(list)
    for r in read_jsonl(processed_dir(cfg) / "examples.jsonl"):
        if r["uid"] in lab:
            groups[r["group"]].append(r["uid"])
    af = [(g, a, b) for g, us in groups.items() for a in us if lab[a]["exec_ok"]
          for b in us if b != a and not lab[b]["exec_ok"]]
    random.Random(0).shuffle(af)
    per, sample = collections.Counter(), []
    for g, a, b in af:
        if per[g] < 3:
            sample.append((g, a, b))
            per[g] += 1
        if len(sample) == 50:
            break
    for i, (g, a, b) in enumerate(sample):
        show(f"A{i} [query {g}]", cfg, lab[a], lab[b])


if __name__ == "__main__":
    main()
