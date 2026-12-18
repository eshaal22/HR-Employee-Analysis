-- ============================================================
-- HR Employee Attrition - Step 4: SQL Analysis (Microsoft SQL Server)
-- ============================================================
-- Server   : localhost\SQLEXPRESS   (Windows Authentication)
-- Database : HR_Analysis
-- Table    : dbo.employees  (1 row = 1 employee, 1,470 rows)
--
-- Important column:
--   Attrition = 'Yes' -> the employee LEFT the company
--   Attrition = 'No'  -> the employee STAYED
--
-- How to run this file:
--   Option 1 (Python):  py run_sql.py
--   Option 2 (VS Code / SSMS): connect to localhost\SQLEXPRESS,
--            open this file and execute it.
--
-- Note: every query ends with a semicolon. Avoid semicolons inside
-- comments, because run_sql.py splits the file on them.
-- ============================================================


-- Switch to the HR_Analysis database, so "employees" can be found.
-- (Without this, VS Code / SSMS may run the queries in "master",
-- which gives the error: Invalid object name 'employees'.)
USE HR_Analysis;


-- ------------------------------------------------------------
-- Query 1: Total employee count
-- ------------------------------------------------------------
-- COUNT(*) counts every row in the table.
-- Each row is one employee, so this gives the total number of employees.
-- "AS total_employees" gives the result column a readable name.
SELECT
    COUNT(*) AS total_employees
FROM dbo.employees;


-- ------------------------------------------------------------
-- Query 2a: Employees who left and stayed (using GROUP BY)
-- ------------------------------------------------------------
-- GROUP BY Attrition puts rows into two groups: 'No' and 'Yes'.
-- COUNT(*) then counts the rows inside each group.
SELECT
    Attrition,
    COUNT(*) AS employee_count
FROM dbo.employees
GROUP BY Attrition;


-- ------------------------------------------------------------
-- Query 2b: Only the employees who left (using WHERE)
-- ------------------------------------------------------------
-- WHERE filters rows BEFORE counting.
-- Only rows with Attrition = 'Yes' are kept, then counted.
SELECT
    COUNT(*) AS employees_left
FROM dbo.employees
WHERE Attrition = 'Yes';


-- ------------------------------------------------------------
-- Query 3: Overall attrition percentage
-- ------------------------------------------------------------
-- CASE works like an IF statement:
--   if Attrition is 'Yes' give 1, otherwise give 0.
-- SUM() adds up those 1s, which gives the number of employees who left.
--
-- Why 100.0 and not 100?
--   In SQL Server (like SQLite), whole number / whole number drops the
--   decimals (237 / 1470 = 0). Using 100.0 forces a decimal result.
--
-- Why CAST(... AS DECIMAL(5,2))?
--   In SQL Server, ROUND() keeps extra zeros (16.120000).
--   CAST to DECIMAL(5,2) shows exactly 2 decimals (16.12).
--   DECIMAL(5,2) = up to 5 digits in total, 2 of them after the point.
SELECT
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    CAST(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*)
        AS DECIMAL(5, 2)
    ) AS attrition_rate_pct
FROM dbo.employees;


-- ------------------------------------------------------------
-- Query 4: Department-wise attrition
-- ------------------------------------------------------------
-- Same CASE trick as Query 3, but now GROUP BY Department
-- does the calculation separately for each department.
-- ORDER BY ... DESC shows the highest attrition rate first.
SELECT
    Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    CAST(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*)
        AS DECIMAL(5, 2)
    ) AS attrition_rate_pct
FROM dbo.employees
GROUP BY Department
ORDER BY attrition_rate_pct DESC;


-- ------------------------------------------------------------
-- Query 5: Average monthly income by attrition status
-- ------------------------------------------------------------
-- AVG() calculates the average of a column.
-- MIN() and MAX() show the lowest and highest salary in each group.
-- GROUP BY Attrition compares employees who left vs stayed.
--
-- SQL Server trap: MonthlyIncome is an INT column, and AVG() of an INT
-- column returns an INT (6832 instead of 6832.74).
-- Multiplying by 1.0 first turns the values into decimals.
SELECT
    Attrition,
    COUNT(*) AS employee_count,
    CAST(AVG(MonthlyIncome * 1.0) AS DECIMAL(10, 2)) AS avg_monthly_income,
    MIN(MonthlyIncome) AS min_monthly_income,
    MAX(MonthlyIncome) AS max_monthly_income
FROM dbo.employees
GROUP BY Attrition;


-- ------------------------------------------------------------
-- Query 6: Job satisfaction versus attrition
-- ------------------------------------------------------------
-- JobSatisfaction is stored as 1, 2, 3, 4.
-- The first CASE turns each number into a readable label.
-- The second CASE (inside SUM) counts the employees who left, as before.
-- ORDER BY JobSatisfaction keeps the order Low -> Very High.
SELECT
    JobSatisfaction,
    CASE
        WHEN JobSatisfaction = 1 THEN 'Low'
        WHEN JobSatisfaction = 2 THEN 'Medium'
        WHEN JobSatisfaction = 3 THEN 'High'
        WHEN JobSatisfaction = 4 THEN 'Very High'
    END AS satisfaction_level,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    CAST(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*)
        AS DECIMAL(5, 2)
    ) AS attrition_rate_pct
FROM dbo.employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;
