# ============================================================
# HR Employee Attrition - Step 4a: Create the SQLite database
# ============================================================
# This script:
#   1. Reads the HR CSV file with Pandas.
#   2. Creates a SQLite database file named hr_analysis.db.
#   3. Copies the CSV data into a table named "employees".
#
# Run it once (or again any time you want to rebuild the database):
#     py create_database.py
# ============================================================

import sqlite3
from pathlib import Path

import pandas as pd

# Paths are built relative to this script's folder.
PROJECT_DIR = Path(__file__).parent
CSV_FILE = PROJECT_DIR / "data" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
DB_FILE = PROJECT_DIR / "hr_analysis.db"

# 1. Read the CSV into a DataFrame.
df = pd.read_csv(CSV_FILE)

# 2. Connect to the database. If the file doesn't exist, SQLite creates it.
conn = sqlite3.connect(DB_FILE)

# 3. Write the DataFrame into a table called "employees".
#    if_exists="replace" -> if the table already exists, rebuild it from scratch.
#    index=False         -> don't add Pandas' row numbers as an extra column.
df.to_sql("employees", conn, if_exists="replace", index=False)

# 4. Quick check: count the rows that are now in the table.
row_count = conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0]

conn.close()

print(f"Database created : {DB_FILE.name}")
print(f"Table            : employees")
print(f"Rows imported    : {row_count}")
print(f"Columns imported : {len(df.columns)}")
