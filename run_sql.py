# ============================================================
# HR Employee Attrition - Step 4b: Run analysis.sql on SQL Server
# ============================================================
# This script uses pyodbc to:
#   1. Connect to Microsoft SQL Server (localhost\SQLEXPRESS)
#      with your Windows login, using the HR_Analysis database.
#   2. Read analysis.sql and split it into single queries.
#   3. Run each query and print its result as a table.
#
# Run it with:
#     py run_sql.py                  -> runs analysis.sql
#     py run_sql.py my_queries.sql   -> runs any other .sql file
# ============================================================

import sys
from pathlib import Path

import pandas as pd
import pyodbc

# ------------------------------------------------------------
# Connection settings (same as import_to_sqlserver.py)
# ------------------------------------------------------------
SERVER = r"localhost\SQLEXPRESS"
DATABASE = "HR_Analysis"
DRIVER = "ODBC Driver 18 for SQL Server"

CONNECTION_STRING = (
    f"DRIVER={{{DRIVER}}};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    "Trusted_Connection=yes;"       # log in with your Windows account
    "TrustServerCertificate=yes;"   # accept the local server's certificate
)

PROJECT_DIR = Path(__file__).parent

# Use the file named on the command line, or analysis.sql by default.
SQL_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT_DIR / "analysis.sql"

# ------------------------------------------------------------
# Connect
# ------------------------------------------------------------
try:
    conn = pyodbc.connect(CONNECTION_STRING, timeout=10)
except pyodbc.Error as error:
    raise SystemExit(
        f"Could not connect to {SERVER} / {DATABASE}.\n"
        "Check that the 'SQL Server (SQLEXPRESS)' service is running and that\n"
        "you ran 'py import_to_sqlserver.py' first.\n\n"
        f"Details: {error}"
    )

cursor = conn.cursor()
sql_text = SQL_FILE.read_text(encoding="utf-8")
print(f"Connected to {SERVER}, database {DATABASE}")
print(f"Running: {SQL_FILE.name}")

# ------------------------------------------------------------
# Run each query
# ------------------------------------------------------------
# Every query ends with a semicolon, so split the file on ";".
for chunk in sql_text.split(";"):
    lines = chunk.strip().splitlines()

    # The title is the comment line that starts with "-- Query".
    title_lines = [line for line in lines if line.startswith("-- Query")]

    # Lines that are not comments are the actual SQL.
    sql_lines = [line for line in lines if not line.strip().startswith("--")]
    query = "\n".join(sql_lines).strip()

    if not query:
        continue  # this chunk was only comments

    try:
        cursor.execute(query)
    except pyodbc.Error as error:
        # Show the error, then carry on with the next query.
        print("\n" + "=" * 60)
        print("ERROR in query:")
        print(query)
        print(f"-> {error}")
        continue

    # Statements like "USE HR_Analysis" return no table, so skip printing.
    if cursor.description is None:
        continue

    title = title_lines[0].replace("-- ", "", 1) if title_lines else "Query"
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    # cursor.description holds the column names.
    # fetchall() returns all result rows. A DataFrame prints them as a neat table.
    column_names = [col[0] for col in cursor.description]
    rows = [tuple(row) for row in cursor.fetchall()]
    result = pd.DataFrame.from_records(rows, columns=column_names)
    print(result.to_string(index=False))

conn.close()
