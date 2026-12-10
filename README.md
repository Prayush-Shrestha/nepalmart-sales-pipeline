# NepalMart Sales Data Pipeline

A professional, beginner-friendly data engineering portfolio project for a fictional Nepal-based e-commerce company. It turns raw sales CSV data into clean, queryable SQLite data, a business report, and an interactive dashboard.

> NepalMart is fictional and this project is created solely for learning and portfolio purposes. It uses no private data, real company logos, or external APIs.

## Dashboard screenshot

Run the dashboard locally and add a screenshot here for your portfolio:

`![NepalMart Sales Dashboard](docs/dashboard-screenshot.png)`

## Objective

Demonstrate a complete, understandable ETL workflow: validate messy sales records, calculate revenue, store reliable data, communicate insights, and test the cleaning rules.

## Architecture

```text
Raw CSV → Extract → Transform → SQLite → Report + Streamlit Dashboard
```

## Key features

- Realistic sales data across Kathmandu, Pokhara, Lalitpur, Bhaktapur, Chitwan, Biratnagar, Butwal, and Dharan
- Duplicate detection, date validation, missing-value checks, and numeric validation
- NPR currency throughout (`Rs.`)
- Idempotent SQLite loads: re-running the pipeline does not duplicate order IDs
- Text business summary, terminal/file logging, Plotly visualizations, and Pytest coverage

## Tech stack

Python 3, Pandas, SQLite3, Streamlit, Plotly, Pytest, and the standard `logging` module.

## Folder structure

```text
nepalmart-sales-pipeline/
├── data/raw/nepalmart_sales.csv
├── data/processed/cleaned_sales.csv
├── database/nepalmart.db
├── dashboard/app.py
├── logs/pipeline.log
├── reports/sales_summary.txt
├── src/                 # Extract, transform, load, report, and orchestration
├── tests/test_transform.py
├── main.py
└── requirements.txt
```

## Installation (Windows + VS Code)

1. Open this folder in VS Code and open **Terminal → New Terminal**.
2. Confirm Python is available with `python --version`.
3. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in that terminal, then activate it again.

4. Install project dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the pipeline

```powershell
python main.py
```

This creates `data/processed/cleaned_sales.csv`, `database/nepalmart.db`, `reports/sales_summary.txt`, and `logs/pipeline.log`.

## Run the dashboard

Run the pipeline once first, then:

```powershell
streamlit run dashboard/app.py
```

Use the sidebar to filter by city, category, and payment method.

## Run tests

```powershell
pytest
```

## Sample output

```text
========================================
NEPALMART SALES PIPELINE COMPLETE
========================================
Raw records: 60
Valid records: 51
Removed invalid records: 9
Database: database/nepalmart.db
Cleaned CSV: data/processed/cleaned_sales.csv
Report: reports/sales_summary.txt
Logs: logs/pipeline.log
========================================
```

## Skills demonstrated

ETL, Pandas, SQL, SQLite, data cleaning, testing, logging, and dashboarding.

## Why this project is useful

Sales data often arrives with duplicate orders, missing values, and invalid dates or prices. This project demonstrates how a data engineer turns that raw input into consistent data that can be queried and understood. It is useful for learning ETL, practicing SQL and Python, and explaining an end-to-end portfolio project to recruiters.

The included data covers eight Nepalese cities and deliberately contains errors. The dashboard and report turn the cleaned orders into information that can help a business compare products, locations, and payment methods. All amounts are in Nepalese rupees (NPR).

## How the pipeline works

1. **Extract:** `src/extract.py` checks for the raw CSV and reads it into a Pandas DataFrame. It logs the number of input rows.
2. **Transform:** `src/transform.py` cleans the data, calculates sales, and saves the cleaned CSV.
3. **Load:** `src/load.py` creates the SQLite `sales` table and inserts valid orders. A unique order ID prevents duplicate inserts.
4. **Report:** `src/report.py` reads the database and writes a business summary. The dashboard reads the same database.

`src/pipeline.py` runs these steps in order, `src/config.py` holds paths, and `src/logger.py` configures terminal and file logs. `main.py` starts the pipeline and prints the result. If a step fails, the pipeline stops and records the error.

## Why each technology is used

| Technology | Purpose |
| --- | --- |
| Python 3 | Connects and runs all pipeline steps. |
| Pandas | Reads, cleans, transforms, and summarizes tabular data. |
| SQLite and Python sqlite3 | Store and query data locally without a database server. |
| Streamlit | Displays an interactive dashboard in a browser. |
| Plotly | Creates interactive charts. |
| Pytest | Checks that cleaning rules work as expected. |
| Python logging | Records progress and errors for troubleshooting. |

## Input data and cleaning rules

The input is `data/raw/nepalmart_sales.csv`. Keep all nine column headers when adding or replacing rows:

| Column | Meaning | Example |
| --- | --- | --- |
| `order_id` | Unique order identifier | `NM001` |
| `order_date` | Order date | `2026-01-03` |
| `customer_name` | Customer name; may be blank | `Aarav Shrestha` |
| `product_name` | Product sold | `Wireless Earbuds` |
| `category` | Product category | `Electronics` |
| `quantity` | Number of items | `2` |
| `unit_price` | Price per item in NPR | `3200` |
| `city` | Delivery city | `Kathmandu` |
| `payment_method` | Payment method | `eSewa` |

Use whole-number quantities, positive prices, and dates in `YYYY-MM-DD` format. Sample categories include Electronics, Fashion, Home & Kitchen, Beauty, Groceries, and Sports. Sample payment methods are Cash on Delivery, eSewa, Khalti, and Card.

The transform step copies the input and trims text. It keeps the first row for each order ID, then removes rows missing an order ID, date, product, quantity, unit price, or city. It converts dates and numbers, removes invalid dates and non-numeric or non-positive quantities and prices, rounds unit prices, and calculates `total_sales = quantity × unit_price` to two decimal places. It also adds a processing timestamp and saves the result to `data/processed/cleaned_sales.csv`.

Duplicate removal happens before validation: if the first occurrence of an ID is invalid, a later duplicate is still removed. The code converts positive numeric quantities to integers, so use whole numbers to avoid truncation. Customer name, category, and payment method may be blank; missing category or payment values do not appear in dashboard filters or grouped summaries.

## Add your own orders

1. Open `data/raw/nepalmart_sales.csv` in VS Code or a spreadsheet editor.
2. Add rows using the existing headers and a new, unique order ID for every order. Save as CSV.
3. Run `python main.py` from the project root and check the printed counts and `reports/sales_summary.txt`.
4. Clear the dashboard cache or restart the dashboard to see newly loaded records.

The database is append-only by order ID. Changing or deleting an already loaded CSV row does not update or delete the corresponding database row. Therefore, the current cleaned CSV and database report may differ after source changes. To rebuild the database for a learning exercise, first back up any data you want to keep, remove `database/nepalmart.db`, and rerun the pipeline. Removing the database permanently deletes its contents unless you saved a copy.

## Understand the generated files

- `data/processed/cleaned_sales.csv` contains the valid rows from the current input run.
- `database/nepalmart.db` contains the loaded `sales` table. Existing order IDs are ignored when the pipeline runs again.
- `reports/sales_summary.txt` summarizes all orders in the database: order count, revenue, average order value, units sold, top products, revenue by category, city and payment method, and latest stored processing timestamp.
- `logs/pipeline.log` contains timestamped progress and errors. Open it in VS Code when diagnosing a failed run.

Revenue is the sum of `total_sales`; average order value is revenue divided by the number of orders. The database and log are ignored by Git, so run the pipeline after cloning the project to generate them.

To inspect revenue by city using SQLite from the project terminal:

```powershell
python -c "import sqlite3; c = sqlite3.connect('database/nepalmart.db'); print(c.execute('SELECT city, ROUND(SUM(total_sales), 2) FROM sales GROUP BY city ORDER BY SUM(total_sales) DESC').fetchall()); c.close()"
```

## Explore the dashboard

Run the pipeline first, then start the dashboard with `streamlit run dashboard/app.py`. Open the local URL printed in the terminal if a browser does not open automatically. Select cities, categories, and payment methods in the sidebar. The KPIs, charts, and table reflect those selections; selecting no values leaves no matching rows.

The four KPIs show total revenue, orders, average order value, and units sold. The category and city charts compare revenue, the product chart shows the top five products, the payment chart shows revenue shares, and the monthly chart shows revenue over time. The table lets you inspect individual filtered orders.

The dashboard caches its database read. After running the pipeline while the dashboard is open, clear Streamlit's cache from its menu or stop and restart the dashboard to see new data. Press `Ctrl+C` in the terminal to stop it.

To add a real screenshot to this README, capture the running dashboard, save it as `docs/dashboard-screenshot.png`, and replace the screenshot placeholder with the Markdown image link.

## Tests and troubleshooting

Run `python -m pytest` from the project root. The tests cover duplicate IDs, invalid dates, missing required values, non-positive quantities and prices, and the sales calculation. Test CSVs are written to temporary directories.

| Problem | What to do |
| --- | --- |
| `No module named ...` | Activate `.venv` and run `python -m pip install -r requirements.txt`. Select the `.venv` interpreter in VS Code. |
| Raw file not found or missing columns | Check `data/raw/nepalmart_sales.csv` and its header names. |
| Dashboard has no data | Run `python main.py` successfully first and inspect `logs/pipeline.log` for errors. |
| Dashboard shows old data | Clear Streamlit's cache or restart the dashboard after running the pipeline. |
| Existing order edits are ignored | See **Add your own orders** for how database loading works. |
| `streamlit` is not recognized | Activate the environment or use `python -m streamlit run dashboard/app.py`. |

Activate the virtual environment again in each new terminal. When finished, run `deactivate`. Stop a running Streamlit server before using the same terminal for another command.

## Future improvements

- PostgreSQL as the production database
- REST API data source
- Apache Airflow scheduling
- Docker containerization
- Cloud deployment

## License

Released under the [MIT License](LICENSE).
