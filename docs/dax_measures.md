# DAX Measures Reference

This document provides all DAX measures implemented in the Power BI dashboard, organized by KPI category.

---

## Revenue Metrics

### Total Revenue
```dax
Total Revenue = SUM(Sales[Net_Revenue])
```

### Total Gross Revenue
```dax
Total Gross Revenue = SUM(Sales[Gross_Revenue])
```

### Revenue YoY Growth
```dax
Revenue YoY Growth = 
VAR CurrentYearRevenue = [Total Revenue]
VAR PriorYearRevenue = 
    CALCULATE(
        [Total Revenue],
        DATEADD(Sales[Order_Date], -1, YEAR)
    )
RETURN
    DIVIDE(CurrentYearRevenue - PriorYearRevenue, PriorYearRevenue, 0)
```

### Revenue MTD
```dax
Revenue MTD = 
TOTALMTD(
    [Total Revenue],
    Sales[Order_Date]
)
```

### Revenue QTD
```dax
Revenue QTD = 
TOTALQTD(
    [Total Revenue],
    Sales[Order_Date]
)
```

### Revenue Rolling 3-Month Avg
```dax
Revenue 3M Avg = 
AVERAGEX(
    DATESINPERIOD(Sales[Order_Date], LASTDATE(Sales[Order_Date]), -3, MONTH),
    [Total Revenue]
)
```

---

## Profitability Metrics

### Total Profit
```dax
Total Profit = SUM(Sales[Profit])
```

### Profit Margin %
```dax
Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)
```

### Total Discount Given
```dax
Total Discount = SUM(Sales[Discount_Amount])
```

### Discount Rate
```dax
Discount Rate = DIVIDE([Total Discount], [Total Gross Revenue], 0)
```

---

## Sales Performance Metrics

### Total Deals
```dax
Total Deals = COUNTROWS(Sales)
```

### Won Deals
```dax
Won Deals = CALCULATE(COUNTROWS(Sales), Sales[Deal_Stage] = "Won")
```

### Win Rate
```dax
Win Rate = DIVIDE([Won Deals], [Total Deals], 0)
```

### Average Deal Size
```dax
Avg Deal Size = 
CALCULATE(
    AVERAGE(Sales[Net_Revenue]),
    Sales[Deal_Stage] = "Won"
)
```

### Average Days to Close
```dax
Avg Days to Close = 
CALCULATE(
    AVERAGE(Sales[Days_to_Close]),
    Sales[Deal_Stage] = "Won"
)
```

### Conversion by Channel
```dax
Channel Win Rate = 
VAR ChannelWins = CALCULATE(COUNTROWS(Sales), Sales[Deal_Stage] = "Won")
VAR ChannelTotal = COUNTROWS(Sales)
RETURN DIVIDE(ChannelWins, ChannelTotal, 0)
```

---

## Regional Metrics

### Revenue by Region
```dax
Region Revenue Share = 
DIVIDE(
    [Total Revenue],
    CALCULATE([Total Revenue], ALL(Sales[Region])),
    0
)
```

### Top Region
```dax
Top Region = 
FIRSTNONBLANK(
    TOPN(1, VALUES(Sales[Region]), [Total Revenue], DESC),
    1
)
```

---

## Dynamic Filtering Measures

### Selected Region Revenue
```dax
Selected Region Revenue = 
IF(
    ISFILTERED(Sales[Region]),
    [Total Revenue],
    BLANK()
)
```

### Period Comparison Label
```dax
Period Label = 
VAR SelectedYear = SELECTEDVALUE(Sales[Order_Year])
RETURN "FY" & SelectedYear & " vs FY" & (SelectedYear - 1)
```

---

## Conditional Formatting Measures

### Margin Status
```dax
Margin Status = 
SWITCH(
    TRUE(),
    [Profit Margin %] >= 0.45, "High",
    [Profit Margin %] >= 0.35, "Medium",
    "Low"
)
```

### Revenue Trend Direction
```dax
Revenue Trend = 
IF([Revenue YoY Growth] > 0, "Up", "Down")
```
