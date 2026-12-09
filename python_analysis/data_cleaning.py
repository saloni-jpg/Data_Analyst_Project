import pandas as pd

# loading the orders file
orders = pd.read_csv("dataset/olist_orders_dataset.csv")

print("Rows and columns:", orders.shape)

# checking duplicates
print("Duplicate rows:", orders.duplicated().sum())
orders = orders.drop_duplicates()

# checking missing values
print("\nMissing values:")
print(orders.isnull().sum())

# changing date columns from text to dates
date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])

# order status count
print("\nOrder status:")
print(orders["order_status"].value_counts())

# keeping only delivered orders
delivered = orders[orders["order_status"] == "delivered"].copy()

# removing delivered orders that have no delivery date
delivered = delivered.dropna(subset=["order_delivered_customer_date"])

# delivery time in days
delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_purchase_timestamp"]
).dt.days

print("\nDelivered orders after cleaning:", delivered.shape[0])
print("\nDelivery days summary:")
print(delivered["delivery_days"].describe().round(2))
