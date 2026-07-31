import pandas as pd

df = pd.read_excel("D:/DecodeLabs-Internship/Project-01/dataset/Customer_Order_Dataset.xlsx")

print(df.shape)
print(df.head())
print(df.dtypes)
print(df.isnull().sum())
print(df.duplicated().sum())

# filling missing coupon values
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# removing duplicates
df = df.drop_duplicates()
print(df.shape)

# fixing date type
df["Date"] = pd.to_datetime(df["Date"])

print(df["Product"].unique())
print(df["PaymentMethod"].unique())
print(df["OrderStatus"].unique())
print(df["ReferralSource"].unique())

# cleaning text columns
df["Product"] = df["Product"].str.strip().str.title()
df["PaymentMethod"] = df["PaymentMethod"].str.strip().str.title()
df["OrderStatus"] = df["OrderStatus"].str.strip().str.title()
df["ReferralSource"] = df["ReferralSource"].str.strip().str.title()

print(df[["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]].dtypes)

df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")
df.to_excel("D:/DecodeLabs-Internship/Project-01/Output/Cleaned_Customer_Order_Dataset.xlsx", index=False)
print("\n\tFile Saved Successfully!")