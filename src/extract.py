"""Extract raw NepalMart sales data from CSV."""
from pathlib import Path

import pandas as pd

from src.config import RAW_DATA_PATH
from src.logger import get_logger


def extract_sales_data(file_path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """Read the raw CSV and provide a clear, logged error when it cannot be read."""
    logger = get_logger()
    if not file_path.exists():
        message = f"Raw data file was not found: {file_path}"
        logger.error(message)
        raise FileNotFoundError(message)
    try:
        data = pd.read_csv(file_path)
    except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
        message = f"Could not read raw data file '{file_path}': {error}"
        logger.error(message)
        raise RuntimeError(message) from error
    logger.info("Extracted %s raw records from %s", len(data), file_path)
    return data
