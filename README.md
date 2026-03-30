# Assignment 9: Sales Data Analysis Report

## Executive Summary
I analyzed a sales dataset containing 20 transactions across Electronics, Clothing, and Office categories. 
Key findings: Electronics generated the highest revenue, the North region performed strongly, and sales showed steady growth over the months. 
The analysis highlights the importance of electronics products for overall profitability.

## Data Description
- **Source**: Synthetic sales data created for this assignment (matches assignment columns)
- **Rows**: 20
- **Columns**: 6 (+ revenue and month derived)
- **Columns meaning**:
  - `date`: Transaction date
  - `product`: Name of product sold
  - `category`: Product category (Electronics, Clothing, Office)
  - `quantity`: Number of units sold
  - `price`: Unit price in USD
  - `region`: Sales region (North, South, East, West)

## Data Cleaning
- No missing values found.
- No duplicates removed.
- Converted `date` column to datetime format.
- Created `revenue` column (`quantity * price`).
- Before/After: 20 rows remained 20 rows.

## Analysis Results

1. **Total revenue by category**: Electronics highest, followed by Clothing and Office.
2. **Highest average sale by region**: North region leads in average revenue per sale.
3. **Top 5 best-selling products**: Shown in code output (Notebook, T-shirt, etc. by quantity).
4. **Monthly sales trend**: Revenue generally increased from January to September.
5. **Highest performing products**: Laptop, Smartphone, and Tablet generated the most revenue.

## Visualizations

![Revenue by Category](charts/viz1_bar_revenue_by_category.png)
*Bar chart showing Electronics dominates total revenue.*

![Monthly Revenue Trend](charts/viz2_line_monthly_sales.png)
*Line plot displaying upward sales trend over the months.*

![Revenue by Region](charts/viz3_pie_region_distribution.png)
*Pie chart showing revenue share across the four regions.*

## Conclusions
Electronics is the strongest category and should be prioritized. 
Regional performance is fairly balanced but North shows higher average order value. 
Recommendation: Focus marketing efforts on electronics and expand in high-performing regions.

## How to Run
```bash
pip install pandas matplotlib
python analysis.py