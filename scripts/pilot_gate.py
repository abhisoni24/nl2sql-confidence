"""CP3 pilot gate (task C1): is Qwen2.5-Coder-7B accurate enough on Advising?

Reads the pilot run's labels and writes results/.cp3/gate_<run>.json with the accuracy
on all pilot questions and on anchors only. Exit code 0 = pass, 2 = below threshold.
The driver (scripts/run_cp3_all.sh) runs the zero-shot pilot first and, if it fails,
the 3-shot pilot; the first that passes sets data.n_shot for every Advising run.

    python scripts/pilot_gate.py --config configs/experiment/cp3_pilot_adv_qwen2.5-coder-7b_v2.yaml
"""

from __future__ import annotations

import json

from _cli import parse
from nl2sql_conf.config import processed_dir, run_dir
from nl2sql_conf.utils import get_logger, read_jsonl, repo_path

log = get_logger("pilot_gate")


def main() -> None:
    args, cfg = parse(__doc__, lambda p: p.add_argument("--threshold", type=float, default=0.25))
    rows = {r["uid"]: r for r in read_jsonl(run_dir(cfg) / "labeled.jsonl")}
    anchors = {p["clean_uid"] for p in read_jsonl(processed_dir(cfg) / "pairs.jsonl")}
    acc_all = sum(r["exec_ok"] for r in rows.values()) / len(rows)
    acc_anchor = sum(rows[u]["exec_ok"] for u in anchors if u in rows) / max(1, len(anchors))
    passed = acc_all >= args.threshold
    res = {"run": cfg.run_name, "n_shot": int(cfg.data.get("n_shot", 0) or 0),
           "questions": len(rows), "acc_all": acc_all, "acc_anchor": acc_anchor,
           "threshold": args.threshold, "passed": passed}
    out = repo_path(cfg.paths.results_root) / ".cp3"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"gate_{cfg.run_name}.json").write_text(json.dumps(res, indent=2))
    log.info("Pilot %s: accuracy %.3f on %d questions (anchors %.3f) -> %s", cfg.run_name,
             acc_all, len(rows), acc_anchor, "PASS" if passed else "below threshold")
    raise SystemExit(0 if passed else 2)


if __name__ == "__main__":
    main()
