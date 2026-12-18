# ============================================================
# HR Employee Attrition - Step 3: Exploratory Data Analysis (EDA)
# ============================================================
# This script answers basic questions about employee attrition
# (attrition = employees leaving the company).
# No charts yet - only calculations printed to the screen.
# ============================================================

from pathlib import Path

import pandas as pd


# ------------------------------------------------------------
# 1. Load the dataset
# ------------------------------------------------------------
# Build the path to the CSV file relative to this script, so the
# script works no matter which folder you run it from.
DATA_FILE = Path(__file__).parent / "data" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

# read_csv() reads the file into a DataFrame (a table with rows and columns).
df = pd.read_csv(DATA_FILE)

print("=" * 55)
print("HR EMPLOYEE ATTRITION - EXPLORATORY DATA ANALYSIS")
print("=" * 55)
print(f"Dataset loaded: {df.shape[0]} rows and {df.shape[1]} columns")


# ------------------------------------------------------------
# 2. Total employees
# ------------------------------------------------------------
# Each row is one employee, so the number of rows = number of employees.
total_employees = len(df)

print("\n--- 1. Total Employees ---")
print(f"Total employees: {total_employees}")


# ------------------------------------------------------------
# 3. Employees who left and stayed
# ------------------------------------------------------------
# value_counts() counts how many times each value appears in a column.
# The Attrition column has only two values: "Yes" (left) and "No" (stayed).
attrition_counts = df["Attrition"].value_counts()

left_count = attrition_counts["Yes"]
stayed_count = attrition_counts["No"]

print("\n--- 2. Employees Who Left vs Stayed ---")
print(f"Employees who left   : {left_count}")
print(f"Employees who stayed : {stayed_count}")


# ------------------------------------------------------------
# 4. Overall attrition percentage
# ------------------------------------------------------------
# Attrition % = (employees who left / total employees) * 100
attrition_rate = left_count / total_employees * 100

print("\n--- 3. Overall Attrition Rate ---")
print(f"Attrition rate: {attrition_rate:.2f}%")
print(f"(About {round(attrition_rate)} out of every 100 employees left.)")


# ------------------------------------------------------------
# 5. Department-wise attrition
# ------------------------------------------------------------
# Raw counts can be misleading: a big department will naturally have
# more leavers. So we calculate the attrition RATE for each department.

# groupby("Department") splits the table into one group per department.
# For each group we count:
#   - total employees   -> size()
#   - employees who left -> how many rows have Attrition == "Yes"
dept_total = df.groupby("Department").size()
dept_left = df[df["Attrition"] == "Yes"].groupby("Department").size()

# Put both results side by side in a new table.
dept_summary = pd.DataFrame({
    "Total Employees": dept_total,
    "Left": dept_left,
})

# Attrition rate per department, rounded to 2 decimals.
dept_summary["Attrition Rate (%)"] = (
    dept_summary["Left"] / dept_summary["Total Employees"] * 100
).round(2)

# Sort so the department with the highest rate is at the top.
dept_summary = dept_summary.sort_values("Attrition Rate (%)", ascending=False)

print("\n--- 4. Department-wise Attrition ---")
print(dept_summary.to_string())


# ------------------------------------------------------------
# 6. Average monthly income
# ------------------------------------------------------------
# mean() calculates the average of a numeric column.
avg_income = df["MonthlyIncome"].mean()

print("\n--- 5. Average Monthly Income ---")
print(f"Average monthly income (all employees): {avg_income:,.2f}")

# Extra insight: compare average income of leavers vs stayers.
# groupby("Attrition") makes two groups (No / Yes), then mean() averages each.
income_by_attrition = df.groupby("Attrition")["MonthlyIncome"].mean().round(2)

print(f"Average income - stayed (No): {income_by_attrition['No']:,.2f}")
print(f"Average income - left (Yes) : {income_by_attrition['Yes']:,.2f}")


# ------------------------------------------------------------
# 7. Job satisfaction vs attrition
# ------------------------------------------------------------
# JobSatisfaction is stored as numbers 1-4, but each number is a label.
# map() replaces each number with readable text.
satisfaction_labels = {1: "1 - Low", 2: "2 - Medium", 3: "3 - High", 4: "4 - Very High"}
df["JobSatisfactionLabel"] = df["JobSatisfaction"].map(satisfaction_labels)

# Same method as departments: total per level, leavers per level, then the rate.
sat_total = df.groupby("JobSatisfactionLabel").size()
sat_left = df[df["Attrition"] == "Yes"].groupby("JobSatisfactionLabel").size()

sat_summary = pd.DataFrame({
    "Total Employees": sat_total,
    "Left": sat_left,
})
sat_summary["Attrition Rate (%)"] = (
    sat_summary["Left"] / sat_summary["Total Employees"] * 100
).round(2)

# Keep the natural order Low -> Very High (sort_index sorts by the labels,
# which start with 1, 2, 3, 4).
sat_summary = sat_summary.sort_index()
sat_summary.index.name = "Job Satisfaction"

print("\n--- 6. Job Satisfaction vs Attrition ---")
print(sat_summary.to_string())


# ------------------------------------------------------------
# Quick summary
# ------------------------------------------------------------
top_dept = dept_summary.index[0]
top_dept_rate = dept_summary["Attrition Rate (%)"].iloc[0]
low_sat_rate = sat_summary.loc["1 - Low", "Attrition Rate (%)"]
high_sat_rate = sat_summary.loc["4 - Very High", "Attrition Rate (%)"]

print("\n" + "=" * 55)
print("KEY TAKEAWAYS")
print("=" * 55)
print(f"- {attrition_rate:.1f}% of employees left the company.")
print(f"- {top_dept} has the highest attrition rate ({top_dept_rate}%).")
print(f"- Leavers earned {income_by_attrition['No'] - income_by_attrition['Yes']:,.0f} "
      f"less per month on average than stayers.")
print(f"- Low job satisfaction: {low_sat_rate}% left, "
      f"vs {high_sat_rate}% with very high satisfaction.")
