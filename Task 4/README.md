# Employee Compensation & Workforce Analysis (Task 2)

This project analyzes `clean_data.csv` (33 employee records) to uncover compensation patterns across departments, cities, age, and gender, and packages the findings into an HTML report and an interactive Streamlit dashboard.

## Project Files
- `clean_data.csv` — Cleaned employee dataset (33 rows, 9 columns).
- `employee_analysis.ipynb` — Jupyter Notebook containing data loading, 3 visualizations, and key findings.
- `employee_analysis.html` — Exported HTML report generated via `jupyter nbconvert`.
- `summary_of_findings.md` — One-page summary (problem, data, 3 insights, 2 recommendations, limitations) and 5-minute presentation outline.
- `app.py` — Bonus Streamlit app displaying two interactive charts.
- `requirements.txt` — Python dependencies.

## How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run & Export the Notebook Report
Execute the notebook and export it to HTML:
```bash
python -m jupyter nbconvert --to html --execute employee_analysis.ipynb
```
Open `employee_analysis.html` in any web browser to view the report.

### 3. Run the Bonus Streamlit App
```bash
python -m streamlit run app.py
```
