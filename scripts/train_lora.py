"""CP3 fine-tuning arm: LoRA on Spider train, standard vs perturbation-aware.

Question (proposal RQ4): does robustness-oriented fine-tuning improve only accuracy,
or also how well confidence warns of rewrite-induced failures?

Two arms with identical data size, steps and hyperparameters:
  std  every Spider train question in its original wording
  syn  each epoch, every example uses its Spider-Syn rewording with probability
       ``syn_prob`` (only examples that have a different rewording can switch), so
       both arms see 7,000 examples per epoch and differ only in wording.

Data: Spider-Syn ``train_spider.json`` (Gan et al., ACL 2021; MIT), which carries both
the original ``SpiderQuestion`` and ``SpiderSynQuestion`` with the gold ``query``.
Schemas: the Spider train SQLite files (official Spider zip, CC BY-SA 4.0), so the
prompt format matches evaluation exactly. Fallback if the zip cannot be fetched:
CREATE TABLE text rebuilt from Spider's ``tables.json`` (logged loudly).

Loss is on the answer only: prompt (same chat template and ```sql prefix as
evaluation) is masked; target = gold SQL + "\\n```".

    python scripts/train_lora.py --config configs/experiment/ft_lora_syn_qwen2.5-coder-1.5b.yaml
Writes results/<run>/adapter/ (PEFT format), train_log.jsonl, train_summary.json.
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import time
import urllib.request
import zipfile
from pathlib import Path

import torch
from omegaconf import DictConfig

from _cli import parse
from nl2sql_conf.config import run_dir, save_resolved_config
from nl2sql_conf.prompting import build_prompt
from nl2sql_conf.schema import schema_ddl
from nl2sql_conf.utils import append_jsonl, get_logger, repo_path, set_seed

log = get_logger("train_lora")


# --------------------------------------------------------------------------- #
# Data
# --------------------------------------------------------------------------- #
def _download(url: str, path: Path, sha256: str | None = None) -> Path:
    if not path.exists():
        log.info("Downloading %s", url)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".part")
        req = urllib.request.Request(url, headers={"User-Agent": "nl2sql-conf/0.3"})
        with urllib.request.urlopen(req) as r, tmp.open("wb") as f:
            for chunk in iter(lambda: r.read(1 << 22), b""):
                f.write(chunk)
        tmp.rename(path)
    if sha256:
        h = hashlib.sha256(path.read_bytes()).hexdigest()
        if h != sha256:
            raise RuntimeError(f"Checksum mismatch for {path}: {h}")
    return path


def spider_train_dbs(t: DictConfig, db_ids: set[str]) -> dict[str, Path]:
    """Extract the needed Spider train SQLite files; {} if the archive is unavailable."""
    raw = repo_path("data/raw")
    root = raw / "spider_train" / "database"
    have = {d: root / d / f"{d}.sqlite" for d in db_ids if (root / d / f"{d}.sqlite").exists()}
    if len(have) == len(db_ids):
        return have
    try:
        archive = _download(t.spider_url, raw / t.spider_archive)
        with zipfile.ZipFile(archive) as z:
            for m in z.namelist():
                parts = m.split("/")
                # .../database/<db>/<db>.sqlite (top folder name varies between releases)
                if (len(parts) >= 3 and parts[-3] == "database" and parts[-2] in db_ids
                        and parts[-1] == f"{parts[-2]}.sqlite"):
                    dst = root / parts[-2] / parts[-1]
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(z.read(m))
    except Exception as exc:  # network, quota, bad zip
        log.error("Spider train DBs unavailable (%s); falling back to tables.json DDL", exc)
    return {d: root / d / f"{d}.sqlite" for d in db_ids if (root / d / f"{d}.sqlite").exists()}


def ddl_from_tables(entry: dict) -> str:
    """CREATE TABLE text from a Spider tables.json entry (fallback schema format)."""
    cols = entry["column_names_original"]
    types = entry["column_types"]
    pks = set(entry["primary_keys"])
    fks = {}
    for a, b in entry["foreign_keys"]:
        fks.setdefault(cols[a][0], []).append((cols[a][1], entry["table_names_original"][cols[b][0]],
                                               cols[b][1]))
    out = []
    for ti, tname in enumerate(entry["table_names_original"]):
        defs = [f'"{c}" {types[i]}' + (" PRIMARY KEY" if i in pks else "")
                for i, (t, c) in enumerate(cols) if t == ti]
        defs += [f'FOREIGN KEY ("{c}") REFERENCES "{rt}"("{rc}")' for c, rt, rc in fks.get(ti, [])]
        out.append(f'CREATE TABLE "{tname}" ( ' + ", ".join(defs) + " );")
    return "\n".join(out)


def load_examples(cfg: DictConfig) -> list[dict]:
    t = cfg.lora_train
    raw = repo_path("data/raw")
    syn = json.loads(_download(t.syn_url, raw / "spider_syn" / "train_spider.json",
                               t.syn_sha256).read_text())
    db_ids = {r["db_id"] for r in syn}
    dbs = spider_train_dbs(t, db_ids)
    tables = None
    if len(dbs) < len(db_ids):
        tables = {e["db_id"]: e for e in json.loads(
            _download(t.tables_url, raw / "spider_syn" / "tables.json", t.tables_sha256).read_text())}
        log.warning("Using tables.json DDL for %d of %d train DBs", len(db_ids) - len(dbs),
                    len(db_ids))
    schemas = {d: schema_ddl(str(dbs[d])) if d in dbs else ddl_from_tables(tables[d])
               for d in db_ids}
    return [{"db_id": r["db_id"], "q_orig": r["SpiderQuestion"].strip(),
             "q_syn": r["SpiderSynQuestion"].strip(), "sql": r["query"].strip(),
             "schema": schemas[r["db_id"]]} for r in syn]


def encode(tok, prompt_cfg, ex: dict, question: str, max_len: int):
    prompt = build_prompt(prompt_cfg, tok, ex["schema"], question)
    target = ex["sql"] + "\n" + prompt_cfg.stop_string
    p_ids = tok(prompt, add_special_tokens=False).input_ids
    t_ids = tok(target, add_special_tokens=False).input_ids
    if len(p_ids) + len(t_ids) > max_len:
        return None
    return {"input_ids": p_ids + t_ids, "labels": [-100] * len(p_ids) + t_ids}


def batches(items: list[dict], bs: int, rng: random.Random):
    """Length-bucketed batches (less padding), shuffled order of buckets."""
    idx = sorted(range(len(items)), key=lambda i: len(items[i]["input_ids"]))
    chunks = [idx[i:i + bs] for i in range(0, len(idx), bs)]
    rng.shuffle(chunks)
    return chunks


def collate(items: list[dict], pad_id: int):
    T = max(len(x["input_ids"]) for x in items)
    ids = torch.full((len(items), T), pad_id, dtype=torch.long)
    lab = torch.full((len(items), T), -100, dtype=torch.long)
    att = torch.zeros((len(items), T), dtype=torch.long)
    for b, x in enumerate(items):
        n = len(x["input_ids"])
        ids[b, :n] = torch.tensor(x["input_ids"])
        lab[b, :n] = torch.tensor(x["labels"])
        att[b, :n] = 1
    return ids, att, lab


# --------------------------------------------------------------------------- #
def main() -> None:
    args, cfg = parse(__doc__, lambda p: p.add_argument("--max-steps", type=int, default=None))
    t = cfg.lora_train
    set_seed(t.seed)
    out = run_dir(cfg)
    adapter_dir = out / "adapter"
    if (adapter_dir / "adapter_config.json").exists():
        log.info("Adapter already exists at %s; nothing to do", adapter_dir)
        return
    save_resolved_config(cfg, "config_train.yaml")

    from peft import LoraConfig, get_peft_model
    from transformers import AutoModelForCausalLM, AutoTokenizer, get_cosine_schedule_with_warmup

    tok = AutoTokenizer.from_pretrained(cfg.model.hf_id, revision=cfg.model.revision)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    tok.padding_side = "right"
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = AutoModelForCausalLM.from_pretrained(
        cfg.model.hf_id, revision=cfg.model.revision, dtype=torch.bfloat16,
        low_cpu_mem_usage=True, device_map=str(device) if device.type == "cuda" else None)
    model.config.use_cache = False
    model.gradient_checkpointing_enable()
    model.enable_input_require_grads()
    model = get_peft_model(model, LoraConfig(
        r=t.r, lora_alpha=t.alpha, lora_dropout=t.dropout, bias="none",
        target_modules=list(t.target_modules), task_type="CAUSAL_LM"))
    for p in model.parameters():           # LoRA weights in fp32; base stays bf16
        if p.requires_grad:
            p.data = p.data.float()
    model.to(device)
    n_train = sum(p.numel() for p in model.parameters() if p.requires_grad)
    log.info("Trainable LoRA parameters: %d", n_train)

    examples = load_examples(cfg)
    log.info("%d training examples (%d with a different Spider-Syn wording)", len(examples),
             sum(e["q_orig"] != e["q_syn"] for e in examples))
    rng = random.Random(t.seed)
    enc_orig = [encode(tok, cfg.prompt, e, e["q_orig"], t.max_len) for e in examples]
    enc_syn = [encode(tok, cfg.prompt, e, e["q_syn"], t.max_len) for e in examples]
    keep = [i for i in range(len(examples)) if enc_orig[i] and enc_syn[i]]
    log.info("Kept %d / %d examples within %d tokens", len(keep), len(examples), t.max_len)

    steps_per_epoch = math.ceil(len(keep) / t.batch_size / t.grad_accum)
    total = args.max_steps or steps_per_epoch * t.epochs
    params = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=t.lr, weight_decay=t.weight_decay)
    sched = get_cosine_schedule_with_warmup(opt, int(t.warmup_ratio * total), total)

    step, t0, n_syn_used = 0, time.monotonic(), 0
    model.train()
    for epoch in range(t.epochs):
        items = []
        for i in keep:                      # per-epoch wording choice (syn arm only)
            use_syn = (t.mix == "syn" and examples[i]["q_orig"] != examples[i]["q_syn"]
                       and rng.random() < t.syn_prob)
            n_syn_used += use_syn
            items.append(enc_syn[i] if use_syn else enc_orig[i])
        chunks = batches(items, t.batch_size, rng)
        opt.zero_grad()
        running, n_tok = 0.0, 0
        for ci, chunk in enumerate(chunks):
            ids, att, lab = (x.to(device) for x in collate([items[j] for j in chunk],
                                                           tok.pad_token_id))
            with torch.autocast(device.type, dtype=torch.bfloat16, enabled=device.type == "cuda"):
                loss = model(input_ids=ids, attention_mask=att, labels=lab).loss
            (loss / t.grad_accum).backward()
            running += loss.item()
            n_tok += int((lab != -100).sum())
            if (ci + 1) % t.grad_accum == 0 or ci + 1 == len(chunks):
                torch.nn.utils.clip_grad_norm_(params, 1.0)
                opt.step()
                sched.step()
                opt.zero_grad()
                step += 1
                if step % t.log_every == 0 or step == total:
                    rec = {"step": step, "epoch": epoch, "loss": running / t.grad_accum,
                           "lr": sched.get_last_lr()[0], "target_tokens": n_tok,
                           "elapsed_s": round(time.monotonic() - t0, 1)}
                    append_jsonl(out / "train_log.jsonl", [rec])
                    log.info("step %d/%d loss %.4f (%.0fs)", step, total, rec["loss"],
                             rec["elapsed_s"])
                running, n_tok = 0.0, 0
                if step >= total:
                    break
        if step >= total:
            break

    model.save_pretrained(str(adapter_dir))
    (out / "train_summary.json").write_text(json.dumps({
        "arm": t.mix, "examples_kept": len(keep), "epochs": t.epochs, "steps": step,
        "syn_wordings_used": n_syn_used, "trainable_params": n_train,
        "minutes": round((time.monotonic() - t0) / 60, 1)}, indent=2))
    log.info("Saved adapter to %s (%d steps, %.1f min)", adapter_dir, step,
             (time.monotonic() - t0) / 60)


if __name__ == "__main__":
    main()
