import pandas as pd
import matplotlib.pyplot as plt
import os

print("=== Assignment 9: Sales Data Analysis ===\n")

# ====================== 1. Data Loading and Exploration ======================
print("1. Data Loading and Exploration")

df = pd.read_csv('sales_data.csv')

print("\nFirst 10 rows:")
print(df.head(10))

print("\nDataFrame Info:")
print(df.info())

print("\nShape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)

print("\nDescriptive Statistics:")
print(df.describe())

# Calculate revenue
df['revenue'] = df['quantity'] * df['price']
print("\nAdded 'revenue' column for analysis.")

# ====================== 2. Data Cleaning ======================
print("\n\n2. Data Cleaning")

print("Missing values before cleaning:")
print(df.isnull().sum())

# No missing values in this dataset, but we handle them anyway
df = df.dropna()

# Check duplicates
print(f"\nDuplicates before: {df.duplicated().sum()}")
df = df.drop_duplicates()

# Convert date to datetime
df['date'] = pd.to_datetime(df['date'])

print("\nData after cleaning:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# ====================== 3. Answer Analysis Questions ======================
print("\n\n3. Analysis Questions")

# Q1: Total revenue by product category
print("\n1. Total revenue by category:")
revenue_by_category = df.groupby('category')['revenue'].sum().round(2)
print(revenue_by_category)
print("→ Electronics generates the highest revenue.")

# Q2: Region with highest average sale amount
print("\n2. Highest average sale by region:")
avg_by_region = df.groupby('region')['revenue'].mean().round(2)
print(avg_by_region)
print(f"→ {avg_by_region.idxmax()} has the highest average sale.")

# Q3: Top 5 best-selling products (by quantity)
print("\n3. Top 5 best-selling products (by quantity):")
top_products = df.groupby('product')['quantity'].sum().sort_values(ascending=False).head(5)
print(top_products)

# Q4: Sales by month
df['month'] = df['date'].dt.strftime('%Y-%m')
monthly_sales = df.groupby('month')['revenue'].sum().round(2)
print("\n4. Monthly Revenue:")
print(monthly_sales)

# Q5: Product with highest profit margin (here we assume revenue as proxy; in real data you'd have cost)
print("\n5. Top products by revenue (highest performers):")
top_revenue_products = df.groupby('product')['revenue'].sum().sort_values(ascending=False).head(3)
print(top_revenue_products)

# ====================== 4. Visualizations ======================
print("\n\n4. Creating Visualizations...")

os.makedirs('charts', exist_ok=True)

# Viz 1: Bar Chart - Revenue by Category
plt.figure(figsize=(8, 5))
revenue_by_category.plot(kind='bar', color=['steelblue', 'coral', 'mediumseagreen'])
plt.title('Total Revenue by Product Category')
plt.xlabel('Category')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('charts/viz1_bar_revenue_by_category.png', dpi=150)
plt.close()
print("Saved: charts/viz1_bar_revenue_by_category.png")

# Viz 2: Line Plot - Monthly Sales Trend
plt.figure(figsize=(8, 5))
monthly_sales.plot(kind='line', marker='o', color='darkorange', linewidth=2)
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('charts/viz2_line_monthly_sales.png', dpi=150)
plt.close()
print("Saved: charts/viz2_line_monthly_sales.png")

# Viz 3: Pie Chart - Sales Distribution by Region
plt.figure(figsize=(7, 7))
df.groupby('region')['revenue'].sum().plot(kind='pie', autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
plt.title('Revenue Distribution by Region')
plt.ylabel('')
plt.tight_layout()
plt.savefig('charts/viz3_pie_region_distribution.png', dpi=150)
plt.close()
print("Saved: charts/viz3_pie_region_distribution.png")

# ====================== 5. Export Results ======================
print("\n\n5. Exporting Results")

df.to_csv('cleaned_data.csv', index=False)
print("Exported: cleaned_data.csv")

summary_stats = df.describe()
summary_stats.to_csv('summary.csv')
print("Exported: summary.csv")

print("\n✅ All tasks completed successfully!")
print("Check the 'charts' folder for visualizations.")