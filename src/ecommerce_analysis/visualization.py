"""Chart creation functions for the sales report."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def create_charts(
    category_data: pd.DataFrame,
    monthly_data: pd.DataFrame,
    city_data: pd.DataFrame,
    output_dir: str | Path,
) -> None:
    """Save category, monthly, and city sales charts."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 5))
    plt.bar(category_data["category"], category_data["revenue"])
    plt.title("Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(output_path / "revenue_by_category.png", dpi=150)
    plt.close()

    plt.figure(figsize=(9, 5))
    plt.plot(monthly_data["month"], monthly_data["revenue"], marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(output_path / "monthly_revenue.png", dpi=150)
    plt.close()

    plt.figure(figsize=(9, 5))
    plt.bar(city_data["city"], city_data["revenue"])
    plt.title("Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Revenue")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(output_path / "revenue_by_city.png", dpi=150)
    plt.close()
