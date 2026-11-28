"""Flag Advising gold queries whose correct answer is trivial (empty, 0 or NULL).

Many Advising questions are yes/no or count questions whose correct answer on the
released database is 0 or false. A wrong query that happens to match nothing returns
the same value, so execution match credits it. This script runs each group's gold
query on the database used for the exec_ok label and lists the groups whose result is
empty, a single 0 or a single NULL. ``all_pairs_t2s.py --exclude-trivial`` then drops
those groups as a robustness check.

    python scripts/advising_trivial_gold.py --config configs/experiment/cp3_adv_qwen2.5-coder-7b.yaml
Writes results/final/advising_trivial_gold.json.
"""

from __future__ import annotations

import json
import sqlite3

from _cli import parse
from nl2sql_conf.config import processed_dir
from nl2sql_conf.data import db_path
from nl2sql_conf.utils import get_logger, read_jsonl, repo_path

log = get_logger("advising_trivial_gold")


def trivial(rows) -> bool:
    return rows == [] or (len(rows) == 1 and len(rows[0]) == 1 and rows[0][0] in (0, None))


def main() -> None:
    _, cfg = parse(__doc__)
    pdir = processed_dir(cfg)
    con = sqlite3.connect(f"file:{db_path(cfg, 'advising')}?mode=ro", uri=True)
    out, n = [], 0
    for g in read_jsonl(pdir / "groups.jsonl"):
        n += 1
        rows = con.execute(g["gold_sql"]).fetchmany(2)
        if trivial(rows):
            out.append(g["qi"])
    dest = repo_path("results/final/advising_trivial_gold.json")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps({"n_groups": n, "trivial_groups": sorted(out)}, indent=1))
    log.info("%d of %d gold queries have a trivial answer", len(out), n)


if __name__ == "__main__":
    main()
