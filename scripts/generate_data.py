"""
Enterprise Sales Data Generator
================================
Generates a realistic synthetic sales dataset for Power BI dashboard development.
Simulates 5,000+ transactions across multiple regions, products, and sales reps.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)

# =============================================================================
# Configuration
# =============================================================================
NUM_RECORDS = 5500
START_DATE = datetime(2022, 1, 1)
END_DATE = datetime(2024, 12, 31)

REGIONS = {
    "Northeast": {"weight": 0.25, "avg_deal": 8500, "conversion_boost": 1.1},
    "Southeast": {"weight": 0.20, "avg_deal": 7200, "conversion_boost": 0.95},
    "Midwest": {"weight": 0.20, "avg_deal": 6800, "conversion_boost": 1.0},
    "West": {"weight": 0.25, "avg_deal": 9200, "conversion_boost": 1.05},
    "South": {"weight": 0.10, "avg_deal": 6000, "conversion_boost": 0.90},
}

PRODUCT_LINES = {
    "Smart Locks": {"base_price": 450, "margin": 0.42, "growth_rate": 1.15},
    "Access Control Systems": {"base_price": 2800, "margin": 0.38, "growth_rate": 1.08},
    "Door Hardware": {"base_price": 180, "margin": 0.55, "growth_rate": 1.02},
    "Electronic Cylinders": {"base_price": 620, "margin": 0.40, "growth_rate": 1.10},
    "Safety Devices": {"base_price": 340, "margin": 0.48, "growth_rate": 1.05},
}

CHANNELS = ["Direct Sales", "Distributor", "Online", "OEM Partner"]
CUSTOMER_SEGMENTS = ["Enterprise", "SMB", "Government", "Residential"]

SALES_REPS = [
    "Sarah Chen", "Michael Torres", "Emily Johnson", "David Kim",
    "Rachel Adams", "James Wilson", "Maria Garcia", "Robert Lee",
    "Lisa Brown", "Kevin Martinez", "Amanda White", "Chris Davis",
    "Jennifer Taylor", "Mark Anderson", "Nicole Thomas", "Brian Jackson",
]

DEAL_STAGES = ["Won", "Lost", "Pending", "Negotiation"]
STAGE_WEIGHTS = [0.45, 0.25, 0.15, 0.15]

# =============================================================================
# Data Generation
# =============================================================================

def generate_date(start, end):
    """Generate a random date with seasonal patterns."""
    delta = (end - start).days
    random_days = np.random.randint(0, delta)
    date = start + timedelta(days=random_days)
    
    # Add seasonality - Q4 has more sales
    if date.month in [10, 11, 12]:
        if np.random.random() < 0.3:  # 30% chance to keep Q4 date
            return date
        else:
            return generate_date(start, end)  # Regenerate
    return date


def generate_sales_data(n_records):
    """Generate the complete sales dataset."""
    records = []
    
    for i in range(n_records):
        # Region selection (weighted)
        region = np.random.choice(
            list(REGIONS.keys()),
            p=[r["weight"] for r in REGIONS.values()]
        )
        region_config = REGIONS[region]
        
        # Product selection
        product = np.random.choice(list(PRODUCT_LINES.keys()))
        product_config = PRODUCT_LINES[product]
        
        # Date with seasonal variation
        order_date = generate_date(START_DATE, END_DATE)
        
        # Year-over-year growth effect
        years_from_start = (order_date - START_DATE).days / 365
        growth_multiplier = product_config["growth_rate"] ** years_from_start
        
        # Quantity (varies by product type)
        if product in ["Door Hardware", "Safety Devices"]:
            quantity = np.random.randint(5, 100)
        elif product in ["Smart Locks", "Electronic Cylinders"]:
            quantity = np.random.randint(2, 40)
        else:
            quantity = np.random.randint(1, 15)
        
        # Price with some variation
        unit_price = round(
            product_config["base_price"] * growth_multiplier * np.random.uniform(0.85, 1.15), 2
        )
        
        # Discount
        discount_pct = np.random.choice(
            [0, 0, 0, 0.05, 0.10, 0.15, 0.20],
            p=[0.40, 0.15, 0.10, 0.15, 0.10, 0.05, 0.05]
        )
        
        # Calculate revenue
        gross_revenue = round(unit_price * quantity, 2)
        discount_amount = round(gross_revenue * discount_pct, 2)
        net_revenue = round(gross_revenue - discount_amount, 2)
        cost = round(net_revenue * (1 - product_config["margin"]), 2)
        profit = round(net_revenue - cost, 2)
        
        # Deal stage
        stage = np.random.choice(DEAL_STAGES, p=STAGE_WEIGHTS)
        
        # Channel and segment
        channel = np.random.choice(CHANNELS)
        segment = np.random.choice(CUSTOMER_SEGMENTS)
        
        # Sales rep (region-based assignment)
        region_idx = list(REGIONS.keys()).index(region)
        rep_pool = SALES_REPS[region_idx * 3: region_idx * 3 + 4]
        if not rep_pool:
            rep_pool = SALES_REPS[-4:]
        sales_rep = np.random.choice(rep_pool)
        
        # Customer ID
        customer_id = f"CUST-{np.random.randint(1000, 5000):04d}"
        
        # Days to close
        if stage == "Won":
            days_to_close = np.random.randint(7, 120)
        elif stage == "Lost":
            days_to_close = np.random.randint(14, 90)
        else:
            days_to_close = None
        
        # Lead source
        lead_source = np.random.choice(
            ["Website", "Referral", "Trade Show", "Cold Call", "Partner", "Inbound"],
            p=[0.25, 0.20, 0.15, 0.15, 0.15, 0.10]
        )
        
        # Introduce some intentional data quality issues (for cleaning exercise)
        if np.random.random() < 0.02:  # 2% missing values
            unit_price = None
        if np.random.random() < 0.015:  # 1.5% missing region
            region = None
        if np.random.random() < 0.01:  # 1% duplicate-like entries
            customer_id = f"CUST-{np.random.choice([1001, 1002, 1003]):04d}"
        
        records.append({
            "Order_ID": f"ORD-{10000 + i}",
            "Order_Date": order_date.strftime("%Y-%m-%d"),
            "Customer_ID": customer_id,
            "Region": region,
            "Product_Line": product,
            "Channel": channel,
            "Customer_Segment": segment,
            "Sales_Rep": sales_rep,
            "Lead_Source": lead_source,
            "Quantity": quantity,
            "Unit_Price": unit_price,
            "Discount_Pct": discount_pct,
            "Gross_Revenue": gross_revenue if unit_price else None,
            "Discount_Amount": discount_amount if unit_price else None,
            "Net_Revenue": net_revenue if unit_price else None,
            "COGS": cost if unit_price else None,
            "Profit": profit if unit_price else None,
            "Profit_Margin": round(product_config["margin"] * 100, 1) if unit_price else None,
            "Deal_Stage": stage,
            "Days_to_Close": days_to_close,
            "Fiscal_Year": f"FY{order_date.year}",
            "Fiscal_Quarter": f"Q{(order_date.month - 1) // 3 + 1}",
        })
    
    return pd.DataFrame(records)


if __name__ == "__main__":
    print("Generating enterprise sales dataset...")
    df = generate_sales_data(NUM_RECORDS)
    
    # Save raw data
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    raw_path = os.path.join(output_dir, "raw_sales_data.csv")
    df.to_csv(raw_path, index=False)
    
    print(f"Generated {len(df)} records")
    print(f"Date range: {df['Order_Date'].min()} to {df['Order_Date'].max()}")
    print(f"Regions: {df['Region'].nunique()} unique")
    print(f"Products: {df['Product_Line'].nunique()} unique")
    print(f"Null values introduced: {df.isnull().sum().sum()} total")
    print(f"Saved to: {raw_path}")
