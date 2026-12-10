"""Logging setup shared by every pipeline step."""
import logging

from src.config import LOG_PATH, ensure_directories


def get_logger() -> logging.Logger:
    """Return a logger that writes both to the terminal and a log file."""
    ensure_directories()
    logger = logging.getLogger("nepalmart_pipeline")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        file_handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
        console_handler = logging.StreamHandler()
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    return logger
