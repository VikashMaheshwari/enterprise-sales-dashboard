"""
Preview Visualizations
=======================
Generates static chart previews of the dashboard using matplotlib/seaborn.
These serve as documentation for the Power BI dashboard design.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# =============================================================================
# Setup
# =============================================================================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "clean_sales_data.csv")
VIS_DIR = os.path.join(BASE_DIR, "visuals")

# Style
plt.style.use("seaborn-v0_8-whitegrid")
COLORS = ["#2E86AB", "#A23B72", "#F18F01", "#C73E1D", "#3B1F2B"]
sns.set_palette(COLORS)


def load_data():
    df = pd.read_csv(DATA_PATH, parse_dates=["Order_Date"])
    return df


def plot_revenue_by_region(df):
    """Regional revenue breakdown."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Bar chart
    region_rev = df.groupby("Region")["Net_Revenue"].sum().sort_values(ascending=True)
    region_rev_millions = region_rev / 1e6
    
    bars = axes[0].barh(region_rev.index, region_rev_millions, color=COLORS[:len(region_rev)])
    axes[0].set_xlabel("Net Revenue ($ Millions)")
    axes[0].set_title("Revenue by Region", fontsize=14, fontweight="bold")
    for bar, val in zip(bars, region_rev_millions):
        axes[0].text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2, 
                     f"${val:.1f}M", va="center", fontsize=10)
    
    # Pie chart
    axes[1].pie(region_rev, labels=region_rev.index, autopct="%1.1f%%",
                colors=COLORS[:len(region_rev)], startangle=90)
    axes[1].set_title("Revenue Distribution", fontsize=14, fontweight="bold")
    
    plt.tight_layout()
    plt.savefig(os.path.join(VIS_DIR, "revenue_by_region.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: revenue_by_region.png")


def plot_monthly_trend(df):
    """Monthly revenue trend with YoY comparison."""
    fig, ax = plt.subplots(figsize=(14, 6))
    
    monthly = df.groupby([df["Order_Date"].dt.to_period("M"), "Order_Year"]).agg(
        Revenue=("Net_Revenue", "sum"),
        Deals=("Order_ID", "count"),
    ).reset_index()
    
    # Plot by year
    for year in sorted(df["Order_Year"].unique()):
        year_data = df[df["Order_Year"] == year].copy()
        year_monthly = year_data.groupby(year_data["Order_Date"].dt.month)["Net_Revenue"].sum() / 1e6
        ax.plot(year_monthly.index, year_monthly.values, marker="o", linewidth=2, 
                label=f"FY{year}", markersize=6)
    
    ax.set_xlabel("Month", fontsize=12)
    ax.set_ylabel("Revenue ($ Millions)", fontsize=12)
    ax.set_title("Monthly Revenue Trend - Year over Year", fontsize=14, fontweight="bold")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(os.path.join(VIS_DIR, "monthly_revenue_trend.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: monthly_revenue_trend.png")


def plot_product_performance(df):
    """Product line performance comparison."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    product_stats = df.groupby("Product_Line").agg(
        Revenue=("Net_Revenue", "sum"),
        Profit=("Profit", "sum"),
        Avg_Margin=("Profit_Margin", "mean"),
        Deals=("Order_ID", "count"),
    ).sort_values("Revenue", ascending=False)
    
    # Revenue vs Profit
    x = np.arange(len(product_stats))
    width = 0.35
    axes[0].bar(x - width/2, product_stats["Revenue"] / 1e6, width, label="Revenue", color=COLORS[0])
    axes[0].bar(x + width/2, product_stats["Profit"] / 1e6, width, label="Profit", color=COLORS[1])
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(product_stats.index, rotation=30, ha="right")
    axes[0].set_ylabel("$ Millions")
    axes[0].set_title("Revenue vs Profit by Product", fontsize=14, fontweight="bold")
    axes[0].legend()
    
    # Margin comparison
    bars = axes[1].bar(product_stats.index, product_stats["Avg_Margin"], color=COLORS[2])
    axes[1].set_ylabel("Avg Profit Margin (%)")
    axes[1].set_title("Profit Margin by Product", fontsize=14, fontweight="bold")
    axes[1].set_xticklabels(product_stats.index, rotation=30, ha="right")
    for bar, val in zip(bars, product_stats["Avg_Margin"]):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                     f"{val:.1f}%", ha="center", fontsize=10)
    
    plt.tight_layout()
    plt.savefig(os.path.join(VIS_DIR, "product_performance.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: product_performance.png")


def plot_kpi_dashboard(df):
    """KPI summary dashboard."""
    won = df[df["Deal_Stage"] == "Won"]
    
    kpis = {
        "Total Revenue": f"${df['Net_Revenue'].sum() / 1e6:.1f}M",
        "Total Profit": f"${df['Profit'].sum() / 1e6:.1f}M",
        "Win Rate": f"{len(won) / len(df) * 100:.1f}%",
        "Avg Deal Size": f"${won['Net_Revenue'].mean():,.0f}",
        "Avg Days to Close": f"{won['Days_to_Close'].mean():.0f}",
        "Total Deals": f"{len(df):,}",
    }
    
    fig, axes = plt.subplots(2, 3, figsize=(14, 6))
    fig.suptitle("Key Performance Indicators", fontsize=16, fontweight="bold", y=1.02)
    
    for ax, (title, value) in zip(axes.flat, kpis.items()):
        ax.text(0.5, 0.6, value, fontsize=28, fontweight="bold", ha="center", va="center",
                color=COLORS[0], transform=ax.transAxes)
        ax.text(0.5, 0.2, title, fontsize=12, ha="center", va="center",
                color="#555555", transform=ax.transAxes)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        ax.patch.set_facecolor("#f8f9fa")
        ax.patch.set_edgecolor("#dee2e6")
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_edgecolor("#dee2e6")
    
    plt.tight_layout()
    plt.savefig(os.path.join(VIS_DIR, "kpi_dashboard.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: kpi_dashboard.png")


def plot_conversion_funnel(df):
    """Sales funnel / deal stage analysis."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Deal stage distribution
    stage_counts = df["Deal_Stage"].value_counts()
    axes[0].barh(stage_counts.index, stage_counts.values, color=COLORS[:len(stage_counts)])
    axes[0].set_xlabel("Number of Deals")
    axes[0].set_title("Deal Distribution by Stage", fontsize=14, fontweight="bold")
    for i, (count, stage) in enumerate(zip(stage_counts.values, stage_counts.index)):
        axes[0].text(count + 20, i, str(count), va="center", fontsize=11)
    
    # Channel performance
    channel_win = df[df["Deal_Stage"] == "Won"].groupby("Channel")["Net_Revenue"].sum().sort_values()
    channel_win_m = channel_win / 1e6
    axes[1].barh(channel_win.index, channel_win_m, color=COLORS[1])
    axes[1].set_xlabel("Revenue ($ Millions)")
    axes[1].set_title("Won Revenue by Channel", fontsize=14, fontweight="bold")
    
    plt.tight_layout()
    plt.savefig(os.path.join(VIS_DIR, "conversion_analysis.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: conversion_analysis.png")


def main():
    print("Generating dashboard preview visualizations...")
    print("=" * 50)
    
    df = load_data()
    
    plot_kpi_dashboard(df)
    plot_revenue_by_region(df)
    plot_monthly_trend(df)
    plot_product_performance(df)
    plot_conversion_funnel(df)
    
    print("=" * 50)
    print(f"All visualizations saved to: {VIS_DIR}")


if __name__ == "__main__":
    main()
