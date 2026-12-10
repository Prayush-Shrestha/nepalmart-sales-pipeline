from pathlib import Path

import pandas as pd
import pytest

from src.transform import clean_sales_data


def sample_data() -> pd.DataFrame:
    return pd.DataFrame([
        ["A1", "2026-01-01", "Asha", "Kettle", "Home & Kitchen", 2, 1000, "Kathmandu", "eSewa"],
        ["A1", "2026-01-01", "Asha", "Kettle", "Home & Kitchen", 2, 1000, "Kathmandu", "eSewa"],
        ["A2", "wrong-date", "Bikash", "Shoes", "Fashion", 1, 2000, "Pokhara", "Card"],
        ["A3", "2026-01-03", "Chetan", "Bag", "Fashion", 1, 1000, None, "Khalti"],
        ["A4", "2026-01-04", "Dipa", "Ball", "Sports", 0, 500, "Lalitpur", "Card"],
        ["A5", "2026-01-05", "Esha", "Rice", "Groceries", 1, -500, "Bhaktapur", "Cash on Delivery"],
    ], columns=["order_id", "order_date", "customer_name", "product_name", "category", "quantity", "unit_price", "city", "payment_method"])


@pytest.fixture
def cleaned(tmp_path: Path):
    return clean_sales_data(sample_data(), tmp_path / "cleaned.csv")[0]


def test_duplicate_order_ids_are_removed(cleaned):
    assert cleaned["order_id"].tolist() == ["A1"]


def test_invalid_dates_are_removed(cleaned):
    assert "A2" not in cleaned["order_id"].values


def test_missing_required_values_are_removed(cleaned):
    assert "A3" not in cleaned["order_id"].values


def test_zero_or_negative_quantity_is_removed(cleaned):
    assert "A4" not in cleaned["order_id"].values


def test_zero_or_negative_price_is_removed(cleaned):
    assert "A5" not in cleaned["order_id"].values


def test_total_sales_is_calculated_correctly(cleaned):
    assert cleaned.loc[0, "total_sales"] == 2000
