# Superstore-Management-Analysis-Python-Power-BI-Project
A complete data analysis workflow using Python for EDA and Power BI for business insights.

Project Overview

This project takes the Superstore dataset and breaks it down from two angles:

Python (Pandas, NumPy, Matplotlib, Seaborn)
→ Deep-dive into raw data, cleaning, formatting, and exploratory analysis.

Power BI Dashboards
→ Visual stories about sales, customers, inventory, suppliers, and delivery performance.

## PART 1 — Python Exploratory Data Analysis
-- Steps Performed

Here’s what the Python script covered:

1️. Data Loading & Inspection

Head, tail, shape, info

Null value check

Duplicate check

Datatype validation

Basic summary statistics

2️. Data Cleaning & Formatting

Converted Order Date and Ship Date to datetime

Identified categorical & numerical columns

Fixed formats for calculations

3️. Exploratory Analysis

Category/Region-level breakdown

Payment mode frequency

Order & delivery distribution

Stock, cost, and profit behavior

Monthly sales/profit trends

Correlation heatmap

4️. Data Aggregations

Category-wise sales & profit

Regional performance

Monthly trends

Key metrics:

Total Sales

Total Profit

Profit Margin

Number of Orders

## PART 2 — Power BI Dashboards

You built three full dashboards, each serving a different analytical role.

1️. Superstore Performance Dashboard

Shows the business health at a glance.

- Sales by category
- Payment mode distribution
- Customer segment share
- Sales over time (trend line)
- Top 10 products
- KPIs (Sales, Profit, Quantity, Avg Discount)
- Region filter + Category filter

2️. Inventory & Supplier Dashboard

Tracks what's happening behind the scenes.

- Stock left by category
- Supplier-wise summary
- Auto Reorder pie chart
- Reorder Quantity Trend
- KPIs:

Total Stock Left

Low Stock Count

Avg Reorder Quantity
✔ Region filter + Category filter

3️. Customer & Delivery Insights Dashboard

Focuses on customers and delivery outcomes.

- Profit by region
- Delivery status sales
- Profit by customer segment
- Customer count over months
- Top 5 customers
- KPIs:

Total Customers

Total Quantity

Dominant Payment Mode

# Key Insights from the Project

Here’s where you show you’re not just pressing buttons — you can interpret data.

Sales are strongest in the Electronics & Grocery categories.

Consumer segment contributes the highest customer share.

Cash is still the most dominant payment mode.

North & South regions show the highest profit generation.

Huge reorder spikes in June & December → seasonal demand.

Office Supplies consistently has lower profit margin compared to other categories.

Returned and Cancelled orders have surprisingly high sales value → inefficiency.

# Tools Used
Python Libraries

Pandas

NumPy

Matplotlib

Seaborn

Power BI Components

Power Query

DAX Measures

Bookmarks

Custom themes

Filters/Slicers

Table/Bar/Pie/Line visuals
