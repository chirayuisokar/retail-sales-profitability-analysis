# Retail Sales & Profitability Analysis with Pandas

A practical business analytics project using Python and Pandas to turn retail order data into useful business insights.

> **Dataset:** Small synthetic sample data created for learning and demonstration. It does not represent a real company or real customers.

## Business problem

A retailer wants to understand whether sales are translating into profit. Revenue alone can hide the effects of product costs, discounts, shipping and returned orders.

This analysis explores:
- Which product categories contribute the most profit?
- Which regions generate the strongest sales and profit?
- How do sales and profit change month by month?
- How do discount levels relate to profitability?
- What is the return rate?
- Are there data-quality issues that could distort results?

## Project structure

```text
retail-sales-profitability-analysis/
├── data/
│   └── retail_orders.csv
├── src/
│   └── analyze_sales.py
├── reports/                 # Generated when the script runs
├── requirements.txt
└── README.md
```

## Run it locally

```bash
git clone https://github.com/chirayuisokar/retail-sales-profitability-analysis.git
cd retail-sales-profitability-analysis
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and run:

```bash
pip install -r requirements.txt
python src/analyze_sales.py
```

The script prints key findings and creates these files in `reports/`:
- `kpis.csv`
- `data_quality_summary.csv`
- `category_performance.csv`
- `regional_performance.csv`
- `monthly_performance.csv`
- `discount_performance.csv`
- `sales_profit_overview.png`

## Data dictionary

| Column | Meaning |
|---|---|
| order_id | Order identifier |
| order_date | Order date |
| region | Sales region |
| category | Product category |
| product | Product name |
| customer_segment | Customer type |
| units | Number of units ordered |
| unit_price | Listed price per unit |
| unit_cost | Cost per unit to the business |
| discount_pct | Discount as a decimal (0.10 = 10%) |
| shipping_cost | Shipping cost for the order |
| returned | Whether the order was returned |

## Metrics and assumptions

- **Gross sales** = units × unit price.
- **Discount amount** = gross sales × discount rate.
- **Net sales** = gross sales − discount amount.
- **Profit** = net sales − cost of goods − shipping cost.
- **Profit margin** = profit ÷ recognized net sales × 100.
- Returned orders are excluded from recognized sales and profit, but included when calculating the return rate.
- Missing discount values are filled with 0%, assuming no recorded discount means the listed price was charged. This is an explicit assumption and should be validated with a real business.
- The dataset intentionally includes a duplicate row and missing discount values for data-cleaning practice.

## Pandas concepts demonstrated

`read_csv()`, `duplicated()`, `drop_duplicates()`, `isna()`, `fillna()`, boolean filtering, calculated columns, datetime accessors, `groupby()`, `agg()`, `sort_values()` and `to_csv()`.

## Possible next steps

- Expand the dataset with more realistic, varied records.
- Analyze customer retention and repeat purchases.
- Compare average order value by customer segment.
- Investigate return reasons.
- Add automated tests for data cleaning and metric calculations.
- Build a dashboard using Power BI or Streamlit.

**Project goal:** demonstrate how raw business data can be cleaned, analyzed and converted into actionable insights with Pandas.
