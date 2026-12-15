# One-Page Summary of Findings

## Problem
Management needs to understand what drives employee compensation across the organization—specifically how salaries vary by department, city, age, and gender—to identify pay disparities and inform retention and budgeting decisions.

## Data
- **Source:** `clean_data.csv`
- **Size:** 33 employee records, 9 columns (`EmployeeID`, `Name`, `City`, `Department`, `Salary`, `JoiningDate`, `Age`, `Gender`, `JoiningDate_Missing_Flag`).
- **Completeness:** 0 missing values in the cleaned dataset; 1 record (`EmployeeID` 126) had its missing `JoiningDate` flagged (`JoiningDate_Missing_Flag = True`).

## 3 Key Insights
1. **Department is the primary driver of salary:** The **IT** department has the highest average salary at **67,000** (range: 53,000–72,000), followed by **Finance** (60,000) and **HR** (52,500). **Sales** has the lowest average salary at **48,444** (range: 44,000–56,000), despite having the largest headcount (9 employees).
2. **Hyderabad leads city-level compensation:** Employees in **Hyderabad** earn an average of **62,786**, noticeably higher than **Mumbai** (54,250), **Bangalore** (53,563), and **Chennai** (53,375). This is driven by a high concentration of IT roles in Hyderabad.
3. **Age has only a weak correlation with salary ($r = 0.25$):** Older employees do not consistently earn more; for example, several senior-aged Sales employees earn less than younger IT employees. Additionally, overall average salary is higher for **Male** employees (**58,656**) than **Female** employees (**52,676**).

## 2 Recommendations
1. **Review Sales compensation bands:** Benchmark Sales base pay against market rates and introduce performance-linked incentives to reduce retention risk in the largest department.
2. **Conduct a gender pay-parity audit:** Evaluate compensation within each department and role level to determine whether the 5,980 average gender pay gap reflects role distribution (e.g., fewer women in IT) or unequal pay for equal work.

## Limitations
- **Small sample size ($n = 33$):** Averages for smaller groups (e.g., Finance and Marketing with 5 employees each) are sensitive to individual outliers.
- **Missing role/seniority and performance data:** The dataset lacks job title/level, tenure-adjusted performance ratings, and bonus/commission data, which are critical for explaining Sales vs. IT pay differences.
- **Imputed joining date:** One record has a flagged missing joining date, which limits time-based tenure analysis.

---

## 5-Minute Presentation Outline
1. **The Question (30s):** What factors drive employee salary across our 4 cities and 5 departments, and where do pay gaps exist?
2. **Chart 1 — Average Salary by Department (1m):** Show IT (67,000) vs. Sales (48,444) and explain headcount vs. pay.
3. **Chart 2 — Average Salary by City (1m):** Show Hyderabad (62,786) leading due to IT concentration.
4. **Chart 3 — Age vs. Salary by Department (1m):** Show weak age correlation ($r = 0.25$) and clear departmental clustering.
5. **Recommendations & Next Steps (1m30s):** Review Sales pay bands and run a department-level gender pay-parity audit.
