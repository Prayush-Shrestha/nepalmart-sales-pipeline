"""Central paths for the NepalMart project."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "nepalmart_sales.csv"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_sales.csv"
DATABASE_PATH = PROJECT_ROOT / "database" / "nepalmart.db"
REPORT_PATH = PROJECT_ROOT / "reports" / "sales_summary.txt"
LOG_PATH = PROJECT_ROOT / "logs" / "pipeline.log"


def ensure_directories() -> None:
    """Create output folders before the pipeline writes files."""
    for path in (PROCESSED_DATA_PATH, DATABASE_PATH, REPORT_PATH, LOG_PATH):
        path.parent.mkdir(parents=True, exist_ok=True)
