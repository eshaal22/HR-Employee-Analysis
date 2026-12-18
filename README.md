<div align="center">

# 💜 HR Employee Attrition Analysis

### Why do employees leave, and who is most at risk?

An end-to-end data analytics project, from raw CSV to an interactive Power BI dashboard.

<br>

![Python](https://img.shields.io/badge/Python-3.13-7C3AED?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-2.3-A78BFA?style=flat-square)
![SQL Server](https://img.shields.io/badge/SQL_Server-2022_Express-EC4899?style=flat-square)
![Power BI](https://img.shields.io/badge/Power_BI-Desktop-DB2777?style=flat-square)
![DAX](https://img.shields.io/badge/DAX-Measures-4C1D95?style=flat-square)

<br>

<table>
<tr>
<td>
This project analyzes the <b>IBM HR Employee Attrition</b> dataset (1,470 employees, 35 attributes) to find which groups of employees leave the company most often.
The same questions are answered three ways: <b>Python (Pandas)</b>, <b>SQL Server</b> and an interactive <b>Power BI dashboard</b>. All three give the same numbers.
</td>
</tr>
</table>

[Overview](#overview) •
[Key Metrics](#key-metrics) •
[Dashboard](#dashboard) •
[Insights](#insights) •
[Tech](#tech) •
[Structure](#structure) •
[Setup](#setup)

</div>

<br>

<a id="overview"></a>

## 🎯 Project Overview

### The business problem

Employee attrition is costly. Each departure means recruiting, onboarding and lost productivity. HR needs to know **where** attrition is happening and **which employees** are most likely to leave, so it can focus retention efforts.

### Objectives

| # | Objective |
|:-:|---|
| 1 | Measure the overall attrition rate |
| 2 | Compare attrition across departments, job roles, gender and age groups |
| 3 | Examine how job satisfaction, income and tenure relate to attrition |
| 4 | Reproduce the analysis in SQL to practise real database queries |
| 5 | Present the findings in an interactive, filterable Power BI dashboard |

### Project workflow

```mermaid
flowchart LR
    A[📄 CSV dataset<br/>1,470 × 35] --> B[🐍 Python EDA<br/>Pandas]
    A --> C[🗄️ SQL Server<br/>HR_Analysis DB]
    C --> D[🔎 SQL queries<br/>analysis.sql]
    A --> E[📊 Power BI<br/>DAX + visuals]
    B --> F[💡 Verified insights]
    D --> F
    E --> F

    classDef data fill:#EDE9FE,stroke:#7C3AED,color:#2E1065
    classDef tool fill:#F5F3FF,stroke:#A78BFA,color:#2E1065
    classDef out fill:#FCE7F3,stroke:#EC4899,color:#831843
    class A data
    class B,C,D,E tool
    class F out
```

**How the numbers were checked:** the Python, SQL Server and Power BI results were compared with each other. The SQL Server table was also checked cell by cell against the original CSV.

<br>

<a id="key-metrics"></a>

## 📌 Key Metrics

<div align="center">

<table>
<tr>
<td align="center" width="200"><br><h2>1,470</h2>👥 Total Employees<br><br></td>
<td align="center" width="200"><br><h2>237</h2>🚪 Employees Left<br><br></td>
<td align="center" width="200"><br><h2>1,233</h2>✅ Employees Stayed<br><br></td>
<td align="center" width="200"><br><h2>16.12%</h2>📉 Attrition Rate<br><br></td>
</tr>
</table>

</div>

<br>

<a id="dashboard"></a>

## 📊 Dashboard Preview

The Power BI report is a single page, built as a **Power BI Project (PBIP)**:

| Area | Contents |
|---|---|
| **Sidebar** | Title and 4 slicers: Department, Gender, Job Role, Education Level |
| **KPI row** | 4 cards: Total Employees, Employees Left, Employees Stayed, Attrition Rate |
| **Charts** | 7 visuals (see [Business Insights](#insights)) |
| **Theme** | Custom purple, lavender and pink theme (`hr_purple_theme.json`) |

> 🖼️ **Screenshot coming soon.** No dashboard image has been added to the repository yet.

<!--
  To add a screenshot later:
  1. Open PowerBI.pbip in Power BI Desktop and take a screenshot (or File → Export → Export to PDF).
  2. Save the image in this repository, for example in an "images" folder.
  3. Replace the note above with:  ![HR Attrition Dashboard](images/<your-file-name>.png)
-->

<br>

<a id="insights"></a>

## 💡 Business Insights

> ⚠️ These are **patterns in the data, not proven causes**. They show where attrition is concentrated, not why people left.

<details open>
<summary><b>🏢 Department-wise attrition</b></summary>
<br>

| Department | Employees | Left | Attrition Rate |
|---|--:|--:|--:|
| **Sales** | 446 | 92 | **20.63%** |
| Human Resources | 63 | 12 | 19.05% |
| Research & Development | 961 | 133 | 13.84% |

**Takeaway:** Sales has the highest attrition rate. R&D has the most leavers in total (133), but it's also the largest department, so its *rate* is the lowest. This is why the dashboard compares rates, not counts.
</details>

<details open>
<summary><b>⚧ Gender-wise attrition</b></summary>
<br>

| Gender | Employees | Left | Attrition Rate |
|---|--:|--:|--:|
| Male | 882 | 150 | 17.01% |
| Female | 588 | 87 | 14.80% |

**Takeaway:** the gap between genders is about 2 points, which is small compared with the other factors.
</details>

<details open>
<summary><b>🎂 Age group analysis</b></summary>
<br>

| Age Group | Employees | Left | Attrition Rate |
|---|--:|--:|--:|
| **18–25** | 123 | 44 | **35.77%** |
| 26–35 | 606 | 116 | 19.14% |
| 36–45 | 468 | 43 | 9.19% |
| 46–60 | 273 | 34 | 12.45% |

**Takeaway:** more than 1 in 3 employees aged 18–25 left, the highest rate of any age group.
</details>

<details open>
<summary><b>💼 Job role analysis</b></summary>
<br>

| Job Role | Employees | Left | Attrition Rate |
|---|--:|--:|--:|
| **Sales Representative** | 83 | 33 | **39.76%** |
| Laboratory Technician | 259 | 62 | 23.94% |
| Human Resources | 52 | 12 | 23.08% |
| Sales Executive | 326 | 57 | 17.48% |
| Research Scientist | 292 | 47 | 16.10% |
| Manufacturing Director | 145 | 10 | 6.90% |
| Healthcare Representative | 131 | 9 | 6.87% |
| Manager | 102 | 5 | 4.90% |
| Research Director | 80 | 2 | 2.50% |

**Takeaway:** about 40% of Sales Representatives left. Senior roles (Manager, Research Director) are under 5%.
</details>

<details open>
<summary><b>😊 Job satisfaction</b></summary>
<br>

| Job Satisfaction | Employees | Left | Attrition Rate |
|---|--:|--:|--:|
| 1 – Low | 289 | 66 | **22.84%** |
| 2 – Medium | 280 | 46 | 16.43% |
| 3 – High | 442 | 73 | 16.52% |
| 4 – Very High | 459 | 52 | 11.33% |

**Takeaway:** attrition among Low-satisfaction employees is about double that of Very High. Medium and High are almost identical.
</details>

<details open>
<summary><b>💰 Income comparison</b></summary>
<br>

| Status | Employees | Avg Monthly Income |
|---|--:|--:|
| Stayed | 1,233 | **6,832.74** |
| Left | 237 | **4,787.09** |

**Takeaway:** on average, employees who left earned about **2,046 less per month** than those who stayed. Both groups include low and high earners.
</details>

<details open>
<summary><b>⏳ Employee tenure (years at company)</b></summary>
<br>

| Years at Company | Employees | Left | Attrition Rate |
|---|--:|--:|--:|
| **0–2 years** | 342 | 102 | **29.82%** |
| 3–5 years | 434 | 60 | 13.82% |
| 6–10 years | 448 | 55 | 12.28% |
| 11+ years | 246 | 20 | 8.13% |

**Takeaway:** attrition is highest in an employee's first two years and falls as tenure grows.
</details>

<br>

<a id="tech"></a>

## 🛠️ Technical Implementation

<table>
<tr>
<td width="50%" valign="top">

### 🐍 Python analysis
`analysis.py` uses **Pandas** to:
- load the CSV and count employees
- calculate left, stayed and the overall attrition rate
- calculate attrition rate by department with `groupby()`
- compare average monthly income of leavers and stayers
- label job satisfaction scores and compare attrition rates

</td>
<td width="50%" valign="top">

### 🗄️ SQL Server queries
`analysis.sql` (T-SQL) uses `SELECT`, `COUNT`, `WHERE`, `GROUP BY`, `CASE`, `SUM`, `AVG`, `MIN` and `MAX`.
- **Rates** use `CASE` inside `SUM`
- `* 100.0` avoids integer division
- `CAST(... AS DECIMAL(5,2))` gives clean 2-decimal output
- `AVG(MonthlyIncome * 1.0)` avoids SQL Server's integer average

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📊 Power BI dashboard
- Saved as a **PBIP project** (text-based, so it works with Git)
- **Import** mode from the CSV
- 4 KPI cards, 7 charts, 4 slicers
- Bar, column, 100% stacked bar and line-and-column combo charts
- Custom theme: pink = left, lavender = stayed

</td>
<td width="50%" valign="top">

### 🧮 DAX measures
```DAX
Total Employees  = COUNTROWS(Employees)
Employees Left   = CALCULATE([Total Employees],
                   Employees[Attrition] = "Yes")
Employees Stayed = CALCULATE([Total Employees],
                   Employees[Attrition] = "No")
Attrition Rate   = DIVIDE([Employees Left],
                   [Total Employees], 0)
Avg Monthly Income = AVERAGE(Employees[MonthlyIncome])
```
Helper columns: `Attrition Status`, `Age Group`, `Tenure Group` (+ sort order), `Job Satisfaction Level`, `Education Level`.

</td>
</tr>
</table>

<br>

<a id="structure"></a>

## 🗂️ Project Architecture

```
HR_Employee_Analysis/
│
├── 📁 data/
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv   # Source dataset (1,470 rows × 35 columns)
│
├── 🐍 analysis.py                # Pandas exploratory data analysis
├── 🗄️ import_to_sqlserver.py     # Creates HR_Analysis DB + dbo.employees, loads the CSV
├── 🗄️ analysis.sql               # T-SQL analysis queries
├── 🗄️ run_sql.py                 # Runs analysis.sql against SQL Server (pyodbc)
│
├── 🪶 create_database.py         # Optional: builds the SQLite version (hr_analysis.db)
├── 🪶 hr_analysis.db             # Optional: SQLite database from the earlier SQL step
│
├── 📊 PowerBI.pbip               # ▶ Open this in Power BI Desktop
├── 📁 PowerBI.Report/            # Report pages, visuals, themes (PBIR format)
├── 📁 PowerBI.SemanticModel/     # Data model, DAX measures, columns (TMDL format)
│
├── 🎨 hr_purple_theme.json       # Source copy of the custom Power BI theme
├── 📘 powerbi_guide.md           # Dashboard build guide + DAX explanations
├── ⚙️ .vscode/tasks.json         # Ctrl+Shift+B → runs run_sql.py
├── .gitignore                    # Excludes Power BI local cache & settings
└── 📄 README.md
```

| File | Why it matters |
|---|---|
| `data/…Attrition.csv` | The single source of truth. Python, SQL Server and Power BI all read from it. |
| `PowerBI.pbip` | Entry point for the dashboard. It opens the report and its semantic model together. |
| `PowerBI.SemanticModel/definition/tables/Employees.tmdl` | Where every DAX measure and helper column is defined. |
| `import_to_sqlserver.py` | Rebuilds the SQL Server table from the CSV and checks the row and column counts. |
| `powerbi_guide.md` | Step-by-step explanation of every measure and chart. |

<br>

<a id="setup"></a>

## 🚀 Setup and Usage

### Requirements

| Tool | Used for |
|---|---|
| Windows + Python 3 | Python analysis and SQL scripts |
| `pandas`, `pyodbc` | Data handling and SQL Server connection |
| Microsoft SQL Server (Express is fine) + **ODBC Driver 18 for SQL Server** | SQL analysis |
| Power BI Desktop | Opening the dashboard |

```powershell
py -m pip install pandas pyodbc
```

### 1️⃣ Run the Python analysis

```powershell
py analysis.py
```

Prints total employees, left and stayed counts, the attrition rate, department attrition, average income and job satisfaction results.

### 2️⃣ Set up SQL Server and run the queries

The scripts connect to `localhost\SQLEXPRESS` using **Windows Authentication**. If your instance has a different name, change `SERVER` in `import_to_sqlserver.py` and `run_sql.py`.

```powershell
py import_to_sqlserver.py
```

This creates the `HR_Analysis` database and `dbo.employees` table (1,470 rows, 35 columns). It's safe to run again: the table is rebuilt from the CSV.

```powershell
py run_sql.py
```

This runs every query in `analysis.sql` and prints the results. In VS Code you can press **Ctrl+Shift+B** instead.

You can also run `analysis.sql` directly in **VS Code (mssql extension)** or **SSMS**. Connect to `localhost\SQLEXPRESS` with Windows Authentication and turn on *Trust server certificate*. The file starts with `USE HR_Analysis;`.

### 3️⃣ Open the Power BI dashboard

1. Open **`PowerBI.pbip`** in Power BI Desktop.
2. Click **Home → Refresh** to load the data.
3. Use the sidebar slicers to filter the whole page.

> 📍 The data model reads the CSV from `D:\HR_Employee_Analysis\data\`. If you clone the project to a different folder, update the path in **Transform data → Data source settings → Change Source**.

<br>

<a id="limitations"></a>

## 🔭 Limitations and Future Improvements

<table>
<tr>
<th width="50%">⚠️ Limitations</th>
<th width="50%">🚀 Future improvements</th>
</tr>
<tr>
<td valign="top">

- The data is a **single snapshot**, so trends over time can't be analysed
- Results show **associations, not causes**
- The Power BI model uses an **absolute CSV path**
- Power BI reads the **CSV**, not the SQL Server database
- The setup is **Windows-only** (SQL Server Express, Power BI Desktop)

</td>
<td valign="top">

- Connect Power BI directly to the `HR_Analysis` SQL Server database
- Add analysis of columns not yet covered, such as `OverTime`, `BusinessTravel` and `MaritalStatus`
- Add a second report page for drill-down by job role
- Build a model that predicts which employees are likely to leave
- Add a dashboard screenshot to this README

</td>
</tr>
</table>

<br>

<a id="author"></a>

## 👤 Author

<div align="center">

<table>
<tr>
<td align="center" width="420">
<br>
<b>[Your Name]</b><br>
<sub>Aspiring Data Analyst · Python · SQL · Power BI</sub>
<br><br>

🔗 GitHub: <i>[https://github.com/eshaal22/eshaal22]</i><br>
🔗 LinkedIn: <i>[linkedin.com/in/eshaal-atif-48a9b12b6/]</i>

<br>
</td>
</tr>
</table>

<sub>Dataset: IBM HR Employee Attrition (<code>WA_Fn-UseC_-HR-Employee-Attrition.csv</code>)</sub>

<br>

⭐ *If you found this project useful, consider giving it a star.*

</div>
