"""Run the complete e-commerce sales analysis from the project root."""

from pathlib import Path

from src.ecommerce_analysis.analysis import (
    get_key_metrics,
    monthly_revenue,
    orders_by_payment_method,
    revenue_by_category,
    revenue_by_city,
    top_products,
)
from src.ecommerce_analysis.cleaning import clean_sales_data
from src.ecommerce_analysis.data_loader import load_sales_data
from src.ecommerce_analysis.visualization import create_charts


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "raw" / "ecommerce_sales.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "reports"


def main() -> None:
    """Load, clean, analyze, and report on e-commerce sales."""
    raw_data = load_sales_data(DATA_FILE)
    sales_data = clean_sales_data(raw_data)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    sales_data.to_csv(PROCESSED_DIR / "cleaned_sales.csv", index=False)

    metrics = get_key_metrics(sales_data)
    category_data = revenue_by_category(sales_data)
    product_data = top_products(sales_data)
    monthly_data = monthly_revenue(sales_data)
    city_data = revenue_by_city(sales_data)
    payment_data = orders_by_payment_method(sales_data)

    print("\n========== E-COMMERCE SALES OVERVIEW ==========")
    for metric, value in metrics.items():
        print(f"{metric.replace('_', ' ').title()}: {value:,.2f}" if isinstance(value, float)
              else f"{metric.replace('_', ' ').title()}: {value:,}")

    print("\nRevenue by category")
    print(category_data.to_string(index=False))
    print("\nTop products by revenue")
    print(product_data.to_string(index=False))
    print("\nRevenue by city")
    print(city_data.to_string(index=False))
    print("\nOrders by payment method")
    print(payment_data.to_string(index=False))

    create_charts(category_data, monthly_data, city_data, REPORTS_DIR / "figures")

    summary_lines = [
        "E-COMMERCE SALES SUMMARY",
        "========================",
        *[f"{key.replace('_', ' ').title()}: {value}" for key, value in metrics.items()],
        "",
        "Revenue by category:",
        category_data.to_string(index=False),
        "",
        "Top products by revenue:",
        product_data.to_string(index=False),
        "",
        "Revenue by city:",
        city_data.to_string(index=False),
        "",
        "Orders by payment method:",
        payment_data.to_string(index=False),
    ]
    (REPORTS_DIR / "sales_summary.txt").write_text("\n".join(summary_lines), encoding="utf-8")
    print(f"\nAnalysis complete. Reports saved in: {REPORTS_DIR}")


if __name__ == "__main__":
    main()
