"""Functions for loading the source sales dataset."""

from pathlib import Path

import pandas as pd


def load_sales_data(file_path: str | Path) -> pd.DataFrame:
    """Load sales records from a CSV file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Sales dataset not found: {path}")
    return pd.read_csv(path)
