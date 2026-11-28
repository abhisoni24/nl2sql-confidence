"""Record the software and hardware a run used (for the replication package).

    python scripts/env_report.py --out results/environment.json

Writes Python, OS, package versions, CUDA and GPU details, CPU count, RAM and the git
commit. scripts/reproduce.sh calls it first, so every replication leaves this record.
"""

from __future__ import annotations

import argparse
import importlib
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

PACKAGES = ["torch", "transformers", "tokenizers", "accelerate", "peft", "safetensors",
            "huggingface_hub", "omegaconf", "numpy", "pandas", "scipy", "sklearn",
            "matplotlib"]


def version(name: str) -> str | None:
    try:
        return getattr(importlib.import_module(name), "__version__", "unknown")
    except Exception:
        return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/environment.json")
    a = ap.parse_args()
    root = Path(__file__).resolve().parents[1]
    info = {"time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "python": sys.version.split()[0], "platform": platform.platform(),
            "cpu_count": os.cpu_count(), "packages": {p: version(p) for p in PACKAGES}}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30, 1)
    except (ValueError, OSError, AttributeError):
        info["ram_gb"] = None
    try:
        import torch
        info["cuda"] = torch.version.cuda
        info["gpus"] = [{"name": torch.cuda.get_device_name(i),
                         "memory_gb": round(torch.cuda.get_device_properties(i).total_memory / 2**30, 1)}
                        for i in range(torch.cuda.device_count())]
    except Exception:
        info["cuda"], info["gpus"] = None, []
    try:
        info["git_commit"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, text=True,
                                            capture_output=True).stdout.strip() or None
    except Exception:
        info["git_commit"] = None
    out = root / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(info, indent=2))
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
