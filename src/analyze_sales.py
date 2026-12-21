"""Clean and analyze the sample retail orders dataset using Pandas."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "retail_orders.csv"
REPORTS = ROOT / "reports"


def main():
    REPORTS.mkdir(exist_ok=True)
    df = pd.read_csv(DATA_PATH)
    rows_before = len(df)
    duplicate_count = int(df.duplicated().sum())
    missing_before = int(df.isna().sum().sum())

    df = df.drop_duplicates().copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    missing_discounts = int(df["discount_pct"].isna().sum())
    df["discount_pct"] = df["discount_pct"].fillna(0)

    # Explicit business assumption: a missing discount means no discount.
    df["gross_sales"] = df["units"] * df["unit_price"]
    df["discount_amount"] = df["gross_sales"] * df["discount_pct"]
    df["net_sales"] = df["gross_sales"] - df["discount_amount"]
    df["product_cost"] = df["units"] * df["unit_cost"]
    df["profit"] = df["net_sales"] - df["product_cost"] - df["shipping_cost"]

    # Returned orders are excluded from recognized sales and profit.
    df["recognized_sales"] = df["net_sales"].where(~df["returned"], 0)
    df["recognized_profit"] = df["profit"].where(~df["returned"], 0)

    completed = df.loc[~df["returned"]]
    total_sales = completed["recognized_sales"].sum()
    total_profit = completed["recognized_profit"].sum()
    kpis = pd.DataFrame({
        "metric": ["orders_after_deduplication", "returned_order_rate_pct",
                   "recognized_net_sales", "recognized_profit", "profit_margin_pct"],
        "value": [len(df), df["returned"].mean() * 100, total_sales,
                  total_profit, (total_profit / total_sales * 100) if total_sales else 0]
    })
    kpis.to_csv(REPORTS / "kpis.csv", index=False)

    quality = pd.DataFrame({
        "metric": ["rows_before_cleaning", "duplicate_rows_removed",
                   "missing_values_before_cleaning", "missing_discounts_filled_with_zero"],
        "value": [rows_before, duplicate_count, missing_before, missing_discounts]
    })
    quality.to_csv(REPORTS / "data_quality_summary.csv", index=False)

    category = completed.groupby("category").agg(
        orders=("order_id", "count"),
        net_sales=("recognized_sales", "sum"),
        profit=("recognized_profit", "sum")
    ).sort_values("profit", ascending=False)
    category.to_csv(REPORTS / "category_performance.csv")

    region = completed.groupby("region").agg(
        orders=("order_id", "count"),
        net_sales=("recognized_sales", "sum"),
        profit=("recognized_profit", "sum")
    ).sort_values("profit", ascending=False)
    region.to_csv(REPORTS / "regional_performance.csv")

    monthly = completed.assign(month=completed["order_date"].dt.to_period("M").astype(str))
    monthly_report = monthly.groupby("month").agg(
        net_sales=("recognized_sales", "sum"),
        profit=("recognized_profit", "sum")
    ).sort_index()
    monthly_report.to_csv(REPORTS / "monthly_performance.csv")

    discount = completed.assign(discount_band=pd.cut(
        completed["discount_pct"], bins=[-0.001, 0, 0.10, 0.20, 1],
        labels=["0%", "1-10%", "11-20%", "Above 20%"]
    )).groupby("discount_band", observed=False).agg(
        orders=("order_id", "count"),
        net_sales=("recognized_sales", "sum"),
        profit=("recognized_profit", "sum")
    )
    discount.to_csv(REPORTS / "discount_performance.csv")

    ax = monthly_report[["net_sales", "profit"]].plot(
        kind="bar", figsize=(9, 5), title="Monthly Net Sales and Profit"
    )
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(REPORTS / "sales_profit_overview.png", dpi=160)
    plt.close()

    print("RETAIL SALES & PROFITABILITY SUMMARY")
    print(kpis.to_string(index=False))
    print("\nProfit by category:")
    print(category.to_string())


if __name__ == "__main__":
    main()
