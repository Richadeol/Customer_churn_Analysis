# Customer Churn Analysis
# Python, Pandas, Matplotlib, Seaborn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Dataset
df = pd.read_csv("Telco-Customer-Churn.csv")

print("Dataset Loaded Successfully!")
print(df.head())

# 2. Dataset Information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

# 3. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Remove Customer ID because it is not useful for analysis
if "customerID" in df.columns:
    df.drop("customerID", axis=1, inplace=True)

# 5. Convert TotalCharges into numeric
if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

# Remove rows with missing TotalCharges
df.dropna(inplace=True)

# 6. Basic Statistics
print("\nStatistical Summary:")
print(df.describe())

# 7. Churn Count
print("\nChurn Count:")
print(df["Churn"].value_counts())

# 8. Churn Percentage
churn_percentage = df["Churn"].value_counts(normalize=True) * 100

print("\nChurn Percentage:")
print(churn_percentage)

# 9. Churn Visualization
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="Churn")

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")

plt.show()

# 10. Churn by Contract Type
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Contract", hue="Churn")

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.xticks(rotation=15)
plt.show()

# 11. Churn by Internet Service
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="InternetService", hue="Churn")

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.show()

# 12. Monthly Charges vs Churn
plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Churn", y="MonthlyCharges")

plt.title("Monthly Charges vs Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")

plt.show()

# 13. Tenure vs Churn
plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Churn", y="tenure")

plt.title("Tenure vs Churn")
plt.xlabel("Churn")
plt.ylabel("Tenure (Months)")

plt.show()

print("\nCustomer Churn Analysis Completed Successfully!")

# BUSINESS INSIGHTS

total_customers = len(df)

churned_customers = len(df[df["Churn"] == "Yes"])

churn_rate = (churned_customers / total_customers) * 100

print("\n----- BUSINESS INSIGHTS -----")

print("Total Customers:", total_customers)

print("Churned Customers:", churned_customers)

print("Retained Customers:", total_customers - churned_customers)

print("Churn Rate:", round(churn_rate, 2), "%")

# Contract-wise Churn Rate

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"],
    normalize="index"
) * 100

print("\nContract-wise Churn Percentage:")
print(contract_churn.round(2))

# Tenure Analysis

print("\nAverage Tenure:")
print(df.groupby("Churn")["tenure"].mean())

# Monthly Charges Analysis

print("\nAverage Monthly Charges:")
print(df.groupby("Churn")["MonthlyCharges"].mean())

print("\nBusiness Insights Completed!")

# ADVANCED ANALYSIS

# 1. Churn by Payment Method
plt.figure(figsize=(10, 5))

sns.countplot(data=df, x="PaymentMethod", hue="Churn")

plt.title("Customer Churn by Payment Method")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("payment_method_churn.png")
plt.show()


# 2. Churn by Senior Citizen
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="SeniorCitizen", hue="Churn")

plt.title("Churn by Senior Citizen")
plt.tight_layout()
plt.savefig("senior_citizen_churn.png")
plt.show()


# 3. Churn by Dependents
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="Dependents", hue="Churn")

plt.title("Churn by Dependents")
plt.tight_layout()
plt.savefig("dependents_churn.png")
plt.show()


# ADVANCED ANALYSIS

# 1. Churn by Payment Method
plt.figure(figsize=(10, 5))

sns.countplot(data=df, x="PaymentMethod", hue="Churn")

plt.title("Customer Churn by Payment Method")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("payment_method_churn.png")
plt.show()


# 2. Churn by Senior Citizen
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="SeniorCitizen", hue="Churn")

plt.title("Churn by Senior Citizen")
plt.tight_layout()
plt.savefig("senior_citizen_churn.png")
plt.show()


# 3. Churn by Dependents
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="Dependents", hue="Churn")

plt.title("Churn by Dependents")
plt.tight_layout()
plt.savefig("dependents_churn.png")
plt.show()


# ADVANCED ANALYSIS

# 1. Churn by Payment Method
plt.figure(figsize=(10, 5))

sns.countplot(data=df, x="PaymentMethod", hue="Churn")

plt.title("Customer Churn by Payment Method")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("payment_method_churn.png")
plt.show()


# 2. Churn by Senior Citizen
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="SeniorCitizen", hue="Churn")

plt.title("Churn by Senior Citizen")
plt.tight_layout()
plt.savefig("senior_citizen_churn.png")
plt.show()


# 3. Churn by Dependents
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="Dependents", hue="Churn")

plt.title("Churn by Dependents")
plt.tight_layout()
plt.savefig("dependents_churn.png")
plt.show()

# ADVANCED ANALYSIS

# 1. Churn by Payment Method
plt.figure(figsize=(10, 5))

sns.countplot(data=df, x="PaymentMethod", hue="Churn")

plt.title("Customer Churn by Payment Method")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("payment_method_churn.png")
plt.show()


# 2. Churn by Senior Citizen
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="SeniorCitizen", hue="Churn")

plt.title("Churn by Senior Citizen")
plt.tight_layout()
plt.savefig("senior_citizen_churn.png")
plt.show()


# 3. Churn by Dependents
plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="Dependents", hue="Churn")

plt.title("Churn by Dependents")
plt.tight_layout()
plt.savefig("dependents_churn.png")
plt.show()


print("Advanced Analysis Completed!")