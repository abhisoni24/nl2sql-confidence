"""Restrict E3 sampling to the pairs whose original the greedy run got right.

Optional limits in the E3 config: ``consistency.sets`` keeps only the named pair sets,
and ``consistency.max_tasks`` keeps a seeded random sample of that many original
questions (with all their kept pairs). Used for BIRD-Persona, where the full
clean-correct set did not fit the compute budget.

Advising (CP3):

Sampling k = 10 answers per question took about 30 s per question for the 7B model on a
24 GB GPU, so the full 2,823 Advising questions did not fit our compute budget. The flip
AUROC uses only pairs whose original (anchor) is answered correctly, so we sample just those
pairs: 206 pairs, 220 questions for Qwen2.5-Coder-7B. This script reproduces that subset.

It runs prepare_data.py for the E3 config if needed, keeps a copy of the full files
(examples.full.jsonl, pairs.full.jsonl), writes the filtered files in their place, marks the
prepare stage done for run_cp2.py (so it is not redone), and writes SUBSET_NOTE.md. It is
idempotent; run it after the greedy 7B Advising run is labeled and before E3 sampling.

    python scripts/e3_subset.py --config configs/experiment/cp3_e3_adv_qwen2.5-coder-7b.yaml
"""

from __future__ import annotations

import json
import random
import shutil
import subprocess
import sys
import time

from _cli import parse
from nl2sql_conf.config import processed_dir, run_dir
from nl2sql_conf.utils import REPO_ROOT, get_logger, read_jsonl

log = get_logger("e3_subset")


def write_jsonl(path, rows) -> None:
    with open(path, "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)


def main() -> None:
    args, cfg = parse(__doc__)
    pd, out = processed_dir(cfg), run_dir(cfg)
    if not (pd / "examples.jsonl").exists():
        subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "prepare_data.py"),
                        "--config", args.config], cwd=REPO_ROOT, check=True)
    for n in ("examples", "pairs"):
        if not (pd / f"{n}.full.jsonl").exists():
            shutil.copy(pd / f"{n}.jsonl", pd / f"{n}.full.jsonl")

    greedy = REPO_ROOT / cfg.paths.results_root / cfg.consistency.greedy_run / "labeled.jsonl"
    ok = {r["uid"]: bool(r["exec_ok"]) for r in read_jsonl(greedy)}
    pairs = read_jsonl(pd / "pairs.full.jsonl")
    keep = [p for p in pairs if ok[p["clean_uid"]]]
    sets = cfg.consistency.get("sets")
    if sets:
        keep = [p for p in keep if p["set_name"] in set(sets)]
    cap = cfg.consistency.get("max_tasks")
    if cap:
        originals = sorted({p["clean_uid"] for p in keep})
        chosen = set(random.Random(cfg.seed).sample(originals, min(int(cap), len(originals))))
        keep = [p for p in keep if p["clean_uid"] in chosen]
    uids = {p["clean_uid"] for p in keep} | {p["perturbed_uid"] for p in keep}
    examples = [e for e in read_jsonl(pd / "examples.full.jsonl") if e["uid"] in uids]
    write_jsonl(pd / "examples.jsonl", examples)
    write_jsonl(pd / "pairs.jsonl", keep)

    out.mkdir(parents=True, exist_ok=True)
    (out / ".done_prepare").write_text(time.strftime("%Y-%m-%d %H:%M:%S"))
    (out / "SUBSET_NOTE.md").write_text(
        f"E3 is restricted to clean-correct pairs of the greedy run "
        f"{cfg.consistency.greedy_run} (sets: {sets or 'all'}, cap on originals: {cap or 'none'}): "
        f"{len(keep)} pairs, {len(examples)} examples "
        f"(full set: {len(pairs)} pairs). Reason: k = {cfg.sampling.k} sampling ran at about "
        f"several seconds per question on a 24 GB GPU, so the full set did not fit the compute budget. "
        f"Flip AUROC is defined on clean-correct pairs, so it is unaffected; pooled "
        f"accuracy and ECE in this run describe the subset only.\n")
    log.info("E3 subset: %d of %d pairs, %d examples", len(keep), len(pairs), len(examples))


if __name__ == "__main__":
    main()
