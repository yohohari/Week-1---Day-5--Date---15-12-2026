# Week 1 - Day 5: Employee Data Analysis Project

## Project Overview

This project focuses on Employee Data Analysis using Python and Pandas. It covers data cleaning, exploratory data analysis (EDA), data visualisation, reporting, and GitHub version control.

The main objective is to clean employee data, analyse important business insights, create meaningful visualisations, and present the findings.

## Dataset Details

**Dataset Name:** `employee_data_dirty.csv`

**Columns:**
- EmployeeID
- Name
- City
- Department
- Salary
- JoiningDate
- Age
- Gender

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Git & GitHub
- Jupyter nbconvert
- Streamlit (Bonus)

## Project Tasks

### Task 1: Data Cleaning

- Handle missing values using appropriate methods such as mean, median, mode, or dropping records.
- Fix incorrect data types.
- Remove duplicate records.
- Standardise text values using strip(), lower(), and title().
- Detect outliers using the IQR method and box plots.
- Create a before-and-after summary table.
- Save the cleaned dataset as `clean_data.csv`.

**Expected Output:**

| Metric | Before | After |
|---|---:|---:|
| Rows | 1480 | 1470 |
| Missing Values | 214 | 0 |
| Duplicates | 10 | 0 |

*Note: These are example expected results.*

### Task 2: Exploratory Data Analysis (EDA)

- Calculate mean, median, minimum, maximum, and standard deviation.
- Use `groupby().agg()` to compare departments, cities, and genders.
- Find correlations using `df.corr()`.
- Identify the top 3 relationships between numeric columns.
- Answer at least 3 out of 5 business questions using numerical results.
- Merge a second table using `pd.merge()`.

**Bonus:** Create a pivot table using `pd.pivot_table()`.

### Task 3: Five Visualisations

Create at least five visualisations:

1. Bar Chart
2. Histogram
3. Scatter Plot
4. Line Chart
5. Box Plot or Heatmap

**Requirements:**
- Add chart titles.
- Label X-axis and Y-axis.
- Include units and legends where needed.
- Write one insight sentence below each chart.
- Maintain a consistent colour scheme.
- Save all figures inside `reports/figures/`.

### Task 4: Report and Presentation

- Prepare a one-page summary of findings.
- Include the problem statement and dataset details.
- Explain 3 key insights.
- Provide 2 recommendations.
- Mention project limitations.
- Export the notebook as HTML or PDF using Jupyter nbconvert.
- Update README and requirements.txt.
- Create a GitHub Pull Request.
- Get a review and merge the Pull Request into the main branch.
- Prepare a 5-minute presentation.

**Bonus Challenge:** Create a Streamlit application displaying two charts.

## Project Folder Structure

```text
Employee_Data_Analysis/
│
├── data/
│   ├── employee_data_dirty.csv
│   └── clean_data.csv
│
├── notebooks/
│   └── employee_analysis.ipynb
│
├── reports/
│   ├── figures/
│   │   ├── bar_chart.png
│   │   ├── histogram.png
│   │   ├── scatter_plot.png
│   │   ├── line_chart.png
│   │   └── box_plot.png
│   │
│   └── employee_analysis.html
│
├── requirements.txt
├── README.md
└── app.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to Project Folder

```bash
cd Employee_Data_Analysis
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```bash
.venv\Scripts\Activate
```

### 5. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn jupyter nbconvert streamlit
```

### 6. Start Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook inside the `notebooks/` folder and execute the cells.

## Export Notebook

Export the notebook as a Python script:

```bash
jupyter nbconvert --to script notebooks/employee_analysis.ipynb
```

Export the notebook as HTML:

```bash
jupyter nbconvert --to html notebooks/employee_analysis.ipynb
```

## GitHub Workflow

### Create a Feature Branch

```bash
git checkout -b feature/employee-analysis
```

### Add and Commit Files

```bash
git add .
git commit -m "Complete employee data analysis project"
```

### Push to GitHub

```bash
git push -u origin feature/employee-analysis
```

Create a Pull Request on GitHub, get it reviewed, and merge it into the main branch.

## Learning Outcomes

- Data cleaning and preprocessing.
- Handling missing values and duplicates.
- Data type conversion and outlier detection.
- Exploratory Data Analysis.
- GroupBy, aggregation, correlation, and merging.
- Data visualisation using Matplotlib and Seaborn.
- Report generation using Jupyter nbconvert.
- Git and GitHub Pull Request workflow.
- Presenting business insights using data.

## Conclusion

This project demonstrates the complete employee data analysis workflow, from raw data cleaning to exploratory analysis, visualisation, reporting, and presentation. It helps develop practical Python, Pandas, data analysis, and data engineering skills.
