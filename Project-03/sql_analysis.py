import pandas as pd
import sqlite3


df = pd.read_excel("D:/DecodeLabs-Internship/Project-03/dataset/Customer_Order_Dataset.xlsx")

conn = sqlite3.connect("D:/DecodeLabs-Internship/Project-03/database/customer_order.db")

df.to_sql("orders",conn,if_exists="replace",index=False)


#"Show me all orders where the OrderStatus is 'Cancelled'."
query_1 = pd.read_sql("""
    SELECT OrderID, CustomerID, OrderStatus, Date, Product, Quantity 
    FROM orders 
    WHERE OrderStatus = 'Cancelled' 
""",conn)
print(query_1)

#"For each OrderStatus (Cancelled, Delivered, Shipped, etc.), 
# how many orders are there, what's the total revenue, 
# and what's the average order value?"
query_2 = pd.read_sql("""
    SELECT OrderStatus,
    COUNT(*) AS OrderCount,
    SUM(TotalPrice) AS TotalRevenue,
    AVG(TotalPrice) AS AvgOrderValue
    FROM orders
    GROUP BY OrderStatus 
""",conn)
print(query_2)

#"Which order status brings in the most total revenue?"
query_3 = pd.read_sql("""
    SELECT OrderStatus,
    COUNT(*) AS OrderCount,
    SUM(TotalPrice) AS TotalRevenue,
    AVG(TotalPrice) AS AvgOrderValue
    FROM orders
    GROUP BY OrderStatus 
    ORDER BY TotalRevenue DESC
""",conn)
print(query_3)


#"Which order statuses have generated more than ₹100,000 in total revenue?"
query_4 = pd.read_sql("""
    SELECT OrderStatus,
    COUNT(*) AS OrderCount,
    SUM(TotalPrice) AS TotalRevenue,
    AVG(TotalPrice) AS AvgOrderValue
    FROM orders
    GROUP BY OrderStatus 
    HAVING SUM(TotalPrice) > 100000
    ORDER BY TotalRevenue DESC
""",conn)
print(query_4)

#"What percentage of total revenue does each OrderStatus contribute?"
query_5 = pd.read_sql("""
    SELECT OrderStatus,
    SUM(TotalPrice) AS TotalRevenue,
    ROUND(SUM(TotalPrice) * 100.0 / (SELECT SUM(TotalPrice) FROM orders), 2) AS PercentContribution
    FROM orders
    GROUP BY OrderStatus
    ORDER BY PercentContribution DESC
""", conn)
print(query_5)

print("\nKey Observations - Project 3 (SQL Data Analysis)")
print("-" * 50)

print("\n1. Order Status Distribution")
print("Out of 1200 orders, 250 of them (about 21%) are Cancelled.")
print("That's the biggest chunk when I looked at just one status at a time.")

print("\n2. Revenue and Order Value by Status")
print("When I grouped all orders by status, Cancelled orders brought in")
print("the most total revenue (Rs 2,76,396) and also had the highest")
print("average order value. The other statuses - Pending, Shipped,")
print("Returned, Delivered - were all pretty close to each other,")
print("not far behind.")

print("\n3. Revenue Contribution")
print("Cancelled orders make up the biggest slice of total revenue")
print("at 21.85%, while the other four statuses each sit around 19-20%.")
print("So revenue is spread out fairly evenly, but it's a bit odd that")
print("Cancelled orders are both the most common AND the highest earning")
print("group - might be worth digging into why high-value orders are")
print("getting cancelled more often.")

print("\n4. HAVING Filter")
print("When I checked which statuses crossed Rs 1,00,000 in revenue")
print("using HAVING, all 5 statuses passed - meaning none of them are")
print("too small to matter.")

