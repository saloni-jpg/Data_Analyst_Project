import pandas as pd

# loading the files
orders = pd.read_csv("dataset/olist_orders_dataset.csv")
items = pd.read_csv("dataset/olist_order_items_dataset.csv")
products = pd.read_csv("dataset/olist_products_dataset.csv")
names = pd.read_csv("dataset/product_category_name_translation.csv")
customers = pd.read_csv("dataset/olist_customers_dataset.csv")

# joining the tables
data = orders.merge(items, on="order_id")
data = data.merge(products, on="product_id")
data = data.merge(names, on="product_category_name", how="left")
data = data.merge(customers, on="customer_id")

# only delivered orders
data = data[data["order_status"] == "delivered"].copy()

# date columns
data["order_purchase_timestamp"] = pd.to_datetime(data["order_purchase_timestamp"])
data["year"] = data["order_purchase_timestamp"].dt.year
data["month"] = data["order_purchase_timestamp"].dt.strftime("%Y-%m")

# keeping only the columns we need
final = data[["order_id", "order_purchase_timestamp", "year", "month",
              "product_category_name_english", "price", "freight_value",
              "customer_state"]]

final = final.rename(columns={"product_category_name_english": "category"})

final.to_csv("excel_analysis/sales_clean.csv", index=False)
print("Saved:", final.shape)