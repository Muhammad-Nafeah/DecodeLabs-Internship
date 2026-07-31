# Project 2: Exploratory Data Analysis (EDA)

## Goal
Analyze the cleaned dataset to understand patterns, trends, and distributions using descriptive statistics.

## Dataset
`Cleaned_Customer_Order_Dataset.xlsx` (output of Project 1)

## Tools Used
- Python
- pandas

## Steps Performed
1. **Basic Statistics** — calculated mean, median, and count for `Quantity`, `UnitPrice`, `ItemsInCart`, and `TotalPrice`.
2. **Trend Analysis**
   - Average `TotalPrice` grouped by `Product`.
   - Average `TotalPrice` grouped by `OrderStatus`.
   - Average `TotalPrice` grouped by `Year` (extracted from `Date`) to observe year-over-year trends.
3. **Outlier Detection** — used the IQR (Interquartile Range) method on `TotalPrice`:
   - Q1 = 410.52, Q3 = 1578.475, IQR = 1167.955
   - Upper bound = 3330.41 (lower bound was negative and not applicable, since prices can't be below 0)
   - Filtered all orders above the upper bound to identify outliers.
4. **Summary of Observations** — written interpretation of all findings.

## Key Findings
- A typical order has ~3 items, a unit price around Rs 364, and a total value around Rs 824. The mean (Rs 1053.97) is higher than the median (Rs 823.62), hinting at outliers pulling the average up.
- Laptop has the highest average order value; Phone has the lowest.
- Cancelled orders have the highest average order value; Returned orders have the lowest.
- Average order value has gradually declined year-over-year: Rs 1083.61 (2023) → Rs 1046.27 (2024) → Rs 1003.82 (2025).
- 8 orders (0.67%) were flagged as outliers, all above Rs 3330. Every single outlier had the maximum Quantity (5) combined with a near-maximum UnitPrice (Rs 660–700) — showing outliers stem from bulk purchases of premium-priced items, not a specific product or order status.

## How to Run
```bash
python eda.py
```