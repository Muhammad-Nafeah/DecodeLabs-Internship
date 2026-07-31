# Project 1: Data Cleaning & Preparation

## Goal
Clean a raw e-commerce order dataset by handling missing values, duplicates, and incorrect data formats.

## Dataset
`Customer_Order_Dataset.xlsx` — 1200 rows, 14 columns (OrderID, Date, CustomerID, Product, Quantity, UnitPrice, ShippingAddress, PaymentMethod, OrderStatus, TrackingNumber, ItemsInCart, CouponCode, ReferralSource, TotalPrice)

## Tools Used
- Python
- pandas

## Steps Performed
1. **Initial Inspection** — checked shape, data types, missing values, and duplicate rows to understand the dataset before cleaning.
2. **Missing Values** — `CouponCode` had 309 null values. These were filled with `"No Coupon"` instead of dropped, since a null here means no coupon was used, not that data was missing/broken.
3. **Duplicates** — checked for duplicate rows using `.duplicated()` and removed any with `.drop_duplicates()`. No duplicates were found in this dataset.
4. **Data Format Correction**
   - `Date` column confirmed/converted to proper `datetime` type.
   - Text columns (`Product`, `PaymentMethod`, `OrderStatus`, `ReferralSource`) checked for inconsistent casing/whitespace using `.unique()`, then standardized with `.str.strip().str.title()`.
   - Numeric columns (`Quantity`, `UnitPrice`, `ItemsInCart`, `TotalPrice`) confirmed to already be proper `int`/`float` types.

## Output
`Cleaned_Customer_Order_Dataset.xlsx` — the cleaned dataset, saved with `index=False`.

## Key Findings
- No duplicate rows existed in the raw dataset.
- Only one column (`CouponCode`) had missing values.
- All categorical columns were already consistently formatted (no typos or casing issues).
- All numeric columns were correctly typed from the start.

## How to Run
```bash
python data_cleaning.py
```