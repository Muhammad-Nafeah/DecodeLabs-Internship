import pandas as pd

#load data
df = pd.read_excel("D:/DecodeLabs-Internship/Project-02/dataset/Cleaned_Customer_Order_Dataset.xlsx")

#statistics
print(df.describe())

# avg total price per product
product_average_tprice = df.groupby("Product")["TotalPrice"].mean().round(2)
print(product_average_tprice)

# avg total price per order status
status_average_tprice = df.groupby("OrderStatus")["TotalPrice"].mean().round(2)
print(status_average_tprice)

df["Date"] = pd.to_datetime(df["Date"])

# yearly trend
df["Year"] = df["Date"].dt.year
yearly_trend = df.groupby("Year")["TotalPrice"].mean().round(2)
print(yearly_trend)

# outlier detection using IQR
Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)
print(f"Quartile-1 -> 25% : {Q1}")
print(f"Quartile-3 -> 75% : {Q3}")

IQR = Q3 - Q1
print(f"InterQuartile Range: {IQR}")

lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)
print(f"Lower Bound: {lower_bound}")
print(f"Upper Bound: {upper_bound}")

# orders above upper bound = outliers
outlier = df[df["TotalPrice"] > upper_bound]
print(outlier.shape)
print(outlier[["Product", "OrderStatus", "TotalPrice", "Quantity", "UnitPrice"]])

#observations
print("\nKey Observations - Project 2 (EDA)")
print("-" * 40)

print("\n1. Typical Order")
print("Most orders have around 3 items, priced at about Rs 364 each,")
print("making the total around Rs 824. The average (Rs 1053.97) is a bit")
print("higher than this, which means a few big orders are pulling it up.")

print("\n2. Product-wise Trend")
print("Laptops have the highest average order value (Rs 1110.56),")
print("and Phones have the lowest (Rs 972.58).")

print("\n3. Order Status Trend")
print("Cancelled orders tend to have the highest value (Rs 1105.58),")
print("while Returned orders have the lowest (Rs 984.93).")

print("\n4. Year-over-Year Trend")
print("Average order value has been slowly going down each year -")
print("Rs 1083.61 in 2023, Rs 1046.27 in 2024, and Rs 1003.82 in 2025.")

print("\n5. Outliers")
print("8 orders (about 0.67% of all orders) were unusually high in value,")
print("all above Rs 3330. Each one had the max quantity (5) and a near-max")
print("unit price (Rs 660-700). So these big orders happen when someone")
print("buys a lot of an expensive item, not because of a specific product")
print("or order status.")