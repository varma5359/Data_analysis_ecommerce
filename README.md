# E-Commerce Sales Data Analysis

A beginner-friendly, Python-based data analysis project that explores an e-commerce sales dataset and produces business insights through summary tables and visualizations.

## Project objectives

- Understand the structure and quality of sales data.
- Clean and prepare data for analysis.
- Calculate revenue, order, product, and customer metrics.
- Identify monthly sales trends and top-performing products.
- Generate charts and a concise business report.

## Tech stack

- Python 3.10+
- pandas
- matplotlib

## Project structure

```text
Data_analysis_ecommerce/
├── data/
│   ├── raw/
│   │   └── ecommerce_sales.csv
│   └── processed/
├── notebooks/
├── reports/
│   └── README.md
├── src/
│   └── ecommerce_analysis/
│       ├── __init__.py
│       ├── data_loader.py
│       ├── cleaning.py
│       ├── analysis.py
│       └── visualization.py
├── .gitignore
├── main.py
└── requirements.txt
```

## Dataset

The project includes a small, illustrative e-commerce orders dataset at `data/raw/ecommerce_sales.csv`. It contains order dates, customer details, product categories, quantities, unit prices, and payment methods. The records are sample data for learning and demonstration, not actual customer transactions.

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/varma5359/Data_analysis_ecommerce.git
   cd Data_analysis_ecommerce
   ```

2. Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the analysis

From the project root:

```bash
python main.py
```

The script cleans the source data, prints key business metrics, saves a cleaned CSV to `data/processed/cleaned_sales.csv`, creates charts in `reports/figures/`, and writes a text summary to `reports/sales_summary.txt`.

## Business questions explored

1. What is the total revenue and number of orders?
2. Which product categories generate the most revenue?
3. Which products sell the most units?
4. How does revenue change month by month?
5. Which cities contribute the most sales?
6. Which payment methods are used most often?

## Extending the project

- Replace the sample CSV with a real dataset using the same column names.
- Add customer retention and repeat-purchase analysis.
- Build an interactive dashboard with Power BI, Tableau, or Streamlit.
- Add SQL-based analysis using a relational database.

## Note

This is an educational starter project. The included dataset is synthetic and should not be interpreted as real business performance.
