# Pandas + SQLite ETL Pipeline

An automated Extract, Transform, Load (ETL) pipeline built in Python that processes messy sales data, cleans it, and loads it into a relational database for reporting.

## 🚀 Architecture (The ETL Flow)
1. **Extract:** Ingests raw, messy sales data from a CSV file.
2. **Transform:** Uses **Pandas** to convert string quantities to numeric values (handling errors), drop rows with missing data, and calculate total revenue per row.
3. **Load:** Uses Pandas `.to_sql()` to push the clean DataFrame directly into an **SQLite** database.
4. **Report:** Uses pure SQL (`GROUP BY`, `SUM`, `ORDER BY`) to query the database and generate a final revenue report.

## 🛠️ Skills Demonstrated
- **Data Cleaning:** `pd.to_numeric()`, `.dropna()`, vectorized column math.
- **Database Integration:** `sqlite3`, `pandas.DataFrame.to_sql()`, database lifecycle management.
- **SQL Aggregation:** Writing relational queries to generate business reports.
- **Separation of Concerns:** Using Pandas for transformation and SQL for aggregation.

## 📦 How to Run Locally
1. Install dependencies:
   ```bash
   python -m pip install pandas
2. Run the pipeline:
    python etl_pipeline.py
