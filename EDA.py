# Step 1: Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
df = pd.read_csv("C:/Users/rakes/OneDrive/Desktop/Rakesh Projects/Stock_prediction/NAIC/sales_data.csv")
print(df.head())

# Step 3: Basic info
print("\nDataset Info:")
print(df.info())
print("\nSummary Statistics:")
print(df.describe())

# Step 4: Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 5: Data Cleaning
df = df.fillna(0)

# Step 6: Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Step 7: Exploratory Analysis
print("\nUnique Regions:", df["Region"].unique())
print("\nUnique Products:", df["Product"].unique())

# Grouped Sales by Region
region_sales = df.groupby("Region")["TotalSales"].sum()
print("\nSales by Region:\n", region_sales)

# Grouped Sales by Product
product_sales = df.groupby("Product")["TotalSales"].sum()
print("\nSales by Product:\n", product_sales)

# ---------------- VISUALIZATIONS ----------------

# Total Sales by Region
plt.figure(figsize=(8,5))
sns.barplot(x="Region", y="TotalSales", data=df, estimator=sum, errorbar=None)
plt.title("Total Sales by Region")
plt.show()

# Total Sales by Product
plt.figure(figsize=(8,5))
sns.barplot(x="Product", y="TotalSales", data=df, estimator=sum, errorbar=None)
plt.title("Total Sales by Product")
plt.show()

# Sales Trend Over Time
plt.figure(figsize=(10,5))
sns.lineplot(x="Date", y="TotalSales", data=df, marker="o")
plt.xticks(rotation=45)
plt.title("Sales Trend Over Time")
plt.show()

# Sales Distribution by Product
plt.figure(figsize=(8,5))
sns.boxplot(x="Product", y="TotalSales", data=df)
plt.title("Sales Distribution by Product")
plt.show()

# Correlation Heatmap (numeric only)
plt.figure(figsize=(6,4))
sns.heatmap(df.select_dtypes(include=np.number).corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# EXTRA 1: Histogram of Total Sales
plt.figure(figsize=(8,5))
sns.histplot(df["TotalSales"], bins=10, kde=True)
plt.title("Distribution of Total Sales")
plt.show()

# EXTRA 2: Pairplot for numeric columns
sns.pairplot(df.select_dtypes(include=np.number))
plt.suptitle("Pairplot of Numeric Features", y=1.02)
plt.show()
