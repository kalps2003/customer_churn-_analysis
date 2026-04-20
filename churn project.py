
# Step 1 — Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3



# Step 2 — Load Dataset

df = pd.read_csv(r"C:\Users\kalpa\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv", encoding='latin1')



# Step 3 — Dataset Understanding

print("Dataset Shape:", df.shape)
print("\nColumns:\n", df.columns)
print("\nInfo:\n")
print(df.info())
print("\nMissing Values:\n", df.isnull().sum())


# Step 4 — Data Cleaning

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()



# Step 5 — Churn Distribution

sns.countplot(x="Churn", data=df)
plt.title("Customer Churn Distribution")
plt.show()



# Step 6 — Contract vs Churn

sns.countplot(x="Contract", hue="Churn", data=df)
plt.title("Contract vs Churn")
plt.show()


# Step 7 — Monthly Charges vs Churn

sns.boxplot(x="Churn", y="MonthlyCharges", data=df)
plt.title("Monthly Charges vs Churn")
plt.show()



sns.boxplot(x="Churn", y="tenure", data=df)
plt.title("Tenure vs Churn")
plt.show()



sns.countplot(x="InternetService", hue="Churn", data=df)
plt.title("Internet Service vs Churn")
plt.show()



plt.figure(figsize=(10,5))
sns.countplot(x="PaymentMethod", hue="Churn", data=df)
plt.xticks(rotation=45)
plt.title("Payment Method vs Churn")
plt.show()



plt.figure(figsize=(10,6))
numeric_df = df.select_dtypes(include=['int64','float64'])
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()




# Create database
conn = sqlite3.connect("customer_churn.db")

# Load data to SQL
df.to_sql("customers", conn, if_exists="replace", index=False)



# SQL Query 1 — Churn Count

query1 = """
SELECT Churn, COUNT(*) as total_customers
FROM customers
GROUP BY Churn
"""

print("\nSQL Query 1 - Churn Count")
print(pd.read_sql(query1, conn))



# SQL Query 2 — Contract vs Churn

query2 = """
SELECT Contract, Churn, COUNT(*) as total_customers
FROM customers
GROUP BY Contract, Churn
"""

print("\nSQL Query 2 - Contract vs Churn")
print(pd.read_sql(query2, conn))


# SQL Query 3 — Churn Rate

query3 = """
SELECT 
Contract,
COUNT(*) as total_customers,
SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churn_count,
ROUND(
SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)*100.0/
COUNT(*),2
) as churn_rate
FROM customers
GROUP BY Contract
"""

print("\nSQL Query 3 - Churn Rate")
print(pd.read_sql(query3, conn))


print("\n===== Business Insights =====")

print("1. Month-to-month customers have higher churn rate")
print("2. Customers with high monthly charges are more likely to churn")
print("3. New customers churn more")
print("4. Fiber optic customers churn more")
print("5. Electronic check payment users churn more")


# Step 14 — Business Recommendations

print("\n===== Business Recommendations =====")

print("1. Offer long-term contract discounts")
print("2. Reduce high monthly charges")
print("3. Improve new customer onboarding")
print("4. Improve fiber optic service")
print("5. Encourage automatic payment methods")


print("\nCustomer Churn Analysis Project Completed Successfully")
