"""Make sure the raw data every later stage reads is on local disk (cheap if present).

prepare_data.py downloads/extracts data, but on a fresh runtime (e.g. Colab after a
disconnect) prepare is already marked done while data/raw/ is empty. The CP3 driver
calls this first so evaluation, verification and feature extraction always find the DBs.

    python scripts/ensure_data.py
"""

from __future__ import annotations

from nl2sql_conf.config import load_config
from nl2sql_conf.data import ensure_raw_data
from nl2sql_conf.text2sql_data import ensure_t2s_data
from nl2sql_conf.utils import get_logger

log = get_logger("ensure_data")

if __name__ == "__main__":
    ensure_raw_data(load_config("configs/experiment/cp2_e1_qwen2.5-coder-0.5b.yaml"))
    for exp in ("configs/experiment/cp3_adv_qwen2.5-coder-0.5b.yaml",):
        ensure_t2s_data(load_config(exp))
    log.info("Dr.Spider and Advising data present")
