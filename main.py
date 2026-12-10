"""Command-line entry point for the NepalMart sales pipeline."""
from src.config import LOG_PATH
from src.pipeline import run_pipeline


def main() -> None:
    result = run_pipeline()
    print("\n" + "=" * 40)
    print("NEPALMART SALES PIPELINE COMPLETE")
    print("=" * 40)
    print(f"Raw records: {result['raw_count']}")
    print(f"Valid records: {result['valid_count']}")
    print(f"Removed invalid records: {result['removed_count']}")
    print(f"New database records inserted: {result['inserted_count']}")
    print("Database: database/nepalmart.db")
    print("Cleaned CSV: data/processed/cleaned_sales.csv")
    print("Report: reports/sales_summary.txt")
    print("Logs: logs/pipeline.log")
    print("=" * 40)


if __name__ == "__main__":
    main()
