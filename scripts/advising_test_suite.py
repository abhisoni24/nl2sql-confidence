"""CP3: test-suite labels for the Advising runs (Zhong et al., 2020), CPU only.

The Advising runs were scored by execution match on one database (exec_ok). Zhong et al.
released distilled test-suite databases for Advising (532 small variants of the DB), so a
query that is right on our DB "by accident" can be caught. Two labels, both only for
exec_ok predictions (a test-suite label can only turn "correct" into "wrong"):

  ts_union  pred must match gold on every Advising variant in the suite. This mirrors how
            our Dr.Spider ts_ok works (all variants of the DB, for every query). Variants
            on which the gold query itself fails are skipped.
  ts_pq     the faithful per-query suite: only for gold queries that appear verbatim in the
            released classical_test.pkl (their test split), using that query's own variants.
            None for queries the pickle does not contain.

Writes results/<run>/ts_advising.jsonl (one row per prediction) and
results/<run>/ts_advising_summary.json; finished runs are skipped, so the script resumes.
Also adds the field ts_ok (= ts_union) to results/<run>/labeled.jsonl, so that
`analyze.py ... 'analysis.labels=[ts_ok]'` and `all_pairs_t2s.py --label ts_ok` can use it,
and writes results/final/advising_test_suite.md once all runs are done.

Data (downloaded on first use, checksums verified):
  data/raw/testsuitedatabases.zip   Zhong et al.'s test-suite archive (same file as the
                                    Dr.Spider test suite; only database/advising/ is extracted)
  data/raw/testsuite/classical_test.pkl   from taoyds/test-suite-sql-eval at a pinned commit

    python scripts/advising_test_suite.py --workers 4
Needs only the Python standard library (runs without the GPU environment).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import re
import sys
import time
import urllib.request
import zipfile
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from nl2sql_conf.execution import suite_match  # noqa: E402  (stdlib-only module)

RAW = ROOT / "data/raw"
SUITE = RAW / "testsuite/database/advising"
PKL = RAW / "testsuite/classical_test.pkl"
ZIP_URL = ("https://drive.usercontent.google.com/download?"
           "id=1mkCx2GOFIqNesD4y8TDAO1yX1QZORP5w&export=download&confirm=t")
ZIP_SHA256 = "9ec24ea8debc6bd04abfe137b5f1a739b5a8836f32c0464e4dfc94eb7f41da96"
PKL_URL = ("https://raw.githubusercontent.com/taoyds/test-suite-sql-eval/"
           "e97acc546ecbee8fa27fa8dbf025ef61493a876c/classical_test.pkl")
PKL_SHA256 = "256f797cea587044881ceffb408185fd2dbd70682c53c788ef02f3cf59dad1ab"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url: str, dest: Path, digest: str) -> None:
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        log(f"downloading {dest.name} ...")
        tmp = dest.with_suffix(dest.suffix + ".part")
        req = urllib.request.Request(url, headers={"User-Agent": "nl2sql-conf/0.3"})
        with urllib.request.urlopen(req) as r, tmp.open("wb") as f:
            for chunk in iter(lambda: r.read(1 << 22), b""):
                f.write(chunk)
        tmp.rename(dest)
    if sha256(dest) != digest:
        raise SystemExit(f"checksum mismatch for {dest}; delete it and re-run")


def ensure_suite() -> None:
    """Advising variants and the released test pickle, downloaded once."""
    if not SUITE.exists() or not any(SUITE.glob("*.sqlite")):
        archive = RAW / "testsuitedatabases.zip"
        download(ZIP_URL, archive, ZIP_SHA256)
        with zipfile.ZipFile(archive) as z:
            members = [m for m in z.namelist()
                       if m.startswith("database/advising/") and m.endswith(".sqlite")]
            z.extractall(SUITE.parents[1], members)
        log(f"extracted {len(members)} Advising variants")
    download(PKL_URL, PKL, PKL_SHA256)


def merge_label(run_dir: Path, res: list[dict]) -> None:
    """Add ts_ok (= ts_union) to labeled.jsonl so the analysis scripts can use it."""
    ts = {r["uid"]: r["ts_union"] for r in res}
    f = run_dir / "labeled.jsonl"
    rows = [json.loads(l) for l in open(f)]
    for r in rows:
        r["ts_ok"] = bool(ts[r["uid"]])
    tmp = f.with_suffix(".jsonl.tmp")
    with open(tmp, "w") as out:
        out.writelines(json.dumps(r) + "\n" for r in rows)
    tmp.replace(f)


def norm(sql: str) -> str:
    return re.sub(r"\s+", " ", sql.strip().rstrip(";").strip()).lower()


def task(args):
    i, union_files, pq_files, gold, pred, timeout = args
    u_ok, u_chk, u_skip = suite_match([Path(f) for f in union_files], gold, pred, timeout)
    pq = None
    if pq_files:
        pq, _, _ = suite_match([Path(f) for f in pq_files], gold, pred, timeout)
    return i, u_ok, u_chk, u_skip, pq


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2)))
    ap.add_argument("--timeout", type=float, default=5.0)
    ap.add_argument("--runs", nargs="*", default=None)
    a = ap.parse_args()

    union: list[str] = []
    per_query: dict[str, set[str]] = {}

    def load_suite() -> None:
        """Download (first time) and index the suite; only needed if some run is not done."""
        if union:
            return
        ensure_suite()
        union.extend(sorted(str(p) for p in SUITE.glob("*.sqlite")))
        for x in pickle.load(open(PKL, "rb")):
            if x["db_id"] == "advising":
                per_query.setdefault(norm(x["query"]), set()).update(
                    str(SUITE / Path(p).name) for p in x["testsuite"])
        log(f"{len(union)} variants; {len(per_query)} gold queries in the released pickle")

    runs = a.runs or sorted(p.name for p in (ROOT / "results").iterdir()
                            if re.match(r"cp3_(adv|ft_(std|syn)_adv)_", p.name)
                            and (p / "labeled.jsonl").exists())
    summaries = {}
    for run in runs:
        d = ROOT / "results" / run
        out, summ = d / "ts_advising.jsonl", d / "ts_advising_summary.json"
        if summ.exists():
            summaries[run] = json.loads(summ.read_text())
            if '"ts_ok"' not in open(d / "labeled.jsonl").readline():
                merge_label(d, [json.loads(l) for l in open(out)])
            log(f"{run}: already done")
            continue
        load_suite()
        rows = [json.loads(l) for l in open(d / "labeled.jsonl")]
        res = [{"uid": r["uid"], "exec_ok": bool(r["exec_ok"]), "ts_union": False,
                "ts_union_checked": 0, "ts_union_skipped": 0,
                "ts_pq": (False if norm(r["gold_sql"]) in per_query else None)} for r in rows]
        tasks = [(i, union, sorted(per_query.get(norm(r["gold_sql"]), [])), r["gold_sql"],
                  r["pred_sql"], a.timeout) for i, r in enumerate(rows) if r["exec_ok"]]
        tasks.sort(key=lambda t: t[3])           # same gold together: better caching
        t0 = time.monotonic()
        log(f"{run}: {len(tasks)} exec_ok predictions of {len(rows)}")
        with Pool(a.workers) as pool:
            for n, (i, u_ok, u_chk, u_skip, pq) in enumerate(
                    pool.imap_unordered(task, tasks, chunksize=4), 1):
                res[i].update(ts_union=bool(u_ok), ts_union_checked=u_chk,
                              ts_union_skipped=u_skip)
                if pq is not None:
                    res[i]["ts_pq"] = bool(pq)
                if n % 50 == 0:
                    log(f"{run}: {n}/{len(tasks)} ({time.monotonic() - t0:.0f}s)")
        with open(out, "w") as f:
            f.writelines(json.dumps(r) + "\n" for r in res)
        cov = [r for r in res if r["ts_pq"] is not None]
        s = {"run": run, "n": len(res),
             "exec_ok": sum(r["exec_ok"] for r in res) / len(res),
             "ts_union": sum(r["ts_union"] for r in res) / len(res),
             "pq_examples": len(cov),
             "pq_queries": len({norm(rows[i]["gold_sql"]) for i, r in enumerate(res)
                                if r["ts_pq"] is not None}),
             "pq_exec_ok": (sum(r["exec_ok"] for r in cov) / len(cov)) if cov else None,
             "pq_ts": (sum(r["ts_pq"] for r in cov) / len(cov)) if cov else None,
             "minutes": round((time.monotonic() - t0) / 60, 1)}
        merge_label(d, res)
        summ.write_text(json.dumps(s, indent=1))
        summaries[run] = s
        log(f"{run}: exec_ok {s['exec_ok']:.3f} -> ts_union {s['ts_union']:.3f} ({s['minutes']} min)")

    lines = ["# Advising: test-suite check (Zhong et al., 2020)", "",
             "Accuracy over all Advising questions. ts_union: must also match on all 532 released "
             "Advising variants. Per-query suite: only questions whose gold query is in the released "
             "test pickle.", "",
             "| run | exec_ok | ts_union | drop (pts) | per-query: queries / questions | exec_ok | ts_pq |",
             "|---|---|---|---|---|---|---|"]
    f = lambda v: "n/a" if v is None else f"{100 * v:.1f}%"
    for run, s in summaries.items():
        lines.append(f"| {run} | {f(s['exec_ok'])} | {f(s['ts_union'])} | "
                     f"{100 * (s['exec_ok'] - s['ts_union']):.1f} | {s['pq_queries']} / "
                     f"{s['pq_examples']} | {f(s['pq_exec_ok'])} | {f(s['pq_ts'])} |")
    (ROOT / "results/final").mkdir(parents=True, exist_ok=True)
    (ROOT / "results/final/advising_test_suite.md").write_text("\n".join(lines) + "\n")
    log("ALL DONE")


if __name__ == "__main__":
    main()
