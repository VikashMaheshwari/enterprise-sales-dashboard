# Power BI Dashboard Setup Guide

## Prerequisites
- Power BI Desktop (latest version)
- Clean dataset: `data/clean_sales_data.csv`

## Step 1: Import Data

1. Open Power BI Desktop
2. Click **Get Data** > **Text/CSV**
3. Navigate to `data/clean_sales_data.csv`
4. Click **Transform Data** to open Power Query Editor

## Step 2: Data Transformations in Power Query

```
1. Set data types:
   - Order_Date → Date
   - Quantity → Whole Number
   - Unit_Price, Gross_Revenue, Net_Revenue, COGS, Profit → Decimal Number
   - Discount_Pct, Profit_Margin → Decimal Number
   - Days_to_Close → Whole Number
   - Is_Won → Whole Number
   - All other fields → Text

2. Create a Date Table:
   - New Table > DateTable = CALENDAR(DATE(2022,1,1), DATE(2024,12,31))
   - Add columns: Year, Quarter, Month, MonthName, WeekDay

3. Create relationships:
   - Sales[Order_Date] → DateTable[Date] (Many to One)
```

## Step 3: Dashboard Pages

### Page 1: Executive Summary
- **KPI Cards**: Total Revenue, Profit, Win Rate, Avg Deal Size, Avg Days to Close
- **Line Chart**: Monthly revenue trend (use DateTable)
- **Donut Chart**: Revenue by Region
- **Slicer**: Fiscal Year, Quarter

### Page 2: Regional Deep Dive
- **Map Visual**: Revenue by Region (bubble size)
- **Stacked Bar**: Revenue by Region and Product Line
- **Table**: Top 10 Sales Reps by Revenue
- **Slicer**: Region, Product Line

### Page 3: Product Performance
- **Clustered Bar**: Revenue vs Profit by Product Line
- **Gauge**: Profit Margin by Product (target: 40%)
- **Treemap**: Revenue by Product and Channel
- **Matrix**: Product x Quarter revenue with conditional formatting

### Page 4: Sales Pipeline
- **Funnel**: Deal Stage distribution
- **Bar Chart**: Win Rate by Channel
- **Scatter**: Deal Size vs Days to Close
- **Card**: Total Pipeline Value (Pending + Negotiation)

## Step 4: Apply DAX Measures

Refer to `docs/dax_measures.md` for all DAX formulas. Create each measure in the appropriate table.

## Step 5: Formatting

- Use theme colors: `#2E86AB`, `#A23B72`, `#F18F01`, `#C73E1D`, `#3B1F2B`
- Set background to light gray (`#F8F9FA`)
- Use consistent font: Segoe UI, 10pt for body, 14pt for titles
- Add company logo and page navigation buttons
