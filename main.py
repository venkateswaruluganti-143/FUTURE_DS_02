import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder
os.makedirs("images", exist_ok=True)

# Load dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Check missing values again
print("\nMissing Values After Conversion:")
print(df.isnull().sum())

# Remove missing values
df.dropna(inplace=True)

# Confirm removal
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -------------------------------
# Churn Count
# -------------------------------

print("\nChurn Count:")
print(df["Churn"].value_counts())

plt.figure(figsize=(6, 4))
sns.countplot(x="Churn", data=df)

plt.title("Customer Churn Count")
plt.xlabel("Churn")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/churn_count.png")
plt.show()

# -------------------------------
# Churn Percentage
# -------------------------------

churn_percentage = (
    df["Churn"]
    .value_counts(normalize=True)
    * 100
)

print("\nChurn Percentage:")
print(churn_percentage)

# -------------------------------
# Contract-wise Churn Analysis
# -------------------------------

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"]
)

print("\nContract Wise Churn:")
print(contract_churn)

contract_churn.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Contract-wise Churn Analysis")
plt.xlabel("Contract Type")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/contract_churn.png")
plt.show()

# -------------------------------
# Payment Method Churn Analysis
# -------------------------------

payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"]
)

print("\nPayment Method Churn:")
print(payment_churn)

payment_churn.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Payment Method Churn Analysis")
plt.xlabel("Payment Method")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/payment_method_churn.png")
plt.show()

# -------------------------------
# Gender-wise Churn Analysis
# -------------------------------

gender_churn = pd.crosstab(
    df["gender"],
    df["Churn"]
)

print("\nGender Wise Churn:")
print(gender_churn)

gender_churn.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Gender-wise Churn Analysis")
plt.xlabel("Gender")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/gender_churn.png")
plt.show()

# -------------------------------
# Senior Citizen Churn Analysis
# -------------------------------

senior_churn = pd.crosstab(
    df["SeniorCitizen"],
    df["Churn"]
)

print("\nSenior Citizen Churn:")
print(senior_churn)

senior_churn.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Senior Citizen Churn Analysis")
plt.xlabel("Senior Citizen")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/senior_citizen_churn.png")
plt.show()

# -------------------------------
# Internet Service Churn Analysis
# -------------------------------

internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"]
)

print("\nInternet Service Churn:")
print(internet_churn)

internet_churn.plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Internet Service vs Churn")
plt.xlabel("Internet Service")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/internet_service_churn.png")
plt.show()

# -------------------------------
# Tenure vs Churn
# -------------------------------

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="tenure",
    hue="Churn",
    multiple="stack",
    bins=30
)

plt.title("Tenure vs Churn")
plt.xlabel("Tenure (Months)")
plt.ylabel("Customer Count")

plt.tight_layout()
plt.savefig("images/tenure_vs_churn.png")
plt.show()

# -------------------------------
# Monthly Charges vs Churn
# -------------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    x="Churn",
    y="MonthlyCharges",
    data=df
)

plt.title("Monthly Charges vs Churn")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")

plt.tight_layout()
plt.savefig("images/monthly_charges_vs_churn.png")
plt.show()

# -------------------------------
# Total Charges Distribution
# -------------------------------

plt.figure(figsize=(8, 5))

sns.histplot(
    df["TotalCharges"],
    bins=30,
    kde=True
)

plt.title("Total Charges Distribution")
plt.xlabel("Total Charges")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("images/total_charges_distribution.png")
plt.show()

# -------------------------------
# Correlation Heatmap
# -------------------------------

numeric_df = df.select_dtypes(
    include=["int64", "float64"]
)

plt.figure(figsize=(8, 6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("images/correlation_heatmap.png")
plt.show()

# -------------------------------
# Key Insights
# -------------------------------

print("\n========== KEY INSIGHTS ==========")

print("1. Month-to-month contract customers show the highest churn.")
print("2. Customers with shorter tenure are more likely to leave.")
print("3. Customers paying higher monthly charges tend to churn more.")
print("4. Electronic check users generally have higher churn rates.")
print("5. Fiber optic users exhibit relatively higher churn.")
print("6. Long-term contract customers are more likely to stay.")
print("7. Senior citizens show slightly higher churn behavior.")

print("\nAnalysis Completed Successfully!")