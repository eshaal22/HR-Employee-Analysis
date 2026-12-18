# HR Attrition Dashboard: Power BI Build Guide

**Tool:** Microsoft Power BI Desktop (installed, version 2.155)
**Data source:** Microsoft SQL Server, `localhost\SQLEXPRESS` → database `HR_Analysis` → table `dbo.employees`
**Backup source:** `data\WA_Fn-UseC_-HR-Employee-Attrition.csv`
**Theme file:** `hr_purple_theme.json` (in this project folder)

---

## 1. Data source status (checked)

| Check | Result |
|---|---|
| SQL Server service (`SQLEXPRESS`) | ✅ Running |
| Database `HR_Analysis` | ✅ Exists |
| Table `dbo.employees` | ✅ 1,470 rows, 35 columns |
| Data matches the original CSV | ✅ Every value identical (compared cell by cell) |

The SQL Server migration is complete, so connect Power BI to SQL Server. Use the CSV only as a backup.

---

## 2. Connect Power BI to SQL Server

1. **Home** → **Get data** → **SQL Server**.
2. Fill in:
   - **Server:** `localhost\SQLEXPRESS`
   - **Database:** `HR_Analysis`
   - **Data Connectivity mode:** **Import**
3. Click **OK**. For credentials, choose **Windows** → **Use my current credentials** → **Connect**.
4. **If you see an encryption or certificate error:** the local server uses a self-signed certificate. When Power BI offers to connect without encryption, click **OK**. That's safe here because the data never leaves your computer.
5. In the **Navigator** window, tick **dbo.employees**, then click **Transform Data**.

> 🎤 **Interview line:** "I used **Import** mode. It copies the data into Power BI, which makes visuals fast. **DirectQuery** sends a query to the database on every click. It's useful for huge or real-time data, but slower, and this dataset is small and static."

**CSV backup option:** use **Get data → Text/CSV** and pick the CSV file. If the first column appears as `ï»¿Age`, set **File Origin** to **UTF-8**. All the other steps are the same.

---

## 3. Prepare the data in Power Query

1. Right-click the query on the left → **Rename** → `Employees`.
2. Hold **Ctrl**, select `EmployeeCount`, `Over18` and `StandardHours`, then right-click → **Remove Columns**. These three have the same value in every row, so they add nothing. They stay in SQL Server; this only hides them in Power BI.
3. Click **Close & Apply**.

---

## 4. Calculated columns (helper columns)

Go to **Table view** → select `Employees` → **Table tools** → **New column**, and paste each formula.

```DAX
Attrition Status = IF(Employees[Attrition] = "Yes", "Left", "Stayed")
```
Turns "Yes"/"No" into labels a manager understands.

```DAX
Age Group =
SWITCH(
    TRUE(),
    Employees[Age] <= 25, "18-25",
    Employees[Age] <= 35, "26-35",
    Employees[Age] <= 45, "36-45",
    "46-60"
)
```
`SWITCH(TRUE(), ...)` checks the conditions in order and uses the first one that's true, like a chain of IF statements. The ages in the data run from 18 to 60.

```DAX
Tenure Group =
SWITCH(
    TRUE(),
    Employees[YearsAtCompany] <= 2, "0-2 Years",
    Employees[YearsAtCompany] <= 5, "3-5 Years",
    Employees[YearsAtCompany] <= 10, "6-10 Years",
    "11+ Years"
)
```

```DAX
Tenure Group Order =
SWITCH(
    TRUE(),
    Employees[YearsAtCompany] <= 2, 1,
    Employees[YearsAtCompany] <= 5, 2,
    Employees[YearsAtCompany] <= 10, 3,
    4
)
```
Text sorts alphabetically, so "11+ Years" would appear before "3-5 Years". To fix this, select the **Tenure Group** column → **Column tools** → **Sort by column** → **Tenure Group Order**.

```DAX
Job Satisfaction Level =
SWITCH(
    Employees[JobSatisfaction],
    1, "1 - Low",
    2, "2 - Medium",
    3, "3 - High",
    4, "4 - Very High"
)
```

```DAX
Education Level =
SWITCH(
    Employees[Education],
    1, "1 - Below College",
    2, "2 - College",
    3, "3 - Bachelor",
    4, "4 - Master",
    5, "5 - Doctor"
)
```
The number at the start of each label keeps them in the right order automatically.

---

## 5. DAX measures

Go to **Home** → **New measure**.

```DAX
Total Employees = COUNTROWS(Employees)
```
Counts the rows in the table. One row = one employee.

```DAX
Employees Left = CALCULATE([Total Employees], Employees[Attrition] = "Yes")
```
`CALCULATE` means "compute this, but with an extra filter". Here it counts employees, keeping only those who left.

```DAX
Employees Stayed = CALCULATE([Total Employees], Employees[Attrition] = "No")
```

```DAX
Attrition Rate = DIVIDE([Employees Left], [Total Employees], 0)
```
Leavers ÷ total. `DIVIDE` is safer than `/`: if a slicer leaves no employees, it returns 0 instead of an error.

```DAX
Avg Monthly Income = AVERAGE(Employees[MonthlyIncome])
```

**Formatting:**
- **Attrition Rate** → **Measure tools** → **Percentage**, **2 decimals**.
- **Avg Monthly Income** → **Whole number** with the thousands separator turned on.

> 🎤 **Interview line:** "A **calculated column** is worked out once for every row, like an age-group label. A **measure** is worked out on the fly for whatever is filtered. When someone clicks 'Sales' in a slicer, Attrition Rate recalculates for Sales only. That's why I built every KPI as a measure."

---

## 6. KPI cards

Use **Insert → Card** for each one.

| Card | Measure | Expected value (no filters) |
|---|---|---|
| Total Employees | `Total Employees` | **1,470** |
| Employees Who Left | `Employees Left` | **237** |
| Employees Who Stayed | `Employees Stayed` | **1,233** |
| Overall Attrition Rate | `Attrition Rate` | **16.12%** |

---

## 7. The 7 visualizations

The expected values were calculated from the SQL Server table. The headline numbers match the Python results in `analysis.py`.

For every chart: drag `Employees Left` and `Total Employees` into **Tooltips**, so hovering shows the real counts behind each percentage.

### 7.1 Attrition by Department: clustered bar chart
- **Y-axis:** `Department` · **X-axis:** `Attrition Rate` · Sort: highest first

| Department | Total | Left | Rate |
|---|---|---|---|
| Sales | 446 | 92 | **20.63%** |
| Human Resources | 63 | 12 | 19.05% |
| Research & Development | 961 | 133 | 13.84% |

🎤 "I show the **rate**, not the count. R&D has the most leavers (133), but it's also the biggest department, so its rate is actually the lowest. Sales has the highest rate."

### 7.2 Attrition by Gender: 100% stacked bar chart
- **Y-axis:** `Gender` · **X-axis:** `Total Employees` · **Legend:** `Attrition Status`

| Gender | Total | Left | Rate |
|---|---|---|---|
| Male | 882 | 150 | **17.01%** |
| Female | 588 | 87 | 14.80% |

🎤 "Each bar adds up to 100%, so the pink part is the share who left. Men's rate is about 2 points higher. That's a small gap compared with the other factors."

### 7.3 Attrition by Age Group: line and clustered column chart
- **X-axis:** `Age Group` · **Column y-axis:** `Total Employees` · **Line y-axis:** `Attrition Rate`

| Age group | Total | Left | Rate |
|---|---|---|---|
| 18-25 | 123 | 44 | **35.77%** |
| 26-35 | 606 | 116 | 19.14% |
| 36-45 | 468 | 43 | 9.19% |
| 46-60 | 273 | 34 | 12.45% |

🎤 "The columns show how many people are in each age group, and the line shows the attrition rate. The 18–25 group is small, but more than 1 in 3 of them left, the highest of any age group."

### 7.4 Attrition by Job Role: clustered bar chart (sorted highest first)
- **Y-axis:** `JobRole` · **X-axis:** `Attrition Rate`

| Job role | Total | Left | Rate |
|---|---|---|---|
| Sales Representative | 83 | 33 | **39.76%** |
| Laboratory Technician | 259 | 62 | 23.94% |
| Human Resources | 52 | 12 | 23.08% |
| Sales Executive | 326 | 57 | 17.48% |
| Research Scientist | 292 | 47 | 16.10% |
| Manufacturing Director | 145 | 10 | 6.90% |
| Healthcare Representative | 131 | 9 | 6.87% |
| Manager | 102 | 5 | 4.90% |
| Research Director | 80 | 2 | 2.50% |

🎤 "Sales Representatives have the highest rate, about 40%. Senior roles like Manager and Research Director are under 5%."

### 7.5 Attrition by Job Satisfaction: clustered column chart
- **X-axis:** `Job Satisfaction Level` · **Y-axis:** `Attrition Rate`

| Satisfaction | Total | Left | Rate |
|---|---|---|---|
| 1 - Low | 289 | 66 | **22.84%** |
| 2 - Medium | 280 | 46 | 16.43% |
| 3 - High | 442 | 73 | 16.52% |
| 4 - Very High | 459 | 52 | 11.33% |

🎤 "Low satisfaction has about double the attrition of Very High. Medium and High are almost the same, so the real difference is at the two ends of the scale."

### 7.6 Average Monthly Income, Stayed vs. Left: clustered column chart
- **X-axis:** `Attrition Status` · **Y-axis:** `Avg Monthly Income` · Data labels on

| Status | Avg monthly income |
|---|---|
| Stayed | **6,833** (6,832.74) |
| Left | **4,787** (4,787.09) |

🎤 "Employees who left earned about 2,046 less per month on average. That's an average, though: there are high earners who left, too."

### 7.7 Attrition by Years at Company: clustered column chart
- **X-axis:** `Tenure Group` (sorted by `Tenure Group Order`) · **Y-axis:** `Attrition Rate`

| Years at company | Total | Left | Rate |
|---|---|---|---|
| 0-2 Years | 342 | 102 | **29.82%** |
| 3-5 Years | 434 | 60 | 13.82% |
| 6-10 Years | 448 | 55 | 12.28% |
| 11+ Years | 246 | 20 | 8.13% |

🎤 "Attrition is highest in the first 2 years, about 30%, and drops the longer people stay. The first two years are the riskiest period."

> ⚠️ **Important for interviews:** these charts show **patterns, not causes**. Say "is associated with" or "is linked to", never "causes". For example: low income is *linked to* higher attrition, but this data alone can't prove it *causes* people to leave.

---

## 8. Slicers

**Insert → Slicer** for each:

| Slicer | Column | Style |
|---|---|---|
| Department | `Department` | Dropdown |
| Gender | `Gender` | Tile (buttons) |
| Job Role | `JobRole` | Dropdown |
| Education | `Education Level` | Dropdown |

Also add **Insert → Buttons → Clear all slicers**.

**Slicer test:** select **Department = Sales** and **Gender = Female**. The cards should show **189** total, **38** left and **20.11%**.

---

## 9. Design (purple, lavender and pink, SaaS style)

### 9.1 Apply the theme file
**View** → **Themes** (open the dropdown arrow) → **Browse for themes** → select `hr_purple_theme.json`.

This sets the chart colors, fonts, page background, white rounded cards and title styles in one step.

**Two things to set by hand** (a theme can't know which value is which):
- In the **Gender** and **Income** charts, set **Left = pink `#EC4899`** and **Stayed = lavender `#C4B5FD`**: **Format** → **Columns/Bars** → pick the color for each series.
- In the **Age Group** combo chart, set the line to **pink `#EC4899`**.

### 9.2 Colors
| Role | Color | Hex |
|---|---|---|
| Page background | Pale lavender | `#F5F3FF` |
| Sidebar | Deep purple | `#4C1D95` |
| Cards and chart backgrounds | White | `#FFFFFF` |
| Main bars | Purple | `#7C3AED` |
| **Left / attrition** | Pink | `#EC4899` |
| **Stayed** | Lavender | `#C4B5FD` |
| Titles | Dark violet | `#2E1065` |
| Labels | Gray | `#6B7280` |

**Rule:** pink *always* means "left" and lavender *always* means "stayed", on every chart.

### 9.3 Fonts and spacing
- **Segoe UI** everywhere: page title **Semibold 20**, visual titles **Semibold 12**, labels **10**.
- **20 px** gap between all visuals. Use **Format → Align → Distribute** to space them evenly.
- On every visual: rounded corners 12 px, a soft shadow and gridlines off. The theme sets the corners and shadow.
- Write titles as questions, e.g. "Which departments lose the most people?"

### 9.4 Sidebar
1. **Insert → Shapes → Rectangle**. Place it on the left (about 260 px wide, full height) and fill it with `#4C1D95`.
2. Add a **Text box** on top: "HR Analytics" (white, Segoe UI Semibold 20).
3. Put the 4 slicers and the Clear button on the sidebar. Give the slicers white text, or white backgrounds.

### 9.5 Layout
Set the canvas size: **Format page → Canvas settings → Custom, 1600 × 900**.

```
┌──────────┬──────────────────────────────────────────────────────────────┐
│ HR       │ [Total Employees] [Left]  [Stayed]  [Attrition Rate]         │ KPI row
│ Analytics│   1,470          237      1,233       16.12%                 │
│          ├────────────────────┬────────────────────┬────────────────────┤
│ Filters  │ 1. Department      │ 4. Job Role        │ 2. Gender          │
│ ──────── │    (bar)           │    (bar, sorted)   │  (100% stacked)    │
│ Dept ▼   │                    │                    │                    │
│ Gender   ├──────────┬─────────┴─┬─────────────────┬┴────────────────────┤
│ Job Role │ 3. Age   │ 7. Years  │ 5. Job          │ 6. Avg Income      │
│ Educ. ▼  │  Group   │ at Company│  Satisfaction   │  Stayed vs Left    │
│ [Clear]  │ (combo)  │ (column)  │  (column)       │  (column)          │
└──────────┴──────────┴───────────┴─────────────────┴────────────────────┘
```

The eye goes from KPIs at the top, to *where* attrition happens in the middle, to *who* and *why* at the bottom.

---

## 10. Final checklist

- [ ] Connect to `localhost\SQLEXPRESS` / `HR_Analysis` (Import mode)
- [ ] Rename the table to `Employees` and remove the 3 constant columns
- [ ] Add 7 calculated columns and set **Sort by column** for Tenure Group
- [ ] Add 5 measures and format them
- [ ] Apply `hr_purple_theme.json`
- [ ] Add 4 KPI cards: check **1,470 / 237 / 1,233 / 16.12%**
- [ ] Build the 7 visuals: check each against the tables in Section 7
- [ ] Set Left = pink and Stayed = lavender by hand
- [ ] Add the sidebar, 4 slicers and the Clear button: run the **Sales + Female = 20.11%** test
- [ ] Align and space everything evenly
- [ ] Save as `HR_Attrition_Dashboard.pbix` in the project folder
- [ ] **File → Export → Export to PDF** for your portfolio
