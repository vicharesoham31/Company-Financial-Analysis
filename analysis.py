
import pandas as pd
import numpy as np

# Generate 1000 transactions
np.random.seed(42)

n = 1000

# Create dataset
data = {
    "Transaction_ID": range(1001, 1001 + n),

    "Date": pd.date_range(
        start="2025-01-01",
        periods=n,
        freq="D"
    ),

    "Region": np.random.choice(
        ["North", "South", "East", "West"],
        n
    ),

    "Product": np.random.choice(
        ["Laptop", "Mobile", "Tablet", "Monitor", "Keyboard"],
        n
    ),

    "Category": np.random.choice(
        ["Electronics", "Accessories"],
        n
    ),

    "Quantity": np.random.randint(1, 10, n),

    "Unit_Price": np.random.choice(
        [500, 1000, 5000, 10000, 50000],
        n
    ),

    "Cost": np.random.randint(500, 30000, n),

    "Expenses": np.random.randint(100, 5000, n)
}

# Convert dictionary into DataFrame
df = pd.DataFrame(data)

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# Calculate profit
df["Profit"] = df["Revenue"] - df["Cost"] - df["Expenses"]

# Save dataset
df.to_csv("data/financial_data.csv", index=False)

print("Financial dataset created successfully!")

print(df.head())

print("\nDataset Shape:", df.shape)



# STEP 3: EXPLORATORY DATA ANALYSIS

import pandas as pd

# Load dataset
df = pd.read_csv("data/financial_data.csv")

# First 5 records
print("\nFirst 5 Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Unique values
print("\nUnique Regions:")
print(df["Region"].unique())

print("\nUnique Products:")
print(df["Product"].unique())

print("\nUnique Categories:")
print(df["Category"].unique())


# STEP 4: DATA CLEANING

import pandas as pd

df = pd.read_csv("data/financial_data.csv")

# Check missing values
print("Missing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing numerical values with median
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill missing categorical values
df["Region"] = df["Region"].fillna("Unknown")


# Check duplicates
print("Duplicates Before Cleaning:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

print("Duplicates After Cleaning:", df.duplicated().sum())


# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

print(df["Date"].dtype)

# Check invalid records
invalid_records = df[
    (df["Quantity"] <= 0) |
    (df["Unit_Price"] <= 0) |
    (df["Cost"] < 0) |
    (df["Expenses"] < 0)
]

print("Invalid Records:", len(invalid_records))


# Recalculate revenue
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# Recalculate profit
df["Profit"] = df["Revenue"] - df["Cost"] - df["Expenses"]


# Save cleaned dataset
df.to_csv("data/cleaned_financial_data.csv", index=False)

print("\nCleaned dataset saved successfully!")


print("\nFinal Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nFinal Dataset Preview:")
print(df.head())



# STEP 5: FINANCIAL KPI CALCULATIONS

import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_financial_data.csv")

# Calculate financial totals
total_revenue = df["Revenue"].sum()
total_cost = df["Cost"].sum()
total_expenses = df["Expenses"].sum()

# Calculate profit
gross_profit = total_revenue - total_cost
net_profit = gross_profit - total_expenses

# Calculate financial ratios
gross_profit_margin = (gross_profit / total_revenue) * 100
net_profit_margin = (net_profit / total_revenue) * 100
expense_ratio = (total_expenses / total_revenue) * 100
roi = (net_profit / total_cost) * 100

# Display financial report
print("\n========== FINANCIAL PERFORMANCE REPORT ==========")

print(f"Total Revenue: Rs. {total_revenue:,.2f}")
print(f"Total Cost: Rs. {total_cost:,.2f}")
print(f"Total Expenses: Rs. {total_expenses:,.2f}")

print(f"Gross Profit: Rs. {gross_profit:,.2f}")
print(f"Net Profit: Rs. {net_profit:,.2f}")

print(f"Gross Profit Margin: {gross_profit_margin:.2f}%")
print(f"Net Profit Margin: {net_profit_margin:.2f}%")
print(f"Expense Ratio: {expense_ratio:.2f}%")
print(f"ROI: {roi:.2f}%")

print("==================================================")


# Create KPI summary
kpi_data = {
    "Financial KPI": [
        "Total Revenue",
        "Total Cost",
        "Total Expenses",
        "Gross Profit",
        "Net Profit",
        "Gross Profit Margin",
        "Net Profit Margin",
        "Expense Ratio",
        "ROI"
    ],

    "Value": [
        total_revenue,
        total_cost,
        total_expenses,
        gross_profit,
        net_profit,
        gross_profit_margin,
        net_profit_margin,
        expense_ratio,
        roi
    ]
}

kpi_df = pd.DataFrame(kpi_data)

# Export to Excel
kpi_df.to_excel("data/financial_kpi_report.xlsx", index=False)

print("\nExcel KPI Report Generated Successfully!")



# STEP 6: FINANCIAL DATA ANALYSIS

import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_financial_data.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

print("Financial Analysis Started!")

# Monthly Revenue Analysis

df["Month"] = df["Date"].dt.to_period("M")

monthly_revenue = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

monthly_profit = df.groupby("Month")["Profit"].sum()

print("\nMonthly Profit:")
print(monthly_profit)


region_analysis = df.groupby("Region").agg({

    "Revenue": "sum",
    "Cost": "sum",
    "Expenses": "sum",
    "Profit": "sum"

})

print("\nRegion-wise Financial Analysis:")
print(region_analysis)


best_region = region_analysis["Revenue"].idxmax()

print("\nHighest Revenue Region:", best_region)


best_profit_region = region_analysis["Profit"].idxmax()

print("Highest Profit Region:", best_profit_region)


product_analysis = df.groupby("Product").agg({

    "Quantity": "sum",
    "Revenue": "sum",
    "Cost": "sum",
    "Expenses": "sum",
    "Profit": "sum"

})

print("\nProduct-wise Financial Analysis:")
print(product_analysis)

top_product = product_analysis["Revenue"].idxmax()

print("\nTop Revenue Product:", top_product)

top_profit_product = product_analysis["Profit"].idxmax()

print("Most Profitable Product:", top_profit_product)

category_analysis = df.groupby("Category").agg({

    "Revenue": "sum",
    "Cost": "sum",
    "Expenses": "sum",
    "Profit": "sum"

})

print("\nCategory-wise Analysis:")
print(category_analysis)

profitable_transactions = df[df["Profit"] > 0]

loss_transactions = df[df["Profit"] < 0]

print("\nProfitable Transactions:",
      len(profitable_transactions))

print("Loss-making Transactions:",
      len(loss_transactions))


region_analysis["Profit_Margin"] = (

    region_analysis["Profit"] /
    region_analysis["Revenue"]

) * 100

print("\nRegion-wise Profit Margin:")
print(region_analysis[["Profit_Margin"]])


with pd.ExcelWriter("data/financial_analysis_report.xlsx") as writer:

    monthly_revenue.to_frame(
        name="Revenue"
    ).to_excel(writer, sheet_name="Monthly Revenue")

    monthly_profit.to_frame(
        name="Profit"
    ).to_excel(writer, sheet_name="Monthly Profit")

    region_analysis.to_excel(
        writer, sheet_name="Region Analysis"
    )

    product_analysis.to_excel(
        writer, sheet_name="Product Analysis"
    )

    category_analysis.to_excel(
        writer, sheet_name="Category Analysis"
    )

print("\nFinancial Analysis Excel Report Created!")


# STEP 7: FINANCIAL DATA VISUALIZATION

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("data/cleaned_financial_data.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Create screenshots folder if not available
os.makedirs("screenshots", exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")

# Monthly Revenue
df["Month"] = df["Date"].dt.to_period("M")

monthly_revenue = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(12, 5))

monthly_revenue.plot(kind="line", marker="o")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("screenshots/monthly_revenue.png")

plt.show()



monthly_profit = df.groupby("Month")["Profit"].sum()

plt.figure(figsize=(12, 5))

monthly_profit.plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit (INR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("screenshots/monthly_profit.png")

plt.show()


region_revenue = df.groupby("Region")["Revenue"].sum()

plt.figure(figsize=(9, 5))

sns.barplot(
    x=region_revenue.index,
    y=region_revenue.values
)

plt.title("Region-wise Revenue Analysis")
plt.xlabel("Region")
plt.ylabel("Revenue (INR)")

plt.tight_layout()

plt.savefig("screenshots/region_revenue.png")

plt.show()

product_profit = df.groupby("Product")["Profit"].sum()

plt.figure(figsize=(10, 5))

sns.barplot(
    x=product_profit.index,
    y=product_profit.values
)

plt.title("Product-wise Profit Analysis")
plt.xlabel("Product")
plt.ylabel("Profit (INR)")

plt.tight_layout()

plt.savefig("screenshots/product_profit.png")

plt.show()

total_revenue = df["Revenue"].sum()

total_expenses = df["Expenses"].sum()

comparison = pd.Series({
    "Revenue": total_revenue,
    "Expenses": total_expenses
})

plt.figure(figsize=(8, 5))

sns.barplot(
    x=comparison.index,
    y=comparison.values
)

plt.title("Revenue vs Expenses")
plt.xlabel("Financial Metric")
plt.ylabel("Amount (INR)")

plt.tight_layout()

plt.savefig("screenshots/revenue_vs_expenses.png")

plt.show()

