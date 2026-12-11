import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Dataset
df = pd.read_csv("Telco-Customer-Churn.csv")

df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)
df.dropna(inplace=True)

# Dashboard Title
st.title("📊 Customer Churn Analysis Dashboard")
st.write("Telecom Customer Churn Data Analysis")

# KPIs
total = len(df)
churned = len(df[df["Churn"] == "Yes"])
retained = len(df[df["Churn"] == "No"])
rate = churned / total * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total)
col2.metric("Churned Customers", churned)
col3.metric("Retained Customers", retained)
col4.metric("Churn Rate", f"{rate:.2f}%")

st.divider()

# Contract Filter
st.subheader("Contract Analysis")

contract = st.selectbox(
    "Select Contract",
    ["All", "Month-to-month", "One year", "Two year"]
)

if contract != "All":
    filtered = df[df["Contract"] == contract]
else:
    filtered = df

# Graph 1
fig, ax = plt.subplots(figsize=(8, 4))

sns.countplot(data=filtered, x="Contract", hue="Churn", ax=ax)

ax.set_title("Churn by Contract")
st.pyplot(fig)

# Graph 2
st.subheader("Monthly Charges Analysis")

fig, ax = plt.subplots(figsize=(8, 4))

sns.boxplot(data=filtered, x="Churn", y="MonthlyCharges", ax=ax)

st.pyplot(fig)

# Graph 3
st.subheader("Customer Tenure Analysis")

fig, ax = plt.subplots(figsize=(8, 4))

sns.boxplot(data=filtered, x="Churn", y="tenure", ax=ax)

st.pyplot(fig)

# Conclusion
st.subheader("Business Insights")

st.write(
    f"Overall customer churn rate is {rate:.2f}%."
)

st.write(
    "Customers with shorter tenure and month-to-month "
    "contracts show higher churn in this dataset."
)

st.success("Customer Churn Dashboard Loaded Successfully!")
