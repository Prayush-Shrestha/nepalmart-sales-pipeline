"""Load cleaned sales data into SQLite."""
import sqlite3
from pathlib import Path

import pandas as pd

from src.config import DATABASE_PATH, ensure_directories
from src.logger import get_logger

CREATE_SALES_TABLE = """
CREATE TABLE IF NOT EXISTS sales (
    order_id TEXT UNIQUE NOT NULL,
    order_date TEXT NOT NULL,
    customer_name TEXT,
    product_name TEXT NOT NULL,
    category TEXT,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    city TEXT NOT NULL,
    payment_method TEXT,
    total_sales REAL NOT NULL,
    processed_at TEXT NOT NULL
)
"""


def load_sales_data(data: pd.DataFrame, database_path: Path = DATABASE_PATH) -> int:
    """Insert valid rows while ignoring order IDs already loaded in earlier runs."""
    logger = get_logger()
    ensure_directories()
    database_path.parent.mkdir(parents=True, exist_ok=True)
    columns = ["order_id", "order_date", "customer_name", "product_name", "category", "quantity", "unit_price", "city", "payment_method", "total_sales", "processed_at"]
    sql = f"INSERT OR IGNORE INTO sales ({', '.join(columns)}) VALUES ({', '.join(['?'] * len(columns))})"
    try:
        with sqlite3.connect(database_path) as connection:
            connection.execute(CREATE_SALES_TABLE)
            before = connection.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
            # Convert nullable Pandas values (such as a missing customer name) to SQLite NULL.
            database_rows = data[columns].astype(object).where(pd.notna(data[columns]), None)
            rows = database_rows.itertuples(index=False, name=None)
            connection.executemany(sql, rows)
            after = connection.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
        inserted = after - before
        logger.info("Loaded %s new records into database %s", inserted, database_path)
        return inserted
    except sqlite3.Error as error:
        logger.error("Database load failed: %s", error)
        raise RuntimeError(f"Database load failed: {error}") from error
