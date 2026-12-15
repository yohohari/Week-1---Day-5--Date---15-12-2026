import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Employee Compensation Dashboard", layout="wide")
st.title("Employee Compensation & Workforce Dashboard")
st.markdown("Interactive view of `clean_data.csv` (33 employees across 5 departments and 4 cities).")

df = pd.read_csv("clean_data.csv")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Average Salary by Department")
    dept_avg = df.groupby("Department")["Salary"].mean().sort_values(ascending=False)
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.barplot(x=dept_avg.index, y=dept_avg.values, hue=dept_avg.index, palette="viridis", legend=False, ax=ax1)
    ax1.set_ylabel("Average Salary (INR)")
    ax1.set_xlabel("Department")
    plt.tight_layout()
    st.pyplot(fig1)

with col2:
    st.subheader("2. Age vs. Salary by Department")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=df, x="Age", y="Salary", hue="Department", s=90, ax=ax2)
    ax2.set_ylabel("Salary (INR)")
    ax2.set_xlabel("Age")
    plt.tight_layout()
    st.pyplot(fig2)
