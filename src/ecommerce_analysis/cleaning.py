"""Data preparation functions for sales records."""

import pandas as pd


def clean_sales_data(data: pd.DataFrame) -> pd.DataFrame:
    """Clean sales data and add a calculated revenue column."""
    cleaned = data.copy()
    cleaned.columns = cleaned.columns.str.strip().str.lower()

    required_columns = {
        "order_id", "order_date", "customer_id", "city", "product",
        "category", "quantity", "unit_price", "payment_method",
    }
    missing = required_columns.difference(cleaned.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"], errors="coerce")
    cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    cleaned["unit_price"] = pd.to_numeric(cleaned["unit_price"], errors="coerce")
    cleaned = cleaned.dropna(subset=["order_id", "order_date", "quantity", "unit_price"])
    cleaned = cleaned.drop_duplicates(subset=["order_id"])
    cleaned = cleaned[(cleaned["quantity"] > 0) & (cleaned["unit_price"] >= 0)]
    cleaned["revenue"] = cleaned["quantity"] * cleaned["unit_price"]
    cleaned["month"] = cleaned["order_date"].dt.to_period("M").astype(str)
    return cleaned.reset_index(drop=True)
