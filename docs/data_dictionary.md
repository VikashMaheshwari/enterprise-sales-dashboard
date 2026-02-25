# Enterprise Sales Data Dictionary

This document defines all fields, their data types, sources, and business logic used in the Enterprise Sales Performance Dashboard.

## Fact Table: `clean_sales_data`

| # | Field Name | Data Type | Source | Description | Business Logic / Notes |
|---|-----------|-----------|--------|-------------|----------------------|
| 1 | Order_ID | VARCHAR | System Generated | Unique identifier for each sales transaction | Format: `ORD-XXXXX` |
| 2 | Order_Date | DATE | CRM System | Date the order was placed | Range: 2022-01-01 to 2024-12-31 |
| 3 | Customer_ID | VARCHAR | CRM System | Unique customer identifier | Format: `CUST-XXXX` |
| 4 | Region | VARCHAR | CRM System | Sales region where deal originated | Values: Northeast, Southeast, Midwest, West, South |
| 5 | Product_Line | VARCHAR | Product Master | Product category of the sale | Values: Smart Locks, Access Control Systems, Door Hardware, Electronic Cylinders, Safety Devices |
| 6 | Channel | VARCHAR | CRM System | Sales channel used | Values: Direct Sales, Distributor, Online, OEM Partner |
| 7 | Customer_Segment | VARCHAR | CRM System | Customer classification | Values: Enterprise, SMB, Government, Residential |
| 8 | Sales_Rep | VARCHAR | HR / CRM | Name of assigned sales representative | 16 reps across 5 regions |
| 9 | Lead_Source | VARCHAR | Marketing | Origin of the sales lead | Values: Website, Referral, Trade Show, Cold Call, Partner, Inbound |
| 10 | Quantity | INT | Order System | Number of units in the order | Must be > 0 |
| 11 | Unit_Price | DECIMAL | Pricing Engine | Price per unit at time of sale | Varies by product line and year (growth factor applied) |
| 12 | Discount_Pct | DECIMAL | Sales Approval | Discount percentage applied | Range: 0% to 20% |
| 13 | Gross_Revenue | DECIMAL | Calculated | Total revenue before discount | `= Unit_Price * Quantity` |
| 14 | Discount_Amount | DECIMAL | Calculated | Dollar value of discount | `= Gross_Revenue * Discount_Pct` |
| 15 | Net_Revenue | DECIMAL | Calculated | Revenue after discount | `= Gross_Revenue - Discount_Amount` |
| 16 | COGS | DECIMAL | Finance | Cost of goods sold | Based on product-level margin targets |
| 17 | Profit | DECIMAL | Calculated | Net profit | `= Net_Revenue - COGS` |
| 18 | Profit_Margin | DECIMAL | Calculated | Profit as % of net revenue | `= (Profit / Net_Revenue) * 100` |
| 19 | Deal_Stage | VARCHAR | CRM System | Current deal status | Values: Won, Lost, Pending, Negotiation |
| 20 | Days_to_Close | INT | CRM System | Business days from lead to close | NULL for Pending/Negotiation deals |
| 21 | Fiscal_Year | VARCHAR | Derived | Fiscal year label | Format: `FY20XX` |
| 22 | Fiscal_Quarter | VARCHAR | Derived | Fiscal quarter label | Format: `Q1` through `Q4` |

## Calculated Columns (Added in Pipeline)

| Field Name | Data Type | Description | Formula |
|-----------|-----------|-------------|---------|
| Order_Month | VARCHAR | Year-Month period | `Order_Date` truncated to month |
| Order_Year | INT | Calendar year | Extracted from `Order_Date` |
| Order_Quarter | INT | Calendar quarter (1-4) | Extracted from `Order_Date` |
| Day_of_Week | VARCHAR | Day name | Extracted from `Order_Date` |
| Is_Won | INT | Binary win flag | `1` if Deal_Stage = 'Won', else `0` |
| Revenue_Per_Unit | DECIMAL | Average revenue per unit | `= Net_Revenue / Quantity` |

## Data Quality Rules

| Rule | Description | Validation |
|------|-------------|------------|
| DQ-001 | No null values in Order_ID, Order_Date, Region, Product_Line, Net_Revenue | Enforced in pipeline |
| DQ-002 | Net_Revenue must equal Gross_Revenue - Discount_Amount | Reconciled in pipeline |
| DQ-003 | Profit must equal Net_Revenue - COGS | Reconciled in pipeline |
| DQ-004 | Discount_Pct must be between 0 and 1 | Validated in pipeline |
| DQ-005 | Quantity must be greater than 0 | Validated in pipeline |
| DQ-006 | Order_Date must fall within 2022-2024 | Validated in pipeline |
