"""
Data Cleaning & Validation Pipeline
=====================================
Cleans the raw sales data by handling missing values, validating data types,
reconciling source-to-report outputs, and producing a clean dataset for Power BI.
Generates a data quality report documenting all issues found and resolved.
"""

import pandas as pd
import numpy as np
import os
import json
from datetime import datetime

# =============================================================================
# Paths
# =============================================================================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_PATH = os.path.join(BASE_DIR, "data", "raw_sales_data.csv")
CLEAN_PATH = os.path.join(BASE_DIR, "data", "clean_sales_data.csv")
REPORT_PATH = os.path.join(BASE_DIR, "docs", "data_quality_report.json")


def load_data():
    """Load raw sales data."""
    df = pd.read_csv(RAW_PATH, parse_dates=["Order_Date"])
    print(f"Loaded {len(df)} records from raw data")
    return df


def audit_data_quality(df):
    """Perform initial data quality audit."""
    report = {
        "audit_timestamp": datetime.now().isoformat(),
        "total_records": len(df),
        "total_columns": len(df.columns),
        "issues_found": [],
        "issues_resolved": [],
    }
    
    # Check nulls
    null_counts = df.isnull().sum()
    for col in null_counts[null_counts > 0].index:
        report["issues_found"].append({
            "type": "missing_values",
            "column": col,
            "count": int(null_counts[col]),
            "percentage": round(null_counts[col] / len(df) * 100, 2),
        })
    
    # Check duplicates
    dup_count = df.duplicated(subset=["Order_ID"]).sum()
    if dup_count > 0:
        report["issues_found"].append({
            "type": "duplicate_order_ids",
            "count": int(dup_count),
        })
    
    # Check negative values
    numeric_cols = ["Quantity", "Unit_Price", "Net_Revenue", "Profit"]
    for col in numeric_cols:
        neg_count = (df[col] < 0).sum() if col in df.columns else 0
        if neg_count > 0:
            report["issues_found"].append({
                "type": "negative_values",
                "column": col,
                "count": int(neg_count),
            })
    
    # Check date range validity
    if df["Order_Date"].min() < pd.Timestamp("2022-01-01"):
        report["issues_found"].append({
            "type": "date_out_of_range",
            "detail": f"Dates before 2022 found: {df['Order_Date'].min()}",
        })
    
    print(f"Data Quality Audit: {len(report['issues_found'])} issues found")
    return report


def clean_missing_values(df, report):
    """Handle missing values with appropriate strategies."""
    initial_nulls = df.isnull().sum().sum()
    
    # Region: fill with mode of the region for that product line
    if df["Region"].isnull().any():
        region_mode = df["Region"].mode()[0]
        count = df["Region"].isnull().sum()
        df["Region"].fillna(region_mode, inplace=True)
        report["issues_resolved"].append({
            "action": "filled_missing_regions",
            "method": f"mode imputation ({region_mode})",
            "count": int(count),
        })
    
    # Unit_Price: fill with median price for that product line
    if df["Unit_Price"].isnull().any():
        count = df["Unit_Price"].isnull().sum()
        df["Unit_Price"] = df.groupby("Product_Line")["Unit_Price"].transform(
            lambda x: x.fillna(x.median())
        )
        report["issues_resolved"].append({
            "action": "filled_missing_unit_prices",
            "method": "median imputation by product line",
            "count": int(count),
        })
    
    # Recalculate derived fields where Unit_Price was missing
    mask = df["Gross_Revenue"].isnull()
    if mask.any():
        df.loc[mask, "Gross_Revenue"] = (df.loc[mask, "Unit_Price"] * df.loc[mask, "Quantity"]).round(2)
        df.loc[mask, "Discount_Amount"] = (df.loc[mask, "Gross_Revenue"] * df.loc[mask, "Discount_Pct"]).round(2)
        df.loc[mask, "Net_Revenue"] = (df.loc[mask, "Gross_Revenue"] - df.loc[mask, "Discount_Amount"]).round(2)
        
        # Estimate COGS and Profit using avg margin by product
        avg_margins = df.dropna(subset=["Profit_Margin"]).groupby("Product_Line")["Profit_Margin"].mean() / 100
        for idx in df[mask].index:
            product = df.loc[idx, "Product_Line"]
            margin = avg_margins.get(product, 0.40)
            df.loc[idx, "COGS"] = round(df.loc[idx, "Net_Revenue"] * (1 - margin), 2)
            df.loc[idx, "Profit"] = round(df.loc[idx, "Net_Revenue"] - df.loc[idx, "COGS"], 2)
            df.loc[idx, "Profit_Margin"] = round(margin * 100, 1)
        
        report["issues_resolved"].append({
            "action": "recalculated_derived_fields",
            "fields": ["Gross_Revenue", "Discount_Amount", "Net_Revenue", "COGS", "Profit"],
            "count": int(mask.sum()),
        })
    
    # Days_to_Close: fill with median for that deal stage
    if df["Days_to_Close"].isnull().any():
        count = df["Days_to_Close"].isnull().sum()
        df["Days_to_Close"] = df.groupby("Deal_Stage")["Days_to_Close"].transform(
            lambda x: x.fillna(x.median())
        )
        report["issues_resolved"].append({
            "action": "filled_missing_days_to_close",
            "method": "median imputation by deal stage",
            "count": int(count),
        })
    
    final_nulls = df.isnull().sum().sum()
    print(f"Missing values: {initial_nulls} -> {final_nulls}")
    return df, report


def validate_data(df, report):
    """Validate data integrity and business rules."""
    validations = []
    
    # 1. Net Revenue = Gross Revenue - Discount Amount
    revenue_check = (
        abs(df["Net_Revenue"] - (df["Gross_Revenue"] - df["Discount_Amount"])) < 0.01
    ).all()
    validations.append({
        "rule": "Net_Revenue = Gross_Revenue - Discount_Amount",
        "passed": bool(revenue_check),
    })
    
    # 2. Profit = Net Revenue - COGS
    profit_check = (
        abs(df["Profit"] - (df["Net_Revenue"] - df["COGS"])) < 0.01
    ).all()
    validations.append({
        "rule": "Profit = Net_Revenue - COGS",
        "passed": bool(profit_check),
    })
    
    # 3. Discount % between 0 and 1
    discount_check = ((df["Discount_Pct"] >= 0) & (df["Discount_Pct"] <= 1)).all()
    validations.append({
        "rule": "Discount_Pct between 0 and 1",
        "passed": bool(discount_check),
    })
    
    # 4. Quantity > 0
    qty_check = (df["Quantity"] > 0).all()
    validations.append({
        "rule": "Quantity > 0",
        "passed": bool(qty_check),
    })
    
    # 5. Date range validity
    date_check = (
        (df["Order_Date"] >= "2022-01-01") & (df["Order_Date"] <= "2024-12-31")
    ).all()
    validations.append({
        "rule": "Order_Date within 2022-2024",
        "passed": bool(date_check),
    })
    
    # 6. No null values remain in critical fields
    critical_cols = ["Order_ID", "Order_Date", "Region", "Product_Line", "Net_Revenue"]
    null_check = df[critical_cols].isnull().sum().sum() == 0
    validations.append({
        "rule": "No nulls in critical fields",
        "passed": bool(null_check),
    })
    
    report["validations"] = validations
    passed = sum(1 for v in validations if v["passed"])
    print(f"Validation: {passed}/{len(validations)} rules passed")
    return df, report


def add_calculated_columns(df):
    """Add columns useful for Power BI analysis."""
    df["Order_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    df["Order_Year"] = df["Order_Date"].dt.year
    df["Order_Quarter"] = df["Order_Date"].dt.quarter
    df["Day_of_Week"] = df["Order_Date"].dt.day_name()
    df["Is_Won"] = (df["Deal_Stage"] == "Won").astype(int)
    df["Revenue_Per_Unit"] = (df["Net_Revenue"] / df["Quantity"]).round(2)
    
    # YoY comparison flag
    df["Prior_Year_Date"] = df["Order_Date"] - pd.DateOffset(years=1)
    
    print("Added calculated columns for Power BI")
    return df


def generate_summary_stats(df, report):
    """Generate summary statistics for the report."""
    won_deals = df[df["Deal_Stage"] == "Won"]
    
    report["summary_statistics"] = {
        "total_records_cleaned": len(df),
        "date_range": f"{df['Order_Date'].min().date()} to {df['Order_Date'].max().date()}",
        "total_gross_revenue": round(df["Gross_Revenue"].sum(), 2),
        "total_net_revenue": round(df["Net_Revenue"].sum(), 2),
        "total_profit": round(df["Profit"].sum(), 2),
        "avg_deal_size": round(won_deals["Net_Revenue"].mean(), 2),
        "win_rate": round(len(won_deals) / len(df) * 100, 2),
        "avg_days_to_close": round(won_deals["Days_to_Close"].mean(), 1),
        "top_region_by_revenue": df.groupby("Region")["Net_Revenue"].sum().idxmax(),
        "top_product_by_revenue": df.groupby("Product_Line")["Net_Revenue"].sum().idxmax(),
        "records_by_year": df.groupby("Order_Year")["Order_ID"].count().to_dict(),
    }
    
    # Convert numpy types for JSON serialization
    stats = report["summary_statistics"]
    for k, v in stats.items():
        if isinstance(v, dict):
            stats[k] = {str(kk): int(vv) for kk, vv in v.items()}
    
    return report


def main():
    print("=" * 60)
    print("Enterprise Sales Data - Cleaning & Validation Pipeline")
    print("=" * 60)
    
    # Load
    df = load_data()
    
    # Audit
    report = audit_data_quality(df)
    
    # Clean
    df, report = clean_missing_values(df, report)
    
    # Validate
    df, report = validate_data(df, report)
    
    # Enrich
    df = add_calculated_columns(df)
    
    # Summary
    report = generate_summary_stats(df, report)
    
    # Save cleaned data
    df.to_csv(CLEAN_PATH, index=False)
    print(f"\nCleaned data saved to: {CLEAN_PATH}")
    
    # Save quality report
    with open(REPORT_PATH, "w") as f:
        json.dump(report, f, indent=2, default=str)
    print(f"Quality report saved to: {REPORT_PATH}")
    
    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    stats = report["summary_statistics"]
    print(f"Total Records: {stats['total_records_cleaned']}")
    print(f"Total Net Revenue: ${stats['total_net_revenue']:,.2f}")
    print(f"Total Profit: ${stats['total_profit']:,.2f}")
    print(f"Win Rate: {stats['win_rate']}%")
    print(f"Avg Deal Size: ${stats['avg_deal_size']:,.2f}")
    print(f"Top Region: {stats['top_region_by_revenue']}")
    print(f"Top Product: {stats['top_product_by_revenue']}")


if __name__ == "__main__":
    main()
