"""Data-cleaning logic for NepalMart sales."""
from datetime import datetime
from pathlib import Path

import pandas as pd

from src.config import PROCESSED_DATA_PATH, ensure_directories
from src.logger import get_logger

REQUIRED_COLUMNS = ["order_id", "order_date", "product_name", "quantity", "unit_price", "city"]
TEXT_COLUMNS = ["order_id", "customer_name", "product_name", "category", "city", "payment_method"]


def clean_sales_data(data: pd.DataFrame, output_path: Path = PROCESSED_DATA_PATH):
    """Clean sales data, save it to CSV, and return counts for the run summary."""
    logger = get_logger()
    missing_columns = set(REQUIRED_COLUMNS) - set(data.columns)
    if missing_columns:
        raise ValueError(f"Raw data is missing required columns: {sorted(missing_columns)}")

    raw_count = len(data)
    cleaned = data.copy()

    # Normalize text before validation so whitespace-only required values are rejected.
    for column in TEXT_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].astype("string").str.strip()
            cleaned[column] = cleaned[column].replace("", pd.NA)

    cleaned = cleaned.drop_duplicates(subset="order_id", keep="first")
    cleaned = cleaned.dropna(subset=REQUIRED_COLUMNS)

    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"], errors="coerce")
    cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    cleaned["unit_price"] = pd.to_numeric(cleaned["unit_price"], errors="coerce")
    cleaned = cleaned.dropna(subset=["order_date", "quantity", "unit_price"])
    cleaned = cleaned[(cleaned["quantity"] > 0) & (cleaned["unit_price"] > 0)].copy()

    cleaned["quantity"] = cleaned["quantity"].astype(int)
    cleaned["order_date"] = cleaned["order_date"].dt.strftime("%Y-%m-%d")
    cleaned["unit_price"] = cleaned["unit_price"].round(2)
    cleaned["total_sales"] = (cleaned["quantity"] * cleaned["unit_price"]).round(2)
    cleaned["processed_at"] = datetime.now().astimezone().isoformat(timespec="seconds")
    cleaned = cleaned.reset_index(drop=True)

    ensure_directories()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_path, index=False)
    removed_count = raw_count - len(cleaned)
    logger.info("Transformed %s records; %s valid and %s removed", raw_count, len(cleaned), removed_count)
    logger.info("Saved cleaned CSV to %s", output_path)
    return cleaned, raw_count, len(cleaned), removed_count
