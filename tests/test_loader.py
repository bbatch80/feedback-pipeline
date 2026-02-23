"""Tests for CSV loading and validation."""

import pytest
import pandas as pd

from feedback_pipeline.loader import load_feedback, REQUIRED_COLUMNS
from feedback_pipeline.config import CSV_PATH


class TestLoadFeedback:
    def test_loads_real_csv(self):
        df = load_feedback(CSV_PATH)
        assert isinstance(df, pd.DataFrame)
        assert len(df) == 25

    def test_has_required_columns(self):
        df = load_feedback(CSV_PATH)
        assert REQUIRED_COLUMNS.issubset(set(df.columns))

    def test_parses_dates(self):
        df = load_feedback(CSV_PATH)
        assert pd.api.types.is_datetime64_any_dtype(df["date"])

    def test_no_empty_feedback(self):
        df = load_feedback(CSV_PATH)
        assert df["feedback"].notna().all()

    def test_missing_file_raises(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_feedback(tmp_path / "nonexistent.csv")

    def test_missing_columns_raises(self, tmp_path):
        bad_csv = tmp_path / "bad.csv"
        bad_csv.write_text("name,value\nAlice,100\n")
        with pytest.raises(ValueError, match="missing required columns"):
            load_feedback(bad_csv)
