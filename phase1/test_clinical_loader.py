# tests/test_clinical_loader.py
import pandas as pd
import numpy as np
from src.diagnostics import validate_schema, summarize_age, plot_age_hist

def test_validate_schema_ok():
    df = pd.DataFrame({"age": [30, 40], "sex": ["M", "F"]})
    validate_schema(df, required={"age": "number", "sex": "string"})  # should not raise

def test_validate_schema_missing_column_raises():
    df = pd.DataFrame({"age": [30, 40]})
    try:
        validate_schema(df, required={"age": "number", "sex": "string"})
        assert False, "Expected schema validation to fail"
    except ValueError as e:
        assert "sex" in str(e)

def test_summarize_age_stats():
    df = pd.DataFrame({"age": [20, 30, 50, np.nan]})
    stats = summarize_age(df, col="age", dropna=True)
    assert stats["min"] == 20 and stats["max"] == 50 and stats["count"] == 3

def test_plot_age_hist_returns_axes(matplotlib_rc):
    df = pd.DataFrame({"age": [20, 30, 40]})
    ax = plot_age_hist(df, col="age", bins=5)
    assert hasattr(ax, "figure")

