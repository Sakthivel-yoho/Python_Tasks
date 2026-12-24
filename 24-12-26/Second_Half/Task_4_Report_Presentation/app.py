import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Employee Attrition Dashboard",
    layout="wide"
)

base_dir = (
    Path(__file__).resolve().parent
    / "../Task_3_Visualisations"
)

df = pd.read_csv(
    base_dir / "data/clean_data.csv"
)

figures = base_dir / "reports/figures"

st.title("Employee Attrition Dashboard")

st.caption("IBM HR Analytics Employee Attrition")

attrition = (
    df["Attrition"].str.lower() == "yes"
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Employees", len(df))

col2.metric("Employees Left", int(attrition.sum()))

col3.metric(
    "Attrition Rate",
    f"{attrition.mean()*100:.2f}%"
)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Department-wise Attrition")
    st.image(str(figures / "bar_chart.png"))

with right:
    st.subheader("Income by Attrition Status")
    st.image(str(figures / "box_plot.png"))

st.subheader("Recommendations")

st.write("- Review overtime and workload policies.")
st.write("- Evaluate compensation and retention strategies.")