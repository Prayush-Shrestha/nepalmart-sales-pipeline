"""Create a readable business summary from the SQLite sales table."""
import sqlite3
from pathlib import Path

import pandas as pd

from src.config import DATABASE_PATH, REPORT_PATH, ensure_directories
from src.logger import get_logger


def _money(value: float) -> str:
    return f"Rs. {value:,.2f}"


def _section(title: str, values: pd.DataFrame, label: str) -> list[str]:
    lines = ["", title]
    lines.extend(f"- {row[label]}: {_money(row['revenue'])}" for _, row in values.iterrows())
    return lines


def create_sales_report(database_path: Path = DATABASE_PATH, report_path: Path = REPORT_PATH) -> Path:
    """Write an easy-to-scan text report based on loaded sales records."""
    logger = get_logger()
    try:
        with sqlite3.connect(database_path) as connection:
            data = pd.read_sql_query("SELECT * FROM sales", connection)
    except sqlite3.Error as error:
        logger.error("Report creation failed: %s", error)
        raise RuntimeError(f"Report creation failed: {error}") from error
    if data.empty:
        raise ValueError("Cannot create a report because the sales table contains no data.")

    revenue = data["total_sales"].sum()
    lines = [
        "NEPALMART SALES SUMMARY", "=" * 40,
        f"Total number of valid orders: {len(data)}",
        f"Total revenue: {_money(revenue)}",
        f"Average order value: {_money(revenue / len(data))}",
        f"Total items sold: {int(data['quantity'].sum())}",
        f"Date of latest processing: {data['processed_at'].max()}",
    ]
    top_products = data.groupby("product_name", as_index=False)["total_sales"].sum().rename(columns={"total_sales": "revenue"}).sort_values("revenue", ascending=False).head(5)
    by_category = data.groupby("category", as_index=False)["total_sales"].sum().rename(columns={"total_sales": "revenue"}).sort_values("revenue", ascending=False)
    by_city = data.groupby("city", as_index=False)["total_sales"].sum().rename(columns={"total_sales": "revenue"}).sort_values("revenue", ascending=False)
    by_payment = data.groupby("payment_method", as_index=False)["total_sales"].sum().rename(columns={"total_sales": "revenue"}).sort_values("revenue", ascending=False)
    lines += _section("Top 5 products by revenue", top_products, "product_name")
    lines += _section("Revenue by category", by_category, "category")
    lines += _section("Revenue by city", by_city, "city")
    lines += _section("Revenue by payment method", by_payment, "payment_method")
    ensure_directories()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    logger.info("Created sales report at %s", report_path)
    return report_path
