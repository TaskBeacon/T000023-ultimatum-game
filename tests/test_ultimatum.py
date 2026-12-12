import runpy
from collections import Counter
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
utils = runpy.run_path(str(ROOT / "src/utils.py"))


def test_baseline():
    cfg = yaml.safe_load((ROOT / "config/config.yaml").read_text(encoding="utf8"))
    c = utils["Controller"](**dict(cfg["controller"], seed=cfg["task"]["overall_seed"], enable_logging=False))
    for b in range(3):
        offers = c.prepare_block(block_idx=b, n_trials=24, conditions=cfg["task"]["conditions"])
        assert Counter(row[0] for row in offers) == dict(fair=8, unfair=8, very_unfair=8)
        for i, row in enumerate(offers, start=1):
            parsed = utils["parse_ultimatum_condition"](row)
            assert parsed["trial_index"] == i and parsed["proposer_share"] + parsed["responder_share"] == 10
    with pytest.raises(ValueError):
        c.prepare_block(block_idx=1, n_trials=3, conditions=["fair", "fair", "very_unfair"])


def test_invalid_offer():
    for row in ["fair", {}, ("unfair", "x", 5, 5, "unfair_P5_R5_t001", 1)]:
        with pytest.raises(ValueError):
            utils["parse_ultimatum_condition"](row)


def test_timeouts():
    rows = [dict(accepted=a, timed_out=t) for a, t in [(True,False), (False,False), (False,True)]]
    assert utils["summarize_decisions"](rows) == (.5, 1)
    assert utils["summarize_decisions"](rows[-1:]) == (None, 1)
