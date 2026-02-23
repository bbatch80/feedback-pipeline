"""CSV loader — reads raw feedback data into a pandas DataFrame."""

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"id", "customer_id", "date", "product", "feedback"}


def load_feedback(csv_path: Path) -> pd.DataFrame:
    """Load and validate the feedback CSV.

    Args:
        csv_path: Path to the CSV file.

    Returns:
        DataFrame with parsed dates and no missing feedback text.

    Raises:
        FileNotFoundError: If the CSV file doesn't exist.
        ValueError: If required columns are missing.
    """
    if not csv_path.exists():
        raise FileNotFoundError(f"Feedback CSV not found: {csv_path}")

    df = pd.read_csv(csv_path)

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {missing}")

    df["date"] = pd.to_datetime(df["date"])

    # Drop rows where feedback text is empty
    df = df.dropna(subset=["feedback"])

    return df
