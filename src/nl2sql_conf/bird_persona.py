"""BIRD-Persona: paired rewordings of BIRD development questions (second dataset).

BIRD-Persona (Hill et al., EMNLP 2026 Industry Track) takes the 1,534 verified BIRD
development tasks and adds, for each, a business-style ``novice`` rewording and a
schema-explicit ``expert`` rewording of the question. Both are tied to the task's gold
SQL, so each gives a clean/perturbed twin in the sense of this project:

    original question  ->  novice rewording   (set ``bird_novice``)
    original question  ->  expert rewording   (set ``bird_expert``)

The questions file is gated on Hugging Face (evaluation use only; we never train on it):
accept the terms at https://huggingface.co/datasets/optum-cognition-lab/BIRD-Persona and
save ``exports/dev.jsonl`` as ``data/raw/bird_persona/dev.jsonl``. The SQLite databases
are BIRD's public development databases, downloaded and checksummed here.

Every question keeps BIRD's ``evidence`` string (the standard BIRD setting), and the
original and both rewordings of a task get the same evidence, so the rewording is the
only difference within a pair. Tasks are dropped before any model is run when the gold
SQL is empty, when the original or a rewording is missing, or when the gold query fails
or times out on the database (we cannot label such a task).
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
import time
import urllib.request
import zipfile
from pathlib import Path

from omegaconf import DictConfig

from .utils import get_logger, repo_path

log = get_logger(__name__)


def is_bird(cfg: DictConfig) -> bool:
    return cfg.data.get("source") == "bird_persona"


def bird_db_path(cfg: DictConfig, db_id: str) -> Path:
    return repo_path(cfg.paths.raw_dir) / cfg.data.db_dir / db_id / f"{db_id}.sqlite"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_bird_data(cfg: DictConfig) -> Path:
    """Check the gated questions file and download the public databases if needed."""
    d = cfg.data
    raw = repo_path(cfg.paths.raw_dir)
    qfile = raw / d.questions_file
    if not qfile.exists():
        raise FileNotFoundError(
            f"{qfile} is missing. Accept the terms at https://huggingface.co/datasets/"
            "optum-cognition-lab/BIRD-Persona and save exports/dev.jsonl there.")
    if d.get("sha256_questions") and _sha256(qfile) != d.sha256_questions:
        raise ValueError(f"{qfile}: checksum differs from the one in the data config")

    db_root = raw / d.db_dir
    if not (db_root / "california_schools" / "california_schools.sqlite").exists():
        zpath = raw / "bird_dev.zip"
        if not zpath.exists():
            log.info("Downloading BIRD development databases (346 MB) from %s", d.db_url)
            urllib.request.urlretrieve(d.db_url, zpath)
        if _sha256(zpath) != d.sha256_db_zip:
            raise ValueError(f"{zpath}: checksum mismatch")
        with zipfile.ZipFile(zpath) as z:          # dev_20240627/dev_databases.zip inside
            inner = next(n for n in z.namelist() if n.endswith("dev_databases.zip"))
            z.extract(inner, raw / "bird_tmp")
        with zipfile.ZipFile(raw / "bird_tmp" / inner) as z:
            members = [m for m in z.namelist() if not m.startswith("__MACOSX")]
            z.extractall(db_root.parent, members)   # creates <db_dir>/<db_id>/<db_id>.sqlite
        log.info("BIRD databases extracted to %s", db_root)
    return qfile


def _gold_ok(db_file: Path, sql: str, timeout_s: float) -> bool:
    con = sqlite3.connect(f"file:{db_file}?mode=ro", uri=True)
    deadline = time.monotonic() + timeout_s
    con.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
    try:
        con.execute(sql).fetchmany(1)
        return True
    except Exception:  # noqa: BLE001  (error or timeout: the task cannot be labeled)
        return False
    finally:
        con.close()


def _field(rec: dict, *names: str) -> str:
    for n in names:
        v = rec.get(n)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


def question_text(question: str, evidence: str) -> str:
    """What the model sees as the question: the request plus BIRD's evidence line."""
    return f"{question}\nEvidence: {evidence}" if evidence else question


def sample_pairs_bird(cfg: DictConfig, qfile: Path):
    """Return (pairs, examples, stats) in the Dr.Spider pipeline format."""
    from .data import Example, Pair, make_uid   # local import: data.py imports this module

    d = cfg.data
    recs = [json.loads(line) for line in qfile.read_text().splitlines() if line.strip()]
    recs.sort(key=lambda r: int(r.get("question_id", 0)))
    if d.get("max_tasks"):
        import random
        recs = sorted(random.Random(cfg.seed).sample(recs, min(int(d.max_tasks), len(recs))),
                      key=lambda r: int(r.get("question_id", 0)))
    stats = {"tasks": len(recs), "no_gold": 0, "missing_question": 0, "gold_fails": 0,
             "identical_rewording": 0, "usable": 0}
    pairs, examples = [], {}
    for r in recs:
        db_id, qid = r["db_id"], int(r["question_id"])
        gold = _field(r, "SQL", "sql", "gold_sql")
        evidence = _field(r, "evidence")
        texts = {"original": _field(r, "question"), "novice": _field(r, "novice_question"),
                 "expert": _field(r, "expert_question")}
        if not gold:
            stats["no_gold"] += 1
            continue
        if not all(texts.values()):
            stats["missing_question"] += 1
            continue
        if not _gold_ok(bird_db_path(cfg, db_id), gold, float(d.gold_timeout_s)):
            stats["gold_fails"] += 1
            continue
        stats["usable"] += 1
        ex = {k: Example(make_uid(db_id, question_text(t, evidence)), db_id,
                         question_text(t, evidence), gold) for k, t in texts.items()}
        for e in ex.values():
            examples[e.uid] = e
        for variant in d.variants:                          # ["novice", "expert"]
            if ex[variant].uid == ex["original"].uid:
                stats["identical_rewording"] += 1
                continue
            pairs.append(Pair(f"bird_{variant}:{qid}", f"bird_{variant}", qid, db_id,
                              ex["original"].uid, ex[variant].uid))
    log.info("BIRD-Persona: %s -> %d pairs, %d examples", stats, len(pairs), len(examples))
    return pairs, examples, stats
