"""Config composition: defaults are merged and CLI overrides win."""

from nl2sql_conf.config import load_config


def test_compose_and_override():
    cfg = load_config("configs/experiment/cp2_e1_qwen2.5-coder-0.5b.yaml",
                      ["data.pairs_per_set=7", "generation.batch_size=1"])
    assert cfg.model.hf_id.startswith("Qwen/")
    assert cfg.data.pairs_per_set == 7
    assert cfg.generation.batch_size == 1
    assert cfg.run_name == "cp2_e1_qwen2.5-coder-0.5b"
