"""Paraphrase-group datasets from text2sql-data (Finegan-Dollak et al., ACL 2018).

Used for the CP3 second dataset (Advising; ATIS as backup). Each record in
``<name>.json`` is one gold SQL query with a group of human paraphrases that share
it, which gives the same kind of twins as Dr.Spider: same gold SQL, different wording.

Pipeline for one query (``build_groups``):

1. Questions and SQL contain placeholders (``department0``, ``number0``). Try the value
   assignments that came with the query's own sentences, in order, and keep the first
   whose gold SQL returns a non-empty result. SQL-only variables use their ``example``.
2. Fill every paraphrase with that one assignment, so all twins share one literal gold SQL.
3. Detokenize (``What 's`` -> ``What's``, `` ?`` -> ``?``) and drop duplicate texts.

Example (Advising)::

    sql   ... WHERE COURSEalias0.DEPARTMENT = "department0" AND COURSEalias0.NUMBER = number0
    texts "Can undergrads take number0 ?", "Are undergrads allowed to take number0 ?"
    -> "Can undergrads take 550?", "Are undergrads allowed to take 550?"  (department0 = EECS)

Pairing (``sample_pairs_t2s``): a fixed seeded subset of at most
``1 + max_rewrites_per_query`` questions per query is the example set (independent of
the anchor). Within it, one anchor per query is drawn with ``anchor_seed``; pairs are
anchor vs every other question. Because all questions of a query share the gold SQL,
other anchor draws need no new generation (see ``scripts/anchor_robustness.py``).

``set_name`` encodes the result kind (``advising_rows``, ``advising_count``,
``advising_boolean``), so the per-set analysis also separates query types where an
accidental match is likely (single numbers, yes/no).
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import sqlite3
import time
import urllib.request
from pathlib import Path

from omegaconf import DictConfig

from .utils import get_logger, repo_path

log = get_logger(__name__)

_BOOL = re.compile(r"SELECT\s+COUNT\s*\(\s*\*\s*\)\s*>\s*0", re.I)


# --------------------------------------------------------------------------- #
# Files
# --------------------------------------------------------------------------- #
def t2s_dir(cfg: DictConfig) -> Path:
    return repo_path(cfg.paths.raw_dir) / "text2sql_data"


def t2s_db_path(cfg: DictConfig) -> Path:
    return t2s_dir(cfg) / f"{cfg.data.t2s_name}.sqlite"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_t2s_data(cfg: DictConfig) -> tuple[Path, Path]:
    """Download (pinned commit) and checksum the JSON and SQLite files once."""
    d = cfg.data
    out = t2s_dir(cfg)
    out.mkdir(parents=True, exist_ok=True)
    targets = {
        out / f"{d.t2s_name}.json": (f"{d.base_url}/data/{d.t2s_name}.json", d.sha256_json),
        t2s_db_path(cfg): (f"{d.base_url}/data/{d.t2s_name}-db.added-in-2020.sqlite",
                           d.sha256_db),
    }
    for path, (url, digest) in targets.items():
        if not path.exists():
            log.info("Downloading %s", url)
            tmp = path.with_suffix(".part")
            urllib.request.urlretrieve(url, tmp)
            tmp.rename(path)
        got = _sha256(path)
        if got != digest:
            raise RuntimeError(f"Checksum mismatch for {path}: {got}")
    return out / f"{d.t2s_name}.json", t2s_db_path(cfg)


# --------------------------------------------------------------------------- #
# Group construction
# --------------------------------------------------------------------------- #
def fill(text: str, values: dict[str, str]) -> str:
    """Replace placeholders, longest name first (``number10`` before ``number1``)."""
    for k in sorted(values, key=len, reverse=True):
        text = text.replace(k, values[k])
    return text


def detok(text: str) -> str:
    """Undo the dataset's simple tokenization: "What 's it ?" -> "What's it?"."""
    text = re.sub(r" ('s|n't|'re|'m|'ve|'ll|'d)\b", r"\1", text)
    text = re.sub(r" ([?.!,;:])", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def result_kind(sql: str) -> str:
    if _BOOL.search(sql):
        return "boolean"
    if re.match(r"\s*SELECT\s+COUNT\s*\(", sql, re.I):
        return "count"
    return "rows"


def _run(con: sqlite3.Connection, sql: str, timeout_s: float):
    deadline = time.monotonic() + timeout_s
    con.set_progress_handler(lambda: int(time.monotonic() > deadline), 10_000)
    return con.execute(sql).fetchall()


def build_groups(cfg: DictConfig, json_path: Path, db_file: Path) -> tuple[list[dict], dict]:
    """One dict per usable query: {qi, gold_sql, kind, questions[list[str]]}."""
    records = json.loads(json_path.read_text())
    con = sqlite3.connect(f"file:{db_file}?mode=ro", uri=True)
    con.text_factory = lambda b: b.decode("utf-8", errors="replace")
    groups, stats = [], {"queries": len(records), "fewer_than_2_texts": 0, "gold_error": 0,
                         "always_empty": 0, "unfilled": 0}
    for qi, rec in enumerate(records):
        texts = list(dict.fromkeys(s["text"] for s in rec["sentences"]))
        if len(texts) < 2:
            stats["fewer_than_2_texts"] += 1
            continue
        example = {v["name"]: v["example"] for v in rec["variables"]}
        chosen, error = None, False
        for sv in [s["variables"] for s in rec["sentences"]] + [{}]:
            values = dict(example)
            values.update({k: v for k, v in sv.items() if v != ""})
            try:
                rows = _run(con, fill(rec["sql"][0], values), cfg.data.gold_timeout_s)
            except Exception:
                error = True
                break
            if rows:
                chosen = values
                break
        if error:
            stats["gold_error"] += 1
            continue
        if chosen is None:
            stats["always_empty"] += 1
            continue
        names = [v["name"] for v in rec["variables"]]
        questions = list(dict.fromkeys(detok(fill(t, chosen)) for t in texts))
        if any(n in q for q in questions for n in names):
            stats["unfilled"] += 1
            continue
        if len(questions) < 2:
            stats["fewer_than_2_texts"] += 1
            continue
        gold = fill(rec["sql"][0], chosen)
        groups.append({"qi": qi, "gold_sql": gold, "kind": result_kind(gold),
                       "questions": questions})
    con.close()
    # A question text shared by two queries would get two different gold SQLs; drop it.
    seen: dict[str, int] = {}
    for g in groups:
        for q in g["questions"]:
            seen[q] = seen.get(q, 0) + 1
    stats["ambiguous_texts_dropped"] = sum(n > 1 for n in seen.values())
    for g in groups:
        g["questions"] = [q for q in g["questions"] if seen[q] == 1]
    stats["fewer_than_2_after_dedup"] = sum(len(g["questions"]) < 2 for g in groups)
    groups = [g for g in groups if len(g["questions"]) >= 2]
    stats["usable"] = len(groups)
    return groups, stats


# --------------------------------------------------------------------------- #
# Pairs
# --------------------------------------------------------------------------- #
def sample_pairs_t2s(cfg: DictConfig, groups: list[dict]):
    """Return (pairs, examples, group_rows, demos) in the Dr.Spider pipeline format."""
    from .data import Example, Pair, make_uid   # local import: data.py imports this module

    d = cfg.data
    name, db_id = d.t2s_name, d.t2s_name
    rng = random.Random(cfg.seed)
    groups = sorted(groups, key=lambda g: g["qi"])

    # Few-shot demonstrations (fallback if zero-shot accuracy is too low): whole
    # queries are held out of evaluation so no demo shares a gold SQL with a test item.
    demos = []
    n_shot = int(d.get("n_shot", 0) or 0)
    if n_shot:
        pool = [g for g in groups if g["kind"] == "rows"]
        held = random.Random(cfg.seed + 7).sample(pool, n_shot)
        held_ids = {g["qi"] for g in held}
        demos = [{"question": g["questions"][0], "sql": g["gold_sql"]} for g in held]
        groups = [g for g in groups if g["qi"] not in held_ids]

    if d.get("max_groups"):
        groups = sorted(rng.sample(groups, min(int(d.max_groups), len(groups))),
                        key=lambda g: g["qi"])

    cap = int(d.max_rewrites_per_query) + 1
    anchor_rng = random.Random(int(d.anchor_seed))
    pairs, examples, group_rows = [], {}, []
    for g in groups:
        qs = g["questions"]
        keep = qs if len(qs) <= cap else rng.sample(qs, cap)      # anchor-independent subset
        anchor = anchor_rng.choice(keep)
        set_name = f"{name}_{g['kind']}"
        uids = []
        for q in keep:
            ex = Example(make_uid(db_id, q), db_id, q, g["gold_sql"])
            examples[ex.uid] = ex
            uids.append(ex.uid)
        a_uid = make_uid(db_id, anchor)
        for j, q in enumerate(keep):
            u = make_uid(db_id, q)
            if u != a_uid:
                pairs.append(Pair(f"{name}:{g['qi']}:{j}", set_name, g["qi"], db_id, a_uid, u))
        group_rows.append({"qi": g["qi"], "kind": g["kind"], "set_name": set_name,
                           "gold_sql": g["gold_sql"], "uids": uids})
    log.info("%s: %d queries -> %d examples, %d pairs (anchor seed %s, cap %d)", name,
             len(group_rows), len(examples), len(pairs), d.anchor_seed, cap)
    return pairs, examples, group_rows, demos
