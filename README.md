# Enterprise Sales Performance Dashboard

An end-to-end data analytics project featuring a **Power BI dashboard** built on a custom Python data pipeline. Includes data generation, cleaning & validation, data documentation, DAX measures, and interactive visualizations tracking **15+ KPIs** across **5,500+ sales records**.

## Dashboard Preview

### KPI Overview
![KPI Dashboard](visuals/kpi_dashboard.png)

### Revenue by Region
![Revenue by Region](visuals/revenue_by_region.png)

### Monthly Revenue Trend (YoY)
![Monthly Trend](visuals/monthly_revenue_trend.png)

### Product Performance
![Product Performance](visuals/product_performance.png)

### Sales Conversion Analysis
![Conversion Analysis](visuals/conversion_analysis.png)

---

## Project Structure

```
enterprise-sales-dashboard/
|-- data/
|   |-- raw_sales_data.csv          # Raw generated dataset (5,500 records)
|   |-- clean_sales_data.csv        # Cleaned & validated dataset
|-- scripts/
|   |-- generate_data.py            # Synthetic data generator
|   |-- clean_and_validate.py       # Data cleaning & validation pipeline
|   |-- create_visualizations.py    # Chart previews (matplotlib/seaborn)
|-- docs/
|   |-- data_dictionary.md          # Field definitions, types, business logic
|   |-- dax_measures.md             # 20+ DAX measures for Power BI
|   |-- powerbi_setup_guide.md      # Step-by-step dashboard setup
|   |-- data_quality_report.json    # Automated quality audit results
|-- visuals/
|   |-- kpi_dashboard.png
|   |-- revenue_by_region.png
|   |-- monthly_revenue_trend.png
|   |-- product_performance.png
|   |-- conversion_analysis.png
|-- requirements.txt
|-- .gitignore
|-- README.md
```

---

## Key Features

### Data Pipeline
- **Data Generation**: 5,500 synthetic sales records with realistic seasonal patterns, regional distribution, and intentional data quality issues
- **Data Cleaning**: Automated pipeline handling missing values (median/mode imputation), derived field recalculation, and source-to-report reconciliation
- **Data Validation**: 6 business rule validations ensuring data integrity (revenue calculations, date ranges, referential integrity)
- **Data Quality Report**: JSON audit report documenting all issues found and resolved

### Power BI Dashboard (4 Pages)
| Page | Purpose | Key Visuals |
|------|---------|-------------|
| Executive Summary | High-level KPIs and trends | KPI cards, revenue trend line, regional donut |
| Regional Deep Dive | Geographic performance analysis | Map, stacked bars, sales rep leaderboard |
| Product Performance | Product line comparison | Revenue vs profit bars, margin gauges, treemap |
| Sales Pipeline | Conversion and funnel analysis | Funnel chart, win rate by channel, scatter plot |

### DAX Measures (20+)
- **Revenue**: Total, YoY Growth, MTD, QTD, Rolling 3-Month Avg
- **Profitability**: Profit, Margin %, Discount Rate
- **Sales Performance**: Win Rate, Avg Deal Size, Days to Close, Channel Conversion
- **Dynamic**: Period Comparison, Conditional Formatting, Trend Direction

### Documentation
- **Data Dictionary**: 22 fields documented with types, sources, and business logic
- **Data Quality Rules**: 6 validation rules with automated enforcement
- **Power BI Setup Guide**: Step-by-step dashboard creation instructions

---

## KPIs Tracked

| KPI | Description |
|-----|-------------|
| Total Revenue | Sum of net revenue across all deals |
| Revenue YoY Growth | Year-over-year revenue comparison |
| Total Profit | Net revenue minus cost of goods sold |
| Profit Margin % | Profit as percentage of revenue |
| Win Rate | Percentage of deals in "Won" stage |
| Avg Deal Size | Mean net revenue for won deals |
| Avg Days to Close | Mean business days to close won deals |
| Discount Rate | Total discounts as percentage of gross revenue |
| Revenue by Region | Net revenue split by geographic region |
| Revenue by Product | Net revenue split by product line |
| Channel Performance | Win rate and revenue by sales channel |
| Pipeline Value | Total value of pending/negotiation deals |
| Deals by Stage | Distribution across Won/Lost/Pending/Negotiation |
| Sales Rep Performance | Revenue and deal count by representative |
| Revenue per Unit | Average revenue per unit sold |

---

## Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/VikashMaheshwari/enterprise-sales-dashboard.git
cd enterprise-sales-dashboard
pip install -r requirements.txt
```

### 2. Generate Data
```bash
python scripts/generate_data.py
```

### 3. Clean & Validate
```bash
python scripts/clean_and_validate.py
```

### 4. Generate Visualizations
```bash
python scripts/create_visualizations.py
```

### 5. Open in Power BI
Follow the [Power BI Setup Guide](docs/powerbi_setup_guide.md) to import `data/clean_sales_data.csv` and build the dashboard.

---

## Tech Stack

| Technology | Usage |
|-----------|-------|
| **Python** | Data generation, cleaning, validation |
| **Pandas / NumPy** | Data wrangling and analysis |
| **Matplotlib / Seaborn** | Preview visualizations |
| **Power BI** | Interactive dashboard |
| **DAX** | Calculated measures and KPIs |
| **SQL** | Data modeling concepts |

---

## Author

**Vikash Kumar Maheshwari**
- M.Eng Computer Science, University of Connecticut
- [LinkedIn](https://linkedin.com/in/vikashmaheshwari) | [GitHub](https://github.com/VikashMaheshwari)
