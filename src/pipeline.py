"""Orchestrate NepalMart's extract, transform, load, and report steps."""
from src.config import DATABASE_PATH, PROCESSED_DATA_PATH, REPORT_PATH
from src.extract import extract_sales_data
from src.load import load_sales_data
from src.logger import get_logger
from src.report import create_sales_report
from src.transform import clean_sales_data


def run_pipeline() -> dict:
    """Run ETL safely and return the details needed by the command-line program."""
    logger = get_logger()
    logger.info("Pipeline started")
    try:
        raw_data = extract_sales_data()
        cleaned_data, raw_count, valid_count, removed_count = clean_sales_data(raw_data)
        inserted_count = load_sales_data(cleaned_data)
        create_sales_report()
        logger.info("Pipeline completed successfully")
        return {"raw_count": raw_count, "valid_count": valid_count, "removed_count": removed_count, "inserted_count": inserted_count, "database": DATABASE_PATH, "cleaned_csv": PROCESSED_DATA_PATH, "report": REPORT_PATH}
    except Exception:
        logger.exception("Pipeline stopped because of an error")
        raise
