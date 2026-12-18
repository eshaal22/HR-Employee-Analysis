# ============================================================
# HR Employee Attrition - Import the CSV into Microsoft SQL Server
# ============================================================
# This script:
#   1. Connects to SQL Server (localhost\SQLEXPRESS, Windows login).
#   2. Creates the database HR_Analysis (only if it doesn't exist yet).
#   3. Creates the table "employees" with all 35 columns.
#   4. Copies all 1,470 rows from the CSV into the table.
#   5. Checks the row count.
#
# Run it with:
#     py import_to_sqlserver.py
#
# Running it again is safe: the employees table is rebuilt from the CSV.
# Your SQLite database (hr_analysis.db) is not used or changed.
# ============================================================

from pathlib import Path

import pandas as pd
import pyodbc

# ------------------------------------------------------------
# Connection settings
# ------------------------------------------------------------
# SERVER            : your SQL Server instance (computer name \ instance name).
#                     "localhost" means "this computer".
# Trusted_Connection: log in with your Windows account (no password needed).
# TrustServerCertificate: a local Express server uses a self-signed
#                     security certificate, and this tells the driver to accept it.
SERVER = r"localhost\SQLEXPRESS"
DATABASE = "HR_Analysis"
DRIVER = "ODBC Driver 18 for SQL Server"


def connection_string(database):
    return (
        f"DRIVER={{{DRIVER}}};"
        f"SERVER={SERVER};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )


CSV_FILE = Path(__file__).parent / "data" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

# ------------------------------------------------------------
# 1. Read the CSV
# ------------------------------------------------------------
df = pd.read_csv(CSV_FILE)
print(f"CSV loaded: {len(df)} rows, {len(df.columns)} columns")

# ------------------------------------------------------------
# 2. Create the database (if it doesn't exist)
# ------------------------------------------------------------
# We connect to the built-in "master" database first, because
# HR_Analysis doesn't exist yet.
# autocommit=True is required: SQL Server doesn't allow CREATE DATABASE
# inside a transaction.
with pyodbc.connect(connection_string("master"), autocommit=True) as conn:
    conn.execute(f"IF DB_ID('{DATABASE}') IS NULL CREATE DATABASE {DATABASE}")
print(f"Database ready: {DATABASE}")

# ------------------------------------------------------------
# 3. Create the employees table
# ------------------------------------------------------------
# Each column gets a SQL Server data type:
#   INT          -> whole numbers (Age, MonthlyIncome, ...)
#   VARCHAR(n)   -> text, up to n characters (Department, JobRole, ...)
#   PRIMARY KEY  -> EmployeeNumber is unique, so it identifies each row.
#
# "DROP TABLE IF EXISTS" removes an old copy first, so the import
# always starts from a clean, empty table.
CREATE_TABLE_SQL = """
DROP TABLE IF EXISTS dbo.employees;

CREATE TABLE dbo.employees (
    Age                      INT          NOT NULL,
    Attrition                VARCHAR(3)   NOT NULL,
    BusinessTravel           VARCHAR(20)  NOT NULL,
    DailyRate                INT          NOT NULL,
    Department               VARCHAR(30)  NOT NULL,
    DistanceFromHome         INT          NOT NULL,
    Education                INT          NOT NULL,
    EducationField           VARCHAR(30)  NOT NULL,
    EmployeeCount            INT          NOT NULL,
    EmployeeNumber           INT          NOT NULL PRIMARY KEY,
    EnvironmentSatisfaction  INT          NOT NULL,
    Gender                   VARCHAR(10)  NOT NULL,
    HourlyRate               INT          NOT NULL,
    JobInvolvement           INT          NOT NULL,
    JobLevel                 INT          NOT NULL,
    JobRole                  VARCHAR(30)  NOT NULL,
    JobSatisfaction          INT          NOT NULL,
    MaritalStatus            VARCHAR(10)  NOT NULL,
    MonthlyIncome            INT          NOT NULL,
    MonthlyRate              INT          NOT NULL,
    NumCompaniesWorked       INT          NOT NULL,
    Over18                   VARCHAR(1)   NOT NULL,
    OverTime                 VARCHAR(3)   NOT NULL,
    PercentSalaryHike        INT          NOT NULL,
    PerformanceRating        INT          NOT NULL,
    RelationshipSatisfaction INT          NOT NULL,
    StandardHours            INT          NOT NULL,
    StockOptionLevel         INT          NOT NULL,
    TotalWorkingYears        INT          NOT NULL,
    TrainingTimesLastYear    INT          NOT NULL,
    WorkLifeBalance          INT          NOT NULL,
    YearsAtCompany           INT          NOT NULL,
    YearsInCurrentRole       INT          NOT NULL,
    YearsSinceLastPromotion  INT          NOT NULL,
    YearsWithCurrManager     INT          NOT NULL
);
"""

with pyodbc.connect(connection_string(DATABASE)) as conn:
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE_SQL)

    # --------------------------------------------------------
    # 4. Insert all rows
    # --------------------------------------------------------
    # Build "INSERT INTO employees (col1, col2, ...) VALUES (?, ?, ...)".
    # Each "?" is a placeholder that pyodbc fills with a value from the CSV.
    columns = ", ".join(df.columns)
    placeholders = ", ".join("?" for _ in df.columns)
    insert_sql = f"INSERT INTO dbo.employees ({columns}) VALUES ({placeholders})"

    # Convert the DataFrame to a list of plain Python rows.
    # .tolist() turns NumPy numbers into normal Python ints, which pyodbc needs.
    rows = df.astype(object).values.tolist()

    # fast_executemany sends all rows in large batches (much faster).
    cursor.fast_executemany = True
    cursor.executemany(insert_sql, rows)

    # Save the changes. Without commit(), the inserted rows are thrown away.
    conn.commit()

    # --------------------------------------------------------
    # 5. Check the result
    # --------------------------------------------------------
    row_count = cursor.execute("SELECT COUNT(*) FROM dbo.employees").fetchone()[0]
    col_count = cursor.execute(
        "SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME = 'employees'"
    ).fetchone()[0]

print(f"Table created : dbo.employees")
print(f"Rows imported : {row_count}")
print(f"Columns       : {col_count}")

if row_count != len(df) or col_count != len(df.columns):
    raise SystemExit("WARNING: row or column count does not match the CSV!")
print("Import successful: the table matches the CSV.")
