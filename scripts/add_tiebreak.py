"""Add the CP3 tie-aware sampling score to an existing E3 run without its samples.

sc_agree_tb = sc_agree + 1e-3 * p_gm (greedy). CP2's samples.jsonl was not kept, but
sc_agree and the greedy p_gm were, which is all this score needs.

    python scripts/add_tiebreak.py --config configs/experiment/cp2_e3_qwen2.5-coder-7b.yaml
"""

from __future__ import annotations

import math

from _cli import parse
from nl2sql_conf.config import run_dir
from nl2sql_conf.utils import get_logger, read_jsonl, write_jsonl

log = get_logger("add_tiebreak")


def main() -> None:
    _, cfg = parse(__doc__)
    out = run_dir(cfg)
    greedy = {r["uid"]: r for r in read_jsonl(out / "labeled.jsonl")}
    rows = read_jsonl(out / "scores_consistency.jsonl")
    for r in rows:
        p = greedy[r["uid"]].get("p_gm")
        p = 0.0 if p is None or (isinstance(p, float) and math.isnan(p)) else p
        r["sc_agree_tb"] = r["sc_agree"] + 1e-3 * p
    write_jsonl(out / "scores_consistency.jsonl", rows)
    log.info("Added sc_agree_tb to %d rows", len(rows))


if __name__ == "__main__":
    main()
