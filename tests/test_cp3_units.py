"""Unit tests for CP3 additions: text2sql-data groups, prompts with demos, selective
prediction helpers, length residuals, tables.json DDL, transfer-free pieces."""

import json
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from omegaconf import OmegaConf

from nl2sql_conf.prompting import user_message
from nl2sql_conf.text2sql_data import (build_groups, detok, fill, result_kind,
                                       sample_pairs_t2s)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze import _apply, _risk_coverage, _threshold_for, length_residual  # noqa: E402
from train_lora import ddl_from_tables  # noqa: E402


def test_fill_longest_first_and_detok():
    assert fill("number1 and number10", {"number1": "5", "number10": "7"}) == "5 and 7"
    assert detok("What 's the time ?") == "What's the time?"
    assert detok("Is n't it , really ?") == "Isn't it, really?"


def test_result_kind():
    assert result_kind("SELECT COUNT( * ) > 0 FROM t") == "boolean"
    assert result_kind("SELECT COUNT(DISTINCT a) FROM t") == "count"
    assert result_kind("SELECT a FROM t WHERE b = 1") == "rows"


def _toy(tmp_path):
    db = tmp_path / "toy.sqlite"
    con = sqlite3.connect(db)
    con.executescript("CREATE TABLE c(dept TEXT, num INT); INSERT INTO c VALUES ('EECS', 281);")
    con.commit()
    con.close()
    records = [
        {   # first assignment (num 999) is empty, second (281) is not -> 281 is chosen
            "sql": ['SELECT num FROM c WHERE dept = "dept0" AND num = num0 ;'],
            "variables": [{"name": "dept0", "example": "EECS", "location": "sql-only"},
                          {"name": "num0", "example": "1", "location": "both"}],
            "sentences": [{"text": "Is num0 offered ?", "variables": {"num0": "999"}},
                          {"text": "Do they offer num0 ?", "variables": {"num0": "281"}},
                          {"text": "Is num0 offered ?", "variables": {"num0": "281"}}]},
        {   # always empty -> dropped
            "sql": ["SELECT num FROM c WHERE num = 5 ;"], "variables": [],
            "sentences": [{"text": "a ?", "variables": {}}, {"text": "b ?", "variables": {}}]},
        {   # single text -> dropped
            "sql": ["SELECT COUNT( * ) > 0 FROM c ;"], "variables": [],
            "sentences": [{"text": "any ?", "variables": {}}]},
    ]
    js = tmp_path / "toy.json"
    js.write_text(json.dumps(records))
    return js, db


def test_build_groups_and_pairs(tmp_path):
    js, db = _toy(tmp_path)
    cfg = OmegaConf.create({"seed": 0, "data": {
        "t2s_name": "toy", "gold_timeout_s": 5, "max_rewrites_per_query": 20,
        "anchor_seed": 0, "max_groups": None, "n_shot": 0}})
    groups, stats = build_groups(cfg, js, db)
    assert stats["usable"] == 1 and stats["always_empty"] == 1
    assert stats["fewer_than_2_texts"] == 1
    g = groups[0]
    assert g["gold_sql"] == 'SELECT num FROM c WHERE dept = "EECS" AND num = 281 ;'
    assert g["questions"] == ["Is 281 offered?", "Do they offer 281?"]
    pairs, examples, group_rows, demos = sample_pairs_t2s(cfg, groups)
    assert len(examples) == 2 and len(pairs) == 1 and demos == []
    p = pairs[0]
    assert p.clean_uid != p.perturbed_uid and p.set_name == "toy_rows"
    assert {examples[p.clean_uid].gold_sql, examples[p.perturbed_uid].gold_sql} == {g["gold_sql"]}
    assert set(group_rows[0]["uids"]) == set(examples)


def test_user_message_with_and_without_demos():
    pc = OmegaConf.create({"user_template": "S:{schema}\n{demos}Q: {question}",
                           "demo_template": "EQ: {question}\nES: {sql}\n"})
    assert user_message(pc, "x", "q?") == "S:x\nQ: q?"
    msg = user_message(pc, "x", "q?", [{"question": "a", "sql": "SELECT 1"}])
    assert msg == "S:x\nEQ: a\nES: SELECT 1\n\nQ: q?"
    plain = OmegaConf.create({"user_template": "S:{schema} Q: {question}"})
    assert user_message(plain, "x", "q?", [{"question": "a", "sql": "b"}]) == "S:x Q: q?"


def test_threshold_transfer_helpers():
    conf = np.array([0.9, 0.8, 0.8, 0.5, 0.2])
    ok = np.array([1, 1, 0, 1, 0])
    cov, risk = _risk_coverage(conf, ok)
    assert np.allclose(cov, [0.2, 0.4, 0.6, 0.8, 1.0])
    assert np.allclose(risk, [0, 0, 1 / 3, 1 / 4, 2 / 5])
    # Risk <= 0.30: the tie at 0.8 must go in or out together; cutting at 0.5 gives 0.25.
    assert _threshold_for(conf, ok, 0.30) == 0.5
    assert _threshold_for(conf, ok, 0.0) == 0.9
    assert np.isnan(_threshold_for(np.array([0.5]), np.array([0]), 0.1))
    assert _apply(conf, ok, 0.5) == {"coverage": 0.8, "risk": 0.25}
    assert _apply(conf, ok, float("nan")) == {"coverage": 0.0, "risk": None}


def test_length_residual_removes_pure_length_effect():
    n_c = np.array([5, 10, 20, 40, 80], float)
    n_p = n_c * 2
    df = pd.DataFrame({"n_tokens_c": n_c, "n_tokens_p": n_p,
                       "s_c": -0.5 * np.log1p(n_c), "s_p": -0.5 * np.log1p(n_p)})
    rc, rp = length_residual(df, "s")
    assert np.allclose(rc, 0, atol=1e-9) and np.allclose(rp, 0, atol=1e-9)


def test_ddl_from_tables():
    entry = {"table_names_original": ["a", "b"],
             "column_names_original": [[-1, "*"], [0, "id"], [1, "a_id"]],
             "column_types": ["text", "number", "number"],
             "primary_keys": [1], "foreign_keys": [[2, 1]]}
    ddl = ddl_from_tables(entry)
    assert 'CREATE TABLE "a" ( "id" number PRIMARY KEY );' in ddl
    assert 'FOREIGN KEY ("a_id") REFERENCES "a"("id")' in ddl
