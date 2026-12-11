from pathlib import Path

import pandas as pd
import pytest

from portfolio.analysis import fit_baseline, load_data, summarize

DATA = Path(__file__).parents[1] / "data" / "customers.csv"


def test_load_and_summarize_example_data():
    data = load_data(DATA)
    summary = summarize(data)
    assert summary["rows"] == 120
    assert "monthly_spend" in summary["columns"]


def test_baseline_returns_score_in_valid_range():
    data = load_data(DATA)
    _, score = fit_baseline(data)
    assert 0.0 <= score <= 1.0


def test_rejects_missing_columns(tmp_path):
    bad = tmp_path / "bad.csv"
    pd.DataFrame({"churned": [0]}).to_csv(bad, index=False)
    with pytest.raises(ValueError, match="missing required columns"):
        load_data(bad)
