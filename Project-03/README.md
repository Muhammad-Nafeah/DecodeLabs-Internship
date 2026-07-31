# Project 3: SQL Data Analysis

## Goal
Use SQL queries to extract insights from the dataset — filtering, grouping, and aggregating raw data into actionable business intelligence.

## Dataset
`Customer_Order_Dataset.xlsx` loaded into a local SQLite database (`customer_order.db`, table name `orders`)

## Tools Used
- Python
- pandas
- sqlite3

## Steps Performed
1. **Setup** — loaded the Excel dataset with pandas, created a SQLite database connection, and pushed the DataFrame into it as a table (`orders`) using `df.to_sql()`.
2. **SELECT + WHERE** — filtered orders where `OrderStatus = 'Cancelled'` (250 rows returned, ~21% of all orders).
3. **GROUP BY + Aggregations** — grouped orders by `OrderStatus`, calculating:
   - `COUNT(*)` — number of orders per status
   - `SUM(TotalPrice)` — total revenue per status
   - `AVG(TotalPrice)` — average order value per status
4. **ORDER BY** — sorted results by total revenue, descending.
5. **HAVING (stretch goal)** — filtered grouped results to only show statuses with total revenue above a threshold (e.g., > Rs 100,000 and > Rs 250,000).
6. **Percentage Contribution (stretch goal)** — used a subquery to calculate what percentage of total revenue each order status contributes.

## Key Findings
- 250 orders (~21%) are Cancelled — the single largest status group.
- Cancelled orders generate the highest total revenue (Rs 2,76,396) and the highest average order value among all statuses.
- Revenue is spread fairly evenly across statuses: Cancelled (21.85%), Pending (20.27%), Shipped (19.46%), Returned (19.24%), Delivered (19.18%).
- All 5 order statuses pass the Rs 100,000 revenue threshold, meaning none are negligible contributors.

## How to Run
```bash
python sql_analysis.py
```

Requires the dataset file `Customer_Order_Dataset.xlsx` in the same directory (or update the path in the script).